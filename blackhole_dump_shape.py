"""A full dimension dumping its shells within one interval: does the shape match a hole's known radiation?
(User's proposal, 2026-12-23.)   The target here IS known: the standard time course of a radiating hole.
Three readings of "as the shells dump, the number occupied changes and speeds adjust" were written down
before comparing:
   A  one unit leaves per interval of the hole's OWN size (interval = time for light to cross it, r/c).
      Slots n go as r^2, so the interval goes as sqrt(n):   dn/dt = -1/sqrt(n)
   B  R3 against the ORIGINAL count: speed goes as sqrt(1 - n/N0):   dn/dt = -sqrt(1 - n/N0)
   C  the shell rule's own steps (whitehole_probability.py): rate n (N - n + 1)/N
Each is run from full to empty and its time rescaled to run 0 to 1. Known course, same scaling:
   slots left = (1 - t)^(2/3);   mass left = (1 - t)^(1/3);   power goes as (1 - t)^(-2/3).
Then, for the reading that fits: how many intervals per unit does the known rate need?
Run: python3 blackhole_dump_shape.py"""
from math import pi, sqrt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import zeta

def course(rate, n0=1.0, eps=1e-6):
    stop = lambda t, y: y[0] - eps
    stop.terminal = True
    sol = solve_ivp(lambda t, y: [-rate(max(y[0], 0.0))], [0, 1e6], [n0], events=stop, rtol=1e-10, atol=1e-13, dense_output=True, max_step=0.01)
    T = sol.t[-1]
    ts = np.linspace(0, 1, 11)
    return ts, np.array([sol.sol(t * T)[0] for t in ts])

if __name__ == "__main__":
    N = 2000
    readings = {"A  one unit per own-size interval": lambda n: 1 / sqrt(max(n, 1e-12)),
                "B  R3 against the original count": lambda n: sqrt(max(1 - n, 0)) + 1e-9,
                "C  the shell rule's own steps": lambda n: n * (1 - n + 1 / N) * N + 1e-9}
    ts = np.linspace(0, 1, 11); known = (1 - ts) ** (2 / 3)
    print("share of slots left, by fraction of the whole time")
    print(f"   {'':36}" + " ".join(f"{t:6.1f}" for t in ts) + "   worst gap")
    print(f"   {'known course (1 - t)^(2/3)':36}" + " ".join(f"{v:6.3f}" for v in known))
    for name, r in readings.items():
        _, n = course(r, n0=1.0 - (1e-9 if name[0] != "A" else 0))
        print(f"   {name:36}" + " ".join(f"{v:6.3f}" for v in n) + f"   {np.abs(n - known).max():.3f}")
    print()
    print("Reading A in closed form: n = (1 - t)^(2/3) exactly, so mass = (1 - t)^(1/3) and power = (1 - t)^(-2/3).")
    k = 32 * pi ** 4 / zeta(3)
    print(f"Intervals per unit that the known rate needs (light only, ideal surface): 32 pi^4 / zeta(3) = {k:.1f}")
    print("   (one unit = 2.70 slots; whole time = 640 pi r^3 / (c l_P^2); with one unit per interval it would be")
    print(f"    {2 * pi / (3 * 2.701):.3f} r^3 / (c l_P^2), shorter by that same factor)")
    G, c, hbar = 6.6743e-11, 2.99792458e8, 1.054571817e-34
    for name, M in (("1e12 kg", 1e12), ("1 solar mass", 1.98841e30)):
        r = 2 * G * M / c ** 2; T = 640 * pi * r ** 3 / (c * hbar * G / c ** 3)
        print(f"   {name:>13}: interval r/c = {r / c:.2e} s; whole time {T / 3.156e7:.2e} years; with one unit per interval {T / k / 3.156e7:.2e} years")
