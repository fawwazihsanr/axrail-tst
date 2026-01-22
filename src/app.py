import sys
import json
import logging
from pathlib import Path
from typing import Dict, Any, Optional
import argparse
from .exceptions import FlightSearchError, FileOperationError, InvalidInputError
from .validator import InputValidator
from .algorithm import FlightFinder

class CheapestFlightsApp:

    def __init__(self, log_level: str='INFO'):
        self.log_level = getattr(logging, log_level.upper(), logging.INFO)
        self._setup_logging()
        self.validator = InputValidator()

    def _setup_logging(self) -> None:
        log_dir = Path(__file__).parent.parent / 'logs'
        log_dir.mkdir(exist_ok=True)
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        date_format = '%Y-%m-%d %H:%M:%S'
        log_file = log_dir / 'app.log'
        file_handler = logging.FileHandler(log_file, mode='a')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(logging.Formatter(log_format, date_format))
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(self.log_level)
        console_handler.setFormatter(logging.Formatter(log_format, date_format))
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.DEBUG)
        root_logger.addHandler(file_handler)
        root_logger.addHandler(console_handler)

    def load_input_file(self, file_path: str) -> Dict[str, Any]:
        path = Path(file_path)
        if not path.exists():
            raise FileOperationError(f'Input file not found: {file_path}', details={'suggestion': 'Check that the file path is correct'})
        if not path.is_file():
            raise FileOperationError(f'Path is not a file: {file_path}', details={'path_type': 'directory' if path.is_dir() else 'unknown'})
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logging.info(f'Successfully loaded input file: {file_path}')
            logging.debug(f'Input data: {json.dumps(data, indent=2)}')
            return data
        except json.JSONDecodeError as e:
            raise FileOperationError(f'Invalid JSON format in file: {file_path}', details={'error': str(e), 'line': e.lineno, 'column': e.colno, 'suggestion': 'Validate JSON format using a JSON linter'}) from e
        except PermissionError:
            raise FileOperationError(f'Permission denied reading file: {file_path}', details={'suggestion': 'Check file permissions'})
        except Exception as e:
            raise FileOperationError(f'Error reading file: {file_path}', details={'error': str(e)}) from e

    def process_input(self, input_data: Dict[str, Any]) -> int:
        try:
            logging.info('Validating input data...')
            self.validator.validate_input_dict(input_data)
            n = input_data['n']
            flights = input_data['flights']
            src = input_data['src']
            dst = input_data['dst']
            k = input_data['k']
            logging.info(f'Parameters: n={n}, src={src}, dst={dst}, k={k}')
            logging.info(f'Number of flights: {len(flights)}')
            finder = FlightFinder(n, flights, src, dst, k)
            price = finder.find_cheapest_price()
            if logging.getLogger().getEffectiveLevel() <= logging.DEBUG:
                _, path = finder.find_path()
                if path:
                    logging.debug(f'Path found: {' → '.join(map(str, path))}')
            return price
        except Exception as e:
            logging.error(f'Error processing input: {str(e)}', exc_info=True)
            raise

    def display_result(self, price: int, input_data: Optional[Dict[str, Any]]=None) -> None:
        if input_data:
            print(f'\nInput Parameters:')
            print(f'  Number of cities (n): {input_data['n']}')
            print(f'  Source city (src):    {input_data['src']}')
            print(f'  Destination city (dst): {input_data['dst']}')
            print(f'  Maximum stops (k):    {input_data['k']}')
            print(f'  Number of flights:    {len(input_data['flights'])}')
        print(f'\nResult:')
        if price == -1:
            print('   No route found within the specified number of stops')
            print(f'  Price: -1')
        else:
            print(f'   Cheapest price: ${price}')
            print(f'  Maximum stops used: ≤ {(input_data['k'] if input_data else 'N/A')}')
        print('\n' + '=' * 70 + '\n')

    def run(self, file_path: str) -> int:
        try:
            input_data = self.load_input_file(file_path)
            price = self.process_input(input_data)
            self.display_result(price, input_data)
            logging.info('Application completed successfully')
            return 0
        except FlightSearchError as e:
            print(f'\n Error: {e.message}')
            logging.error(f'Application error: {e.message}')
            return 1
        except KeyboardInterrupt:
            print('\n\n  Application interrupted by user')
            logging.info('Application interrupted by user')
            return 130
        except Exception as e:
            print(f'\n Unexpected error: {str(e)}')
            logging.error(f'Unexpected error: {str(e)}', exc_info=True)
            return 1

def main() -> int:
    parser = argparse.ArgumentParser(description='Find the cheapest flight route within K stops', formatter_class=argparse.RawDescriptionHelpFormatter, epilog='\nExamples:\n  %(prog)s input.json\n  %(prog)s input.json --log-level DEBUG\n  %(prog)s test_data.json --log-level WARNING\n\nInput JSON Format:\n  {\n    "n": 4,\n    "flights": [[0,1,100], [1,2,100], [2,0,100], [1,3,600], [2,3,200]],\n    "src": 0,\n    "dst": 3,\n    "k": 1\n  }\n\nFor more information, visit: https://leetcode.com/problems/cheapest-flights-within-k-stops/\n        ')
    parser.add_argument('input_file', help='Path to the input JSON file')
    parser.add_argument('--log-level', choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'], default='INFO', help='Set the logging level (default: INFO)')
    parser.add_argument('--version', action='version', version='%(prog)s 1.0.0')
    args = parser.parse_args()
    app = CheapestFlightsApp(log_level=args.log_level)
    return app.run(args.input_file)
if __name__ == '__main__':
    sys.exit(main())