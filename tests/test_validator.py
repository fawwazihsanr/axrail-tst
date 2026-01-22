import unittest

from cheapest_flights.src.validator import InputValidator
from cheapest_flights.src.exceptions import ValidationError

class TestInputValidator(unittest.TestCase):

    def setUp(self):
        self.validator = InputValidator()

    def test_valid_input_example_1(self):
        input_data = {'n': 4, 'flights': [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 'src': 0, 'dst': 3, 'k': 1}
        try:
            self.validator.validate_input_dict(input_data)
        except ValidationError:
            self.fail('validate_input_dict raised ValidationError unexpectedly')

    def test_valid_input_example_2(self):
        input_data = {'n': 3, 'flights': [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 'src': 0, 'dst': 2, 'k': 1}
        try:
            self.validator.validate_input_dict(input_data)
        except ValidationError:
            self.fail('validate_input_dict raised ValidationError unexpectedly')

    def test_missing_required_fields(self):
        input_data = {'n': 3, 'flights': [[0, 1, 100]]}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('Missing required fields', str(context.exception))

    def test_n_out_of_range_low(self):
        input_data = {'n': 0, 'flights': [], 'src': 0, 'dst': 0, 'k': 0}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('Number of cities', str(context.exception))

    def test_n_out_of_range_high(self):
        input_data = {'n': 101, 'flights': [], 'src': 0, 'dst': 1, 'k': 0}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('Number of cities', str(context.exception))

    def test_invalid_flight_structure(self):
        input_data = {'n': 3, 'flights': [[0, 1]], 'src': 0, 'dst': 2, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('exactly 3 elements', str(context.exception))

    def test_flight_city_out_of_range(self):
        input_data = {'n': 3, 'flights': [[0, 5, 100]], 'src': 0, 'dst': 2, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('out of range', str(context.exception))

    def test_flight_same_from_to(self):
        input_data = {'n': 3, 'flights': [[0, 0, 100]], 'src': 0, 'dst': 2, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('must be different', str(context.exception))

    def test_price_out_of_range_low(self):
        input_data = {'n': 3, 'flights': [[0, 1, 0]], 'src': 0, 'dst': 2, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('price', str(context.exception).lower())

    def test_price_out_of_range_high(self):
        input_data = {'n': 3, 'flights': [[0, 1, 10001]], 'src': 0, 'dst': 2, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('price', str(context.exception).lower())

    def test_duplicate_flights(self):
        input_data = {'n': 3, 'flights': [[0, 1, 100], [0, 1, 200]], 'src': 0, 'dst': 2, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('duplicate', str(context.exception).lower())

    def test_src_equals_dst(self):
        input_data = {'n': 3, 'flights': [[0, 1, 100]], 'src': 1, 'dst': 1, 'k': 1}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('must be different', str(context.exception))

    def test_k_out_of_range(self):
        input_data = {'n': 3, 'flights': [[0, 1, 100]], 'src': 0, 'dst': 2, 'k': 5}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn("Field 'k'", str(context.exception))

    def test_too_many_flights(self):
        n = 4
        max_flights = n * (n - 1) // 2
        flights = [[i, j, 100] for i in range(n) for j in range(n) if i != j]
        flights.append([0, 1, 200])
        input_data = {'n': n, 'flights': flights, 'src': 0, 'dst': 3, 'k': 2}
        with self.assertRaises(ValidationError) as context:
            self.validator.validate_input_dict(input_data)
        self.assertIn('exceeds maximum', str(context.exception))

    def test_wrong_data_types(self):
        test_cases = [({'n': '3', 'flights': [], 'src': 0, 'dst': 1, 'k': 0}, 'integer'), ({'n': 3, 'flights': [], 'src': '0', 'dst': 1, 'k': 0}, 'integer'), ({'n': 3, 'flights': 'not a list', 'src': 0, 'dst': 1, 'k': 0}, 'list')]
        for input_data, expected_error in test_cases:
            with self.assertRaises(ValidationError) as context:
                self.validator.validate_input_dict(input_data)
            self.assertIn(expected_error, str(context.exception).lower())
if __name__ == '__main__':
    unittest.main()