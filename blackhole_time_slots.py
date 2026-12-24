"""The temporal slots of a hole's decay, produced from the model's own counts.   (User's direction, 2026-12-23.)
Steps, each from something already in the files (units: hbar = c = k = 1, l_P^2 = G = 1):
   1  possible = pi r^2 on the edge, and the edge is full: used = possible, with E = r/2.   (core 3.1)
   2  the hole's heat from the count alone: 1/T = d(possible)/dE.                          (count -> heat)
   3  a carrier's shell has no limit on places, so a place at heat T holds 1/(e^(w/T) - 1). (shell rule, N unlimited)
      Summed over places this gives what one kind of radiation carries away per area and time.
   4  the edge sends that out over its own area 4 pi r^2 (ideal surface: nothing turned back).
   5  each interval (light crossing the hole's own size, r) removes that energy; possible falls with it.
   6  count the intervals from full to gone: these are the temporal slots.
Compared at the end with the known whole time, 640 pi r^3 / (c l_P^2) for light alone.
Run: python3 blackhole_time_slots.py"""
from math import pi, exp, sqrt
from scipy.integrate import quad

def heat(r, h=1e-6):
    poss = lambda E: pi * (2 * E) ** 2                      # r = 2E
    E = r / 2
    return 1 / ((poss(E + h) - poss(E - h)) / (2 * h))

def flux_per_kind(T):
    """energy per area per time carried off by ONE kind (one hand) of carrier at heat T, from the shell's filling"""
    dens = quad(lambda w: w ** 3 / (2 * pi ** 2) / (exp(w / T) - 1), 1e-12, 60 * T, epsabs=0, epsrel=1e-12)[0]
    return dens / 4                                          # share of it crossing a surface outward

if __name__ == "__main__":
    r = 1000.0
    T = heat(r)
    print(f"2  heat from the count: T x 4 pi r = {T * 4 * pi * r:.9f}   (known: exactly 1)")
    f1 = flux_per_kind(T)
    print(f"3  one kind's outflow / T^4 = {f1 / T ** 4:.9f}   (known: pi^2/120 = {pi ** 2 / 120:.9f})")
    for g, label in ((2, "light alone"), (4, "light and gravity's ripples"), (106.75, "every kind in the heat count")):
        P = g * f1 * 4 * pi * r * r
        dE = P * r                                           # one interval = r
        dposs = 4 * pi * r * dE                              # d(pi r^2) with dr = 2 dE
        per_slot = 1 / dposs
        total = per_slot * pi * r * r                        # exact: dposs per interval does not depend on r
        # whole time: sum of intervals, each of length r, as r runs down:  dt = r x per_slot x d(pi r^2)
        whole = per_slot * 2 * pi * r ** 3 / 3
        print(f"   {label:30} possible falls by {dposs:.6e} per interval -> {per_slot:9.3f} temporal intervals per spatial slot"
              f" (1920/g = {1920 / g:9.3f}); whole time / r^3 = {whole / r ** 3:9.3f} (1280 pi/g = {1280 * pi / g:9.3f})")
    print(f"\n   known whole time for light alone: 640 pi r^3 = {640 * pi:.3f} r^3   <- reproduced above")
    print("\n6  the temporal slots, two ways of cutting time into intervals (light alone)")
    G, c, hbar = 6.6743e-11, 2.99792458e8, 1.054571817e-34
    lP = sqrt(hbar * G / c ** 3)
    print(f"   {'hole':>14} {'spatial slots':>14} {'own-size intervals (960 x)':>27} {'Planck ticks 640 pi (r/l_P)^3':>30} {'years':>10}")
    for name, M in (("1e12 kg", 1e12), ("1 solar mass", 1.98841e30), ("4.3e6 solar", 4.3e6 * 1.98841e30)):
        rr = 2 * G * M / c ** 2; ns = pi * (rr / lP) ** 2
        print(f"   {name:>14} {ns:14.3e} {960 * ns:27.3e} {640 * pi * (rr / lP) ** 3:30.3e} {640 * pi * rr ** 3 / (c * lP ** 2) / 3.156e7:10.2e}")
    print("   In Planck ticks: temporal slots = (640 / sqrt(pi)) x (spatial slots)^(3/2). Time is counted like a volume,")
    print("   the edge like an area. Part-way through: temporal share left = (spatial share left)^(3/2).")
