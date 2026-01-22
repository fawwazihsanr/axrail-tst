import unittest

from cheapest_flights.src.algorithm import FlightFinder

class TestFlightFinder(unittest.TestCase):

    def test_example_1(self):
        n = 4
        flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
        src = 0
        dst = 3
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 700, f'Expected 700, got {result}. Path should be 0→1→3 with price 100+600=700')

    def test_example_2(self):
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
        src = 0
        dst = 2
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 200, f'Expected 200, got {result}. Path should be 0→1→2 with price 100+100=200')

    def test_example_3(self):
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
        src = 0
        dst = 2
        k = 0
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 500, f'Expected 500, got {result}. Path should be direct 0→2 with price 500')

    def test_no_route_exists(self):
        n = 3
        flights = [[0, 1, 100]]
        src = 0
        dst = 2
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, -1, f'Expected -1 (no route), got {result}')

    def test_direct_flight_only(self):
        n = 2
        flights = [[0, 1, 300]]
        src = 0
        dst = 1
        k = 0
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 300)

    def test_multiple_paths_same_price(self):
        n = 4
        flights = [[0, 1, 100], [1, 3, 100], [0, 2, 100], [2, 3, 100]]
        src = 0
        dst = 3
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 200, f'Expected 200, got {result}. Both paths should cost 200')

    def test_cyclic_route(self):
        n = 3
        flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100]]
        src = 0
        dst = 2
        k = 2
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 200, f'Expected 200, got {result}. Path 0→1→2')

    def test_expensive_vs_cheap_path(self):
        n = 4
        flights = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 100]]
        src = 0
        dst = 3
        k = 2
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 3, f'Expected 3, got {result}. Should choose 0→1→2→3 (price 3) over direct (price 100)')

    def test_k_stops_constraint(self):
        n = 5
        flights = [[0, 1, 100], [1, 2, 100], [2, 3, 100], [3, 4, 100]]
        src = 0
        dst = 4
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, -1, f'Expected -1, got {result}. Cannot reach city 4 with only 1 stop')

    def test_path_finding(self):
        n = 4
        flights = [[0, 1, 100], [1, 3, 600], [0, 2, 200], [2, 3, 300]]
        src = 0
        dst = 3
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        price, path = finder.find_path()
        self.assertEqual(price, 500)
        self.assertEqual(path, [0, 2, 3])

    def test_path_finding_no_route(self):
        n = 3
        flights = [[0, 1, 100]]
        src = 0
        dst = 2
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        price, path = finder.find_path()
        self.assertEqual(price, -1)
        self.assertIsNone(path)

    def test_large_graph(self):
        n = 10
        flights = []
        for i in range(n - 1):
            flights.append([i, i + 1, 10])
        src = 0
        dst = 9
        k = 8
        finder = FlightFinder(n, flights, src, dst, k)
        result = finder.find_cheapest_price()
        self.assertEqual(result, 90, f'Expected 90, got {result}. Path should be 0→1→2→...→9')

    def test_adjacency_list_building(self):
        n = 3
        flights = [[0, 1, 100], [0, 2, 200], [1, 2, 150]]
        src = 0
        dst = 2
        k = 1
        finder = FlightFinder(n, flights, src, dst, k)
        self.assertIn(0, finder.adj_list)
        self.assertIn(1, finder.adj_list)
        self.assertIn(2, finder.adj_list)
        self.assertEqual(len(finder.adj_list[0]), 2)
        self.assertEqual(len(finder.adj_list[1]), 1)
        self.assertEqual(len(finder.adj_list[2]), 0)
if __name__ == '__main__':
    unittest.main()