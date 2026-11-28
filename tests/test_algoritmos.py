import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from logistpulse import dijkstra, bfs_path, fefo_reserve, reorder_suggestions, verify_vertex_cover


class TestRutas(unittest.TestCase):
    def setUp(self):
        self.g = {"A": [("B", 2), ("C", 5)], "B": [("C", 1)], "C": []}

    def test_dijkstra_normal(self):
        self.assertEqual(dijkstra(self.g, "A")["C"].distance, 3)
        self.assertEqual(dijkstra(self.g, "A")["C"].path, ("A", "B", "C"))

    def test_unreachable(self):
        self.assertEqual(dijkstra({"A": [], "B": []}, "A")["B"].path, ())

    def test_invalid_negative(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": [("B", -1)], "B": []}, "A")

    def test_bfs(self):
        self.assertEqual(bfs_path({"A": ["B"], "B": ["C"], "C": []}, "A", "C"), ("A", "B", "C"))


class TestInventario(unittest.TestCase):
    def test_fefo_and_tie_break(self):
        lots = [{"code": "B", "expiry": date(2027, 1, 1), "available": 4},
                {"code": "A", "expiry": date(2027, 1, 1), "available": 4}]
        self.assertEqual([x["code"] for x in fefo_reserve(lots, 5, date(2026, 1, 1))["plan"]], ["A", "B"])

    def test_fefo_expired_and_shortage(self):
        result = fefo_reserve([{"code": "X", "expiry": date(2020, 1, 1), "available": 9}], 1, date(2026, 1, 1))
        self.assertEqual(result["status"], "insufficient")

    def test_reorder_boundary(self):
        out = reorder_suggestions([{"sku": "A", "available": 18, "on_order": 10, "reserved": 5, "minimum": 23, "target": 50}])
        self.assertEqual(out[0]["position"], 23)
        self.assertEqual(out[0]["suggestion"], 27)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            fefo_reserve([], -1, date.today())


class TestCertificado(unittest.TestCase):
    def setUp(self):
        self.g = {"A": {"B"}, "B": {"A", "C"}, "C": {"B"}}

    def test_valid_and_invalid_certificate(self):
        self.assertTrue(verify_vertex_cover(self.g, {"B"}, 1))
        self.assertFalse(verify_vertex_cover(self.g, {"A"}, 1))


if __name__ == "__main__":
    unittest.main()

