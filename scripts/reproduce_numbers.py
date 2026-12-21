import itertools
import math
import sys
from fractions import Fraction

from common import Checker


def close(x, printed, tol):
    return abs(x - printed) <= tol


def spectral_radius_2x2(K):
    (a, b), (c, d) = K
    tr, det = a + d, a * d - b * c
    return (tr + math.sqrt(tr * tr - 4 * det)) / 2


def cumulative(K, z0, depth):
    z, total = list(z0), sum(z0)
    for _ in range(depth):
        z = [sum(K[i][j] * z[j] for j in range(len(z))) for i in range(len(z))]
        total += sum(z)
    return total


def infinite_total_2x2(K, z0):
    (a, b), (c, d) = K
    m = [[1 - a, -b], [-c, 1 - d]]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    inv = [[m[1][1] / det, -m[0][1] / det], [-m[1][0] / det, m[0][0] / det]]
    return sum(inv[i][j] * z0[j] for i in range(2) for j in range(2))


def beta_factor_closed(p, rho, k):
    r = (p - rho) / (1 - rho)
    ps = (1 - rho) * (1 - r) ** k
    q_shared = rho + (1 - rho) * (1 - (1 - r) ** k) * r
    q_isolated = (1 - ps) * p
    return ps, q_shared, q_isolated


def beta_factor_enumerated(p, rho, k):
    """Exact enumeration of all 2^(k+1) component outcomes given C^c, in exact
    rational arithmetic, mixed with the common-cause event C."""
    p, rho = Fraction(p), Fraction(rho)
    r = (p - rho) / (1 - rho)
    serial_ok = Fraction(0)
    both_fail_shared = Fraction(0)
    for outcome in itertools.product((0, 1), repeat=k + 1):  # 1 = component fails
        prob = Fraction(1)
        for o in outcome:
            prob *= r if o else 1 - r
        relays_fail, backup_fail = any(outcome[:k]), outcome[k]
        if not relays_fail:
            serial_ok += prob
        if relays_fail and backup_fail:
            both_fail_shared += prob
    ps = (1 - rho) * serial_ok
    q_shared = rho + (1 - rho) * both_fail_shared
    q_isolated = (1 - ps) * p
    return float(ps), float(q_shared), float(q_isolated)


def wilson(x, n, z=1.959963984540054):
    ph = x / n
    centre = (ph + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def main():
    c = Checker("Numerical values in the manuscript")

    # Sec. sec:warning, Eq. (conj): independent premises
    c.check("Pr[P], four premises at c_i=0.8 ~ 0.41", close(0.8 ** 4, 0.41, 0.005), f"{0.8**4:.4f}")
    c.check("Pr[P], four premises at c_i=0.6 ~ 0.13", close(0.6 ** 4, 0.13, 0.005), f"{0.6**4:.4f}")

    # Sec. sec:mas, A1: serial relay and Frechet bounds, Eq. (dependentrelay)
    p_ind = 0.95 ** 10
    c.check("Independent relay, k=10, eps=0.05 -> 0.599", close(p_ind, 0.599, 5e-4), f"{p_ind:.5f}")
    lo, hi = max(0.0, 1 - 10 * 0.05), min([0.95] * 10)
    c.check("Frechet bounds [0.50, 0.95]", (round(lo, 2), round(hi, 2)) == (0.50, 0.95), f"[{lo:.2f}, {hi:.2f}]")

    # Sec. sec:mas, A2: beta-factor model, Table architecturesensitivity
    table = {0.0: (0.59874, 0.02006, 0.02006), 0.010: (0.65542, 0.02352, 0.01723),
             0.025: (0.75196, 0.03072, 0.01240), 0.050: (0.95000, 0.05000, 0.00250)}
    for rho, printed in table.items():
        closed = beta_factor_closed(0.05, rho, 10)
        enum = beta_factor_enumerated(Fraction(5, 100), Fraction(rho).limit_denominator(1000), 10)
        ok_closed = all(close(v, w, 5e-6) for v, w in zip(closed, printed))
        ok_enum = all(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-15) for a, b in zip(closed, enum))
        c.check(f"Table row rho={rho}: closed form matches printed values", ok_closed,
                "Ps={:.5f} Qsh={:.5f} Qiso={:.5f}".format(*closed))
        c.check(f"Table row rho={rho}: 2^11 exact enumeration matches closed form", ok_enum)

    # Eq. (layers)
    c.check("Five independent layers at q=0.1 -> 1e-5", math.isclose(0.1 ** 5, 1e-5, rel_tol=1e-9))

    # Sec. sec:mas, Problem B: multi-type branching
    K = [[0.6, 0.8], [0.5, 0.2]]
    K2 = [[0.6, 0.4], [0.25, 0.2]]
    rK, rK2 = spectral_radius_2x2(K), spectral_radius_2x2(K2)
    c.check("rho(K) = 1.0633", close(rK, 1.0633, 5e-5), f"{rK:.6f}")
    c.check("rho(K') = 0.7742", close(rK2, 0.7742, 5e-5), f"{rK2:.6f}")
    cK, cK2 = cumulative(K, [1, 0], 10), cumulative(K2, [1, 0], 10)
    c.check("Depth-10 cumulative, K = 15.6356", close(cK, 15.6356, 5e-5), f"{cK:.6f}")
    c.check("Depth-10 cumulative, K' = 4.4808", close(cK2, 4.4808, 5e-5), f"{cK2:.6f}")
    inf2 = infinite_total_2x2(K2, [1, 0])
    c.check("Infinite-horizon total, K' = 4.7727", close(inf2, 4.7727, 5e-5), f"{inf2:.6f}")
    c.check("94% of K' total reached by depth 10", round(100 * cK2 / inf2) == 94, f"{100*cK2/inf2:.2f}%")
    c.check("K diverges (rho(K) > 1)", rK > 1)

    # Sec. sec:discussion: rare events, Eq. (rare)
    p = 7 / 32768
    c.check("p ~ 2.1e-4 (7 of 32,768)", close(p, 2.1e-4, 5e-6), f"{p:.3e}")
    pn = 1 - (1 - p) ** 1e4
    c.check("P_N at N=1e4 ~ 0.88", close(pn, 0.88, 5e-3), f"exact {pn:.4f}; exp approx {1-math.exp(-p*1e4):.4f}")
    n_needed = -math.log(0.05) / 1e-4
    c.check("Rule of three: ~3e4 trials to certify p<1e-4", 2.9e4 < n_needed < 3.1e4, f"{n_needed:.0f}")
    wl, wh = wilson(7, 32768)
    c.check("Wilson 95% CI ~ [1.0e-4, 4.4e-4]", close(wl, 1.0e-4, 5e-6) and close(wh, 4.4e-4, 5e-6),
            f"[{wl:.3e}, {wh:.3e}]")

    # Sec. sec:cases: case-matrix share
    c.check("NE share 56/80 = 70.0%", round(100 * 56 / 80, 1) == 70.0)

    return c.close()


if __name__ == "__main__":
    sys.exit(main())
