# Cheapest Flights Within K Stops

A Python application that finds the cheapest flight route between two cities with a maximum number of stops.

## Requirements

- Python 3.8 or higher

## Installation

1. Clone or download the project
2. Navigate to the project directory:
```bash
cd cheapest_flights
```

3. Install dependencies (optional - for development):
```bash
pip install -r requirements.txt
```

## Usage

Run the application with an input JSON file:

```bash
python main.py <input_file.json>
```

### Example

```bash
python main.py input_samples/example1.json
```

### Optional Arguments

- `--log-level`: Set logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
  ```bash
  python main.py input_samples/example1.json --log-level DEBUG
  ```

## Input Format

The input JSON file should contain:

```json
{
  "n": 4,
  "flights": [[0,1,100], [1,2,100], [2,0,100], [1,3,600], [2,3,200]],
  "src": 0,
  "dst": 3,
  "k": 1
}
```

Where:
- `n`: Number of cities
- `flights`: List of flights [from, to, price]
- `src`: Source city
- `dst`: Destination city
- `k`: Maximum number of stops allowed

## Sample Input Files

Sample input files are available in the `input_samples/` directory:
- `example1.json` - Basic example
- `example2.json` - Multiple routes
- `example3.json` - Complex scenario
- `no_route.json` - No valid route exists
- `complex.json` - Complex routing scenario

## Output

The application displays:
- Input parameters
- Cheapest price found
- Returns `-1` if no route exists within K stops

## Running Tests

To run the test suite:

```bash
pytest tests/
```

For detailed test output with coverage:

```bash
pytest tests/ -v --cov=src
```