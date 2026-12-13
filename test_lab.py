import subprocess
import sys
import unittest
from pathlib import Path

from lab import DEFAULT_EDGES, DEFAULT_ROUTES, delay_ms, longest_prefix, shortest_path

HERE = Path(__file__).resolve().parent


class LabTests(unittest.TestCase):
    def test_delay_units(self):
        tx, prop, total, bottleneck = delay_ms(1500, [10, 2], [1, 4])
        for found, expected in zip((tx, prop, total, bottleneck), (7.2, 5, 12.2, 2)):
            self.assertAlmostEqual(found, expected)

    def test_invalid_delay(self):
        for rates, delays in (([0], [1]), ([1], [-1]), ([1, 2], [1]), ([float("nan")], [1])):
            with self.subTest(rates=rates, delays=delays):
                with self.assertRaises(ValueError):
                    delay_ms(1500, rates, delays)

    def test_lpm_and_default(self):
        self.assertEqual(longest_prefix("10.1.2.7", reversed(DEFAULT_ROUTES)), ("10.1.2.0/24", "C"))
        self.assertEqual(longest_prefix("10.1.3.7", DEFAULT_ROUTES), ("10.1.0.0/16", "B"))
        self.assertEqual(longest_prefix("192.0.2.10", DEFAULT_ROUTES), ("0.0.0.0/0", "dış"))
        self.assertIsNone(longest_prefix("192.0.2.10", DEFAULT_ROUTES[:-1]))

    def test_ambiguous_table(self):
        with self.assertRaises(ValueError):
            longest_prefix("10.1.2.7", ["10.0.0.0/8=A", "10.0.0.0/8=B"])

    def test_paths(self):
        self.assertEqual(shortest_path("A", "D", DEFAULT_EDGES), (5, ["A", "B", "C", "D"]))
        self.assertEqual(shortest_path("A", "D", [e for e in DEFAULT_EDGES if e[:2] != ("B", "C")]),
                         (7, ["A", "C", "D"]))
        self.assertEqual(shortest_path("A", "A", []), (0, ["A"]))
        self.assertIsNone(shortest_path("A", "D", []))

    def test_negative_edge(self):
        with self.assertRaises(ValueError):
            shortest_path("A", "D", [("A", "D", -1)])

    def test_cli(self):
        cases = [
            (["gecikme"], "12.200 ms"),
            (["iletim", "10.1.2.7"], "10.1.2.0/24 -> C"),
            (["rota"], "A -> B -> C -> D | Maliyet: 5"),
            (["rota", "--bc", "9"], "A -> C -> D | Maliyet: 7"),
            (["rota", "--kes", "CD", "--kes", "BD"], "Hedefe yol yok."),
        ]
        for args, expected in cases:
            with self.subTest(args=args):
                output = subprocess.check_output([sys.executable, str(HERE / "lab.py"), *args], encoding="utf-8")
                self.assertIn(expected, output)


if __name__ == "__main__":
    unittest.main()
