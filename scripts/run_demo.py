import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from logistpulse import dijkstra, fefo_reserve, reorder_suggestions, verify_vertex_cover

graph = {
    "R": [("B", 2), ("C", 5)], "B": [("A", 2), ("C", 4)],
    "C": [("P", 4)], "A": [("P", 1), ("E", 5)],
    "P": [("E", 2)], "E": [("D", 4)], "D": [],
}
route = dijkstra(graph, "R", "D")["D"]
lots = [
    {"code": "L-02", "expiry": date(2027, 2, 1), "available": 8},
    {"code": "L-01", "expiry": date(2027, 2, 1), "available": 10},
    {"code": "L-00", "expiry": date(2026, 1, 1), "available": 30},
]
result = {
    "route": {"path": list(route.path), "distance": route.distance},
    "fefo": fefo_reserve(lots, 15, date(2026, 11, 27)),
    "reorder": reorder_suggestions([{"sku": "SKU-A", "available": 18, "on_order": 10,
        "reserved": 5, "minimum": 30, "target": 50}]),
    "vertex_cover": {
        "valid": verify_vertex_cover({"A": {"B"}, "B": {"A", "C"}, "C": {"B"}}, {"B"}, 1),
        "invalid": verify_vertex_cover({"A": {"B"}, "B": {"A", "C"}, "C": {"B"}}, {"A"}, 1),
    },
}
out = ROOT / "outputs" / "demo.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(result, indent=2, ensure_ascii=False))

