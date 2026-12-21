import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SEARCH = ROOT / "search"
PROPS = ("I", "F", "O", "A")
MECHS = tuple(f"M{i}" for i in range(1, 8))
CODES = ("V", "T", "N", "NE")


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Checker:
    """Collects PASS/FAIL lines and returns a process exit code."""

    def __init__(self, title):
        self.title, self.failed, self.n = title, 0, 0
        print(f"\n== {title} ==")

    def check(self, label, ok, detail=""):
        self.n += 1
        self.failed += not ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))

    def close(self):
        print(f"  -> {self.n - self.failed}/{self.n} checks passed")
        return 1 if self.failed else 0
