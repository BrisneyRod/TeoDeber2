import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from logistpulse.casos import *
from logistpulse import verify_vertex_cover


class CasoTests(unittest.TestCase):
    def test_p1_reachability(self):
        self.assertTrue(reachable({"s": ["t"], "t": []}, "s", "t"))
        self.assertFalse(reachable({"s": [], "t": []}, "s", "t"))
        with self.assertRaises(ValueError): reachable({"s": []}, "s", "x")

    def test_p2_dijkstra(self):
        from logistpulse import dijkstra
        self.assertEqual(dijkstra({"s": [("t", 0)], "t": []}, "s")["t"].distance, 0)
        with self.assertRaises(ValueError): dijkstra({"s": [("t", -1)], "t": []}, "s")

    def test_p3_flow(self):
        self.assertEqual(max_flow({"s": {"a": 3}, "a": {"t": 2}, "t": {}}, "s", "t"), 2)
        self.assertEqual(max_flow({"s": {}, "t": {}}, "s", "t"), 0)
        with self.assertRaises(ValueError): max_flow({"s": {"t": -1}, "t": {}}, "s", "t")

    def test_n1_isomorphism(self):
        a = [[0,1],[1,0]]; self.assertTrue(verify_isomorphism(a, a, (1,0)))
        self.assertIsNone(find_isomorphism(a, [[0,0],[0,0]]))
        self.assertFalse(verify_isomorphism(a, a, (0,0)))

    def test_n2_factor(self):
        self.assertEqual(find_factor(91, 10), 7)
        self.assertIsNone(find_factor(13, 3))
        self.assertFalse(verify_factor(13, 3, 2))

    def test_n3_discrete_log(self):
        x = find_discrete_log(23, 5, 8, 10); self.assertEqual(x, 6)
        self.assertTrue(verify_discrete_log(23, 5, 8, 10, x))
        self.assertIsNone(find_discrete_log(7, 2, 3, 0))

    def test_n4_automorphism(self):
        triangle = [[0,1,1],[1,0,1],[1,1,0]]
        self.assertTrue(verify_nontrivial_automorphism(triangle, (1,0,2)))
        self.assertIsNone(find_nontrivial_automorphism([[0]]))
        self.assertFalse(verify_nontrivial_automorphism(triangle, (0,1,2)))

    def test_c1_3sat(self):
        clauses = [(1, -2), (2, 3)]
        a = solve_3sat(clauses, 3); self.assertTrue(verify_3sat(clauses, a))
        self.assertFalse(verify_3sat([(1,), (-1,)], {1: True}))
        self.assertIsNone(solve_3sat([(1,), (-1,)], 1))

    def test_c2_tsp(self):
        d = [[0,4,8],[4,0,3],[8,3,0]]
        tour = solve_tsp(d, 20); self.assertTrue(verify_tsp(d, 20, tour))
        self.assertIsNone(solve_tsp(d, 14))
        self.assertFalse(verify_tsp(d, 20, (0,1,1,0)))

    def test_c3_vertex_cover(self):
        g = {"A": {"B"}, "B": {"A", "C"}, "C": {"B"}}
        cert = solve_vertex_cover(g, 1); self.assertTrue(verify_vertex_cover(g, cert, 1))
        self.assertIsNone(solve_vertex_cover(g, 0))
        self.assertFalse(verify_vertex_cover(g, {"A"}, 1))


if __name__ == "__main__": unittest.main()
