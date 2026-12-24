"""How undefined is a hole's decay time, relative to an outside observer?   (User's point, 2026-12-23.)
blackhole_time_slots.py counted the temporal slots for ONE fully defined future: an isolated hole with an ideal
surface. Here: how wide is the spread of futures. Light alone; known formulas; no targets.
   1  Each unit leaves at a chance moment. Waiting time for a unit when n slots are left: mean a sqrt(n), and
      chance waiting times have spread equal to their mean. Sum over all units -> spread of the whole time.
      Checked by direct simulation on a small hole.
   2  The whole time goes as mass cubed, so anything that might fall in moves it by 3 x (mass added / mass).
Run: python3 blackhole_time_undefined.py"""
from math import pi, sqrt
import numpy as np

G, c, hbar, yr = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 3.156e7
lP = sqrt(hbar * G / c ** 3); tP = lP / c
U = 2.701                                     # slots one unit takes

def spread_formula(N):                        # relative spread of the whole time, from chance emission moments
    return (3 * U / 2) / sqrt(2 * U) / sqrt(N)

if __name__ == "__main__":
    rng = np.random.default_rng(3)
    N = 20000.0
    n = np.arange(N, 0, -U)
    T = (rng.exponential(1.0, size=(4000, len(n))) * np.sqrt(n)).sum(axis=1)
    print(f"1  check on a small hole of {N:.0f} slots, 4000 futures: spread of whole time / mean = {T.std() / T.mean():.5f}; formula 1.743/sqrt(N) = {spread_formula(N):.5f}\n")
    print(f"   {'hole':>14} {'spatial slots N':>16} {'whole time (yr)':>16} {'relative spread':>16} {'spread (yr)':>12} {'spread in Planck ticks':>23} {'ticks / N':>10}")
    holes = (("1e12 kg", 1e12), ("1 solar mass", 1.98841e30), ("4.3e6 solar", 4.3e6 * 1.98841e30))
    for name, M in holes:
        r = 2 * G * M / c ** 2; Ns = pi * (r / lP) ** 2; Tw = 640 * pi * r ** 3 / (c * lP ** 2)
        rel = spread_formula(Ns)
        print(f"   {name:>14} {Ns:16.3e} {Tw / yr:16.2e} {rel:16.2e} {Tw * rel / yr:12.2e} {Tw * rel / tP:23.3e} {Tw * rel / tP / Ns:10.1f}")
    print("   The undefined part of the temporal count, in Planck ticks, is a fixed multiple of the SPATIAL slots:")
    print("   the more shells the hole has, the more temporal slots sit in the probability dimension, in direct proportion.\n")

    print("2  what one thing falling in does to the decay time of a 1 solar mass hole")
    M = 1.98841e30; r = 2 * G * M / c ** 2; Tw = 640 * pi * r ** 3 / (c * lP ** 2) / yr
    for name, m in (("one photon of the sky's light", 6.6e-4 * 1.602e-19 / c ** 2), ("one hydrogen atom", 1.6735e-27), ("one gram", 1e-3), ("the Moon", 7.35e22)):
        print(f"   {name:32} adds {m / M:9.2e} of its mass -> decay later by {3 * m / M * Tw:9.2e} years")
    kT_h = hbar * c ** 3 / (8 * pi * G * M) / 1.380649e-23
    print(f"   Its own heat is {kT_h:.2e} K, the sky's is 2.7 K: today it takes in more than it gives out. It can start to")
    print(f"   shrink only after space has stretched by a factor of {2.7255 / kT_h:.1e}.")
