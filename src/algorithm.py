from typing import List, Tuple, Optional, Dict
import logging
from .exceptions import AlgorithmError
logger = logging.getLogger(__name__)

class FlightFinder:

    def __init__(self, n: int, flights: List[List[int]], src: int, dst: int, k: int):
        self.n = n
        self.flights = flights
        self.src = src
        self.dst = dst
        self.k = k
        self.adj_list = self._build_adjacency_list()
        logger.debug(f'FlightFinder initialized: n={n}, src={src}, dst={dst}, k={k}, flights={len(flights)}')

    def _build_adjacency_list(self) -> Dict[int, List[Tuple[int, int]]]:
        adj_list = {i: [] for i in range(self.n)}
        for from_city, to_city, price in self.flights:
            adj_list[from_city].append((to_city, price))
        logger.debug(f'Built adjacency list with {len(self.flights)} flights')
        return adj_list

    def find_cheapest_price(self) -> int:
        try:
            prices = [float('inf')] * self.n
            prices[self.src] = 0
            logger.debug(f'Starting search: initial prices = {prices}')
            for i in range(self.k + 1):
                current_prices = prices.copy()
                updated = False
                for from_city in range(self.n):
                    if prices[from_city] == float('inf'):
                        continue
                    for to_city, price in self.adj_list[from_city]:
                        new_price = prices[from_city] + price
                        if new_price < current_prices[to_city]:
                            current_prices[to_city] = new_price
                            updated = True
                            logger.debug(f'Iteration {i}: Updated price to city {to_city}: {prices[from_city]} + {price} = {new_price}')
                prices = current_prices
                if not updated:
                    logger.debug(f'No updates in iteration {i}, early termination')
                    break
            result = prices[self.dst]
            if result == float('inf'):
                logger.info(f'No route found from {self.src} to {self.dst} within {self.k} stops')
                return -1
            logger.info(f'Found cheapest price: {result}')
            return int(result)
        except Exception as e:
            error_msg = f'Algorithm failed: {str(e)}'
            logger.error(error_msg, exc_info=True)
            raise AlgorithmError(error_msg) from e

    def find_path(self) -> Tuple[int, Optional[List[int]]]:
        try:
            prices = [float('inf')] * self.n
            previous = [None] * self.n
            prices[self.src] = 0
            for i in range(self.k + 1):
                current_prices = prices.copy()
                current_previous = previous.copy()
                for from_city in range(self.n):
                    if prices[from_city] == float('inf'):
                        continue
                    for to_city, price in self.adj_list[from_city]:
                        new_price = prices[from_city] + price
                        if new_price < current_prices[to_city]:
                            current_prices[to_city] = new_price
                            current_previous[to_city] = from_city
                prices = current_prices
                previous = current_previous
            if prices[self.dst] == float('inf'):
                return (-1, None)
            path = []
            current = self.dst
            while current is not None:
                path.append(current)
                current = previous[current]
            path.reverse()
            return (int(prices[self.dst]), path)
        except Exception as e:
            error_msg = f'Path finding failed: {str(e)}'
            logger.error(error_msg, exc_info=True)
            raise AlgorithmError(error_msg) from e