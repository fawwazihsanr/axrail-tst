from typing import Dict, List, Any, Optional
import logging
from .exceptions import ValidationError
logger = logging.getLogger(__name__)

class InputValidator:
    MIN_CITIES = 1
    MAX_CITIES = 100
    MIN_PRICE = 1
    MAX_PRICE = 10 ** 4

    def __init__(self):
        self._validation_errors: List[str] = []

    def validate_input_dict(self, input_data: Dict[str, Any]) -> None:
        self._validation_errors = []
        self._validate_required_fields(input_data)
        if 'n' in input_data:
            self._validate_n(input_data['n'])
        if 'flights' in input_data:
            self._validate_flights(input_data.get('n', 0), input_data['flights'])
        if 'src' in input_data:
            self._validate_city(input_data['src'], input_data.get('n', 0), 'src')
        if 'dst' in input_data:
            self._validate_city(input_data['dst'], input_data.get('n', 0), 'dst')
        if 'k' in input_data:
            self._validate_k(input_data['k'], input_data.get('n', 0))
        if 'src' in input_data and 'dst' in input_data:
            self._validate_src_dst_different(input_data['src'], input_data['dst'])
        if self._validation_errors:
            error_message = 'Input validation failed:\n' + '\n'.join((f'  - {err}' for err in self._validation_errors))
            logger.error(error_message)
            raise ValidationError(error_message, details={'errors': self._validation_errors})
        logger.info('Input validation passed successfully')

    def _validate_required_fields(self, input_data: Dict[str, Any]) -> None:
        required_fields = ['n', 'flights', 'src', 'dst', 'k']
        missing_fields = [field for field in required_fields if field not in input_data]
        if missing_fields:
            error = f'Missing required fields: {', '.join(missing_fields)}'
            self._validation_errors.append(error)

    def _validate_n(self, n: Any) -> None:
        if not isinstance(n, int):
            self._validation_errors.append(f"Field 'n' must be an integer, got {type(n).__name__}")
            return
        if not self.MIN_CITIES <= n <= self.MAX_CITIES:
            self._validation_errors.append(f'Number of cities (n) must be between {self.MIN_CITIES} and {self.MAX_CITIES}, got {n}')

    def _validate_flights(self, n: int, flights: Any) -> None:
        if not isinstance(flights, list):
            self._validation_errors.append(f"Field 'flights' must be a list, got {type(flights).__name__}")
            return
        max_flights = n * (n - 1) // 2 if isinstance(n, int) and n > 0 else 0
        if len(flights) > max_flights:
            self._validation_errors.append(f'Number of flights ({len(flights)}) exceeds maximum allowed ({max_flights}) for {n} cities')
        seen_flights = set()
        for idx, flight in enumerate(flights):
            if not isinstance(flight, list):
                self._validation_errors.append(f'Flight {idx} must be a list, got {type(flight).__name__}')
                continue
            if len(flight) != 3:
                self._validation_errors.append(f'Flight {idx} must have exactly 3 elements [from, to, price], got {len(flight)}')
                continue
            from_city, to_city, price = flight
            if not isinstance(from_city, int) or not isinstance(to_city, int) or (not isinstance(price, (int, float))):
                self._validation_errors.append(f'Flight {idx} elements must be integers, got types {[type(x).__name__ for x in flight]}')
                continue
            if not 0 <= from_city < n:
                self._validation_errors.append(f"Flight {idx}: 'from' city {from_city} is out of range [0, {n - 1}]")
            if not 0 <= to_city < n:
                self._validation_errors.append(f"Flight {idx}: 'to' city {to_city} is out of range [0, {n - 1}]")
            if from_city == to_city:
                self._validation_errors.append(f"Flight {idx}: 'from' and 'to' cities must be different (both are {from_city})")
            if not self.MIN_PRICE <= price <= self.MAX_PRICE:
                self._validation_errors.append(f'Flight {idx}: price {price} must be between {self.MIN_PRICE} and {self.MAX_PRICE}')
            flight_key = (from_city, to_city)
            if flight_key in seen_flights:
                self._validation_errors.append(f'Flight {idx}: duplicate flight from {from_city} to {to_city} detected')
            seen_flights.add(flight_key)

    def _validate_city(self, city: Any, n: int, field_name: str) -> None:
        if not isinstance(city, int):
            self._validation_errors.append(f"Field '{field_name}' must be an integer, got {type(city).__name__}")
            return
        if not isinstance(n, int):
            return
        if not 0 <= city < n:
            self._validation_errors.append(f"Field '{field_name}' must be between 0 and {n - 1} for {n} cities, got {city}")

    def _validate_k(self, k: Any, n: int) -> None:
        if not isinstance(k, int):
            self._validation_errors.append(f"Field 'k' must be an integer, got {type(k).__name__}")
            return
        if not isinstance(n, int):
            return
        if not 0 <= k < n:
            self._validation_errors.append(f"Field 'k' must be between 0 and {n - 1} for {n} cities, got {k}")

    def _validate_src_dst_different(self, src: int, dst: int) -> None:
        if src == dst:
            self._validation_errors.append(f'Source city ({src}) and destination city ({dst}) must be different')