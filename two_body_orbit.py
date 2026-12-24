"""Two comparable masses: how do two fillings combine when neither is a background? (2026-12-23)
Stated before computing. Test: the turning of an orbit's closest point, per orbit. Known for any two masses:
   6 pi G (m1 + m2) / (c^2 p),  p = the orbit's half-width across its focus;  it depends on the TOTAL mass
   only, not on how it is shared. (Mercury 43"/century; double pulsars confirm it with unequal and
   near-equal masses to better than 0.1%, from memory.)
One small body round a large one follows from the exact one-mass solution, which the model has (4A): that
case is a consistency check. For two comparable masses the model has to say what each body's STRENGTH as a
source is, when it sits inside the other's filling. The model's rules give one answer, named first:
   C1 R3 ON THE SOURCE: a body sitting in a filling f has its rate slowed by sqrt(1 - f), so its energy as
      seen from outside, and with it the filling it makes, is reduced by the same factor. ("Seen from
      afar fillings add; on the spot the rates multiply.") Together with the rules already used for
      waves: speed filling, momentum links, delay at c.
Readings that drop one thing, to see what is needed:
   C2 bare sources: each body fills as if the other were not there
   C3 no multiplying of rates near one mass (the square term of the exact solution left out)
The equations of motion are the known ones [Einstein, Infeld, Hoffmann], written so each rule is one term;
I know they give the known answer with every term in. What can fail: whether the term the model's R3
supplies for the source is the right one with the right size (C1 against C2), for unequal AND equal masses.
Units G = c = 1. Run: python3 two_body_orbit.py"""
import numpy as np
from math import pi, sqrt
from scipy.integrate import solve_ivp

def accel(xa, va, xb, vb, ma, mb, src, sq):
    d = xa - xb; r = np.linalg.norm(d); n = d / r                    # n points from b to a
    ab_newton = mb * 0 + ma * d / r ** 3                             # Newtonian acceleration of b (toward a)
    bracket = 1 - (2 + 2 * sq) * mb / r - src * ma / r + va @ va + 2 * vb @ vb - 4 * va @ vb - 1.5 * (n @ vb) ** 2 + 0.5 * (-d) @ ab_newton
    return -mb * n / r ** 2 * bracket + mb / r ** 2 * (n @ (4 * va - 3 * vb)) * (va - vb) + 3.5 * mb * ab_newton / r
def advance(m1, m2, src=1.0, sq=1.0, p=4000.0, e=0.3, orbits=4):
    M = m1 + m2; rp = p / (1 + e); vp = sqrt(M * (1 + e) / rp)       # start at closest approach, Newtonian values
    y0 = np.concatenate([[rp * m2 / M, 0, 0], [-rp * m1 / M, 0, 0], [0, vp * m2 / M, 0], [0, -vp * m1 / M, 0]])
    def f(t, y):
        x1, x2, v1, v2 = y[0:3], y[3:6], y[6:9], y[9:12]
        return np.concatenate([v1, v2, accel(x1, v1, x2, v2, m1, m2, src, sq), accel(x2, v2, x1, v1, m2, m1, src, sq)])
    def peri(t, y): d = y[0:3] - y[3:6]; return d @ (y[6:9] - y[9:12])
    peri.direction = 1
    T = 2 * pi * sqrt((p / (1 - e * e)) ** 3 / M)
    s = solve_ivp(f, (0, (orbits + 0.3) * T), y0, events=peri, rtol=1e-12, atol=1e-12, method="DOP853")
    ang = []; ps = []
    for ye in s.y_events[0]:
        d = ye[0:3] - ye[3:6]; v = ye[6:9] - ye[9:12]; ang.append(np.arctan2(d[1], d[0])); L = d[0] * v[1] - d[1] * v[0]; ps.append(L * L / M)
    ang = np.unwrap(ang); per = np.mean(np.diff(ang)) if len(ang) > 1 else ang[0]
    per = per % (2 * pi) if len(ang) > 1 else per
    return per / (6 * pi * M / np.mean(ps))
if __name__ == "__main__":
    print("turning of the closest point per orbit / (6 pi M / p);  known: 1 for every sharing of the mass\n")
    print(f"{'reading':46} {'one small body':>15} {'masses 3 : 1':>13} {'equal masses':>13}")
    for name, src, sq in (("C1 R3 on the source (all the model's rules)", 1, 1), ("C2 bare sources", 0, 1), ("C3 no multiplying of rates (no square term)", 1, 0)):
        v = [advance(1 - q, q, src, sq) for q in (1e-7, 0.25, 0.5)]
        print(f"{name:46} {v[0]:15.4f} {v[1]:13.4f} {v[2]:13.4f}")
    print("\n(expected for C2 if the missing term acts as worked out by hand: 1 + (share product)/3 = 1.0000, 1.0625, 1.0833)")
