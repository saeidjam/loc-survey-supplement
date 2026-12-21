import sys
from itertools import product

from common import PROPS, Checker
from derive_case_codes import derive


def main():
    c = Checker("Coding-rule implementation checks")
    for combo in product((False, True), repeat=4):
        got = [derive(True, v, False) for v in combo]
        exp = ["V" if v else "N" for v in combo]
        c.check("assessed, violations " + "".join(p if v else "-" for p, v in zip(PROPS, combo)), got == exp)
    for i, p in enumerate(PROPS):
        got = [derive(j != i, False, False) for j in range(4)]
        exp = ["NE" if j == i else "N" for j in range(4)]
        c.check(f"missing observation for {p} stays NE", got == exp)
    return c.close()


if __name__ == "__main__":
    sys.exit(main())
