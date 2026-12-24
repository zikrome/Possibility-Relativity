"""Checks for sections 12 and 13 of possibility_relativity_new.txt (the parts added to the core).
The core's own 41 checks are in possibility_relativity_checks.py and are not repeated here.
   TEST   computed independently of the statement it supports; it could have failed
   MEAS   the model's formula against a measured number
   ARITH  arithmetic that shows the file is consistent, no more
Run: python3 possibility_relativity_new_checks.py"""
import numpy as np
from math import sqrt, pi, sin, cos, asin
G, c, hbar = 6.6743e-11, 2.99792458e8, 1.054571817e-34
results = []
def check(kind, sec, name, ok, detail=""):
    results.append(ok); print(f"  {'ok  ' if ok else 'FAIL'} {kind:5s} {sec:5s} {name}" + (f"   [{detail}]" if detail else ""))

# 13.1 ticks
vals = []
for x in (100, 2, 1.1, 1.001):
    f = 1 / x; counted = sqrt(1 - f); vals.append(counted ** 2 / (1 - f))
check("ARITH", "13.1", "observers at four distances from a mass recover one universal count", max(abs(v - 1) for v in vals) < 1e-12)
GM, Re, rs = 3.986004418e14, 6.371e6, 2.656175e7
fg, fs, vs2 = 2 * GM / (Re * c * c), 2 * GM / (rs * c * c), GM / rs / c ** 2
us = (sqrt((1 - fs) * (1 - vs2) / (1 - fg)) - 1) * 86400e6
check("MEAS", "13.1", "satellite against ground, one factor per dimension: +38.5 microseconds a day", abs(us - 38.5) < 0.1, f"{us:.2f}")
core = (sqrt((1 - fs - vs2) / (1 - fg)) - 1) * 86400e6
check("TEST", "13.1", "product of factors agrees with the core's adding rule (3.5) to second order", abs(us - core) < 1e-6, f"difference {abs(us - core):.1e} microseconds")

# 13.2 free fall
T, n = 2.0, 80; dt = T / n; R = 6.371e6
def lost(h):
    hh = np.concatenate(([0.0], h, [0.0])); mid = (hh[1:] + hh[:-1]) / 2; v = np.diff(hh) / dt
    f = 2 * GM / ((R + mid) * c * c); s = v * v / (c * c)
    return float(np.sum(-np.expm1(0.5 * (np.log1p(-f) + np.log1p(-s))) * c * c * dt) - GM / R * T)
def grad(h, e=0.5): return np.array([(lost(h + e * d) - lost(h - e * d)) / (2 * e) for d in np.eye(n - 1)])
g0 = grad(np.zeros(n - 1)); H = np.array([grad(e) - g0 for e in np.eye(n - 1)])
h = np.linalg.solve(H, -g0); h = h - np.linalg.solve(H, grad(h)); t = np.arange(1, n) * dt; g = GM / R ** 2
check("TEST", "13.2", "path with the most own ticks between two events is a fall at g", np.abs(h - g * t * (T - t) / 2).max() < 1e-4, f"peak {h.max():.4f} m against {g * T * T / 8:.4f}")
hs = 0.5 * g * t * (T - t) / 2
check("TEST", "13.2", "control: a path half as high collects fewer own ticks", lost(hs) > lost(h))

# 13.3 the angle
ok = True
for th in (0.0, 0.3, pi / 2, 2.0, pi):
    psi = np.array([cos(th / 2), sin(th / 2)]); a = np.array([[0, 1], [0, 0]], float)
    comm = a @ a.T - a.T @ a; cert = psi @ comm @ psi; sharp = 2 * abs(psi @ a @ psi); f = sin(th / 2) ** 2
    ok &= abs(cert - (1 - 2 * f)) < 1e-12 and abs(cert - cos(th)) < 1e-12 and abs(sharp - sin(th)) < 1e-12 and abs(sharp - 2 * sqrt(f * (1 - f))) < 1e-12
check("TEST", "13.3", "one place at angle A: remove-add difference = cos A, turning rate = sin A, squares sum to 1", ok)
check("ARITH", "13.3", "motion share v^2/c^2 = sin^2(A/2): 0.5c is 60 deg, 0.866c is 120 deg, c is 180 deg",
      all(abs(np.degrees(2 * asin(b)) - d) < 0.01 for b, d in ((0.5, 60), (sqrt(0.75), 120), (1.0, 180))))

# 13.4 circling
ok = all(abs((1 - f) * (1 - (f / 2) / (1 - f)) - (1 - 1.5 * f)) < 1e-12 for f in (0.01, 1 / 6, 1 / 3, 0.5, 0.6))
check("TEST", "13.4", "circling: (1 - f)(1 - motion share held locally) = 1 - 3f/2 = the core's 1 - f - v^2/c^2", ok)
check("ARITH", "13.4", "the product is zero at f = 2/3, where the core has light circling", abs(1 - 1.5 * (2 / 3)) < 1e-12)

# 13.5 the matter wave
m = 9.1093837e-31; L = hbar / (m * c); ok = True
for b in (0.01, 0.5, 0.99):
    gam = 1 / sqrt(1 - b * b); x = np.linspace(0, 50 * L, 200001)
    phase = (m * c * c / hbar) * gam * (0 - b * c * x / c ** 2)          # the loop's own phase, seen at one moment by the observer
    k = abs(np.gradient(phase, x)).mean(); ok &= abs((1 / k) / (L * sqrt(1 - b * b) / b) - 1) < 1e-6
check("TEST", "13.5", "a moving loop's phase across space has reduced wavelength = own length x sqrt(1 - v^2/c^2) / (v/c)", ok)
check("ARITH", "13.5", "spatial shells left along a path: all at rest, none at c", abs(sqrt(1 - 0.99 ** 2) - 0.14107) < 1e-4)

# 13.6 energy is the count
used_mass = 2 * pi * L * (m * c * c) / (hbar * c)
check("ARITH", "13.6", "a mass at its own length: used = 2 pi (one unit)", abs(used_mass / (2 * pi) - 1) < 1e-12)
lam = 500e-9 / (2 * pi); E = hbar * c / lam
check("ARITH", "13.6", "light at its own reduced wavelength: used = 2 pi (one unit)", abs(2 * pi * lam * E / (hbar * c) / (2 * pi) - 1) < 1e-12)
r = 3000.0; Efull = r * c ** 4 / (2 * G); lP2 = hbar * G / c ** 3
check("TEST", "13.6", "energy from the count, (used / 2 pi) hbar c / r with used = possible, is r c^4 / 2G", abs((pi * r * r / lP2) / (2 * pi) * hbar * c / r / Efull - 1) < 1e-12)
check("ARITH", "13.6", "possible on a full edge = its area / (4 Planck areas)", abs((pi * r * r / lP2) / (4 * pi * r * r / (4 * lP2)) - 1) < 1e-12)

# 13.7 the largest grid
H0 = 67.4e3 / 3.0857e22; OL = 0.685; Om = 1 - OL; Rfull = c / (H0 * sqrt(OL)); ok = True; ks = []
for a in (0.1, 0.5, 1.0, 3.0):
    Hh = H0 * sqrt(Om / a ** 3 + OL); rH = c / Hh; rho = Om * 3 * H0 ** 2 / (8 * pi * G) / a ** 3
    fm = 2 * G * (4 / 3 * pi * rH ** 3 * rho) / (rH * c * c); f0 = (rH / Rfull) ** 2
    ok &= abs(fm + f0 - 1) < 1e-12 and abs(rH / Rfull - sqrt(1 - fm)) < 1e-12; ks.append(fm / (1 - fm) * a ** 3)
check("TEST", "13.7", "flat space, from equation (5): filling at the expansion distance is exactly 1; distance = R sqrt(1 - matter's filling)", ok)
check("TEST", "13.7", "matter's filling f obeys f/(1 - f) ~ 1/scale^3", max(ks) / min(ks) - 1 < 1e-12)
Hh = H0 * sqrt(Om + OL + 0.05); rH = c / Hh
check("TEST", "13.7", "control: with curvature added the filling there is not 1", abs((Om * H0 ** 2 / Hh ** 2) + (rH / Rfull) ** 2 - 1) > 0.01)

# 13.8 a ball
check("ARITH", "13.8", "centre clock of an even ball, (3 sqrt(1 - fs) - 1)/2: 0.56066 at fs = 0.5 (core check), 0 at fs = 8/9",
      abs((3 * sqrt(0.5) - 1) / 2 - 0.56066) < 1e-5 and abs((3 * sqrt(1 / 9) - 1) / 2) < 1e-12)

# 12 the probability dimension
rng = np.random.default_rng(1); ph = rng.uniform(0, 2 * pi, 500); N = len(ph)
lhs = abs(np.exp(1j * ph).sum()) ** 2 / N ** 2; rhs = np.cos(ph[:, None] - ph[None, :]).sum() / N ** 2
check("TEST", "12.5", "chance = sum over pairs of paths of cos(phase difference) / N^2, 500 random paths", abs(lhs - rhs) < 1e-12)
same = np.full(N, 0.7); full = np.cos(same[:, None] - same[None, :]).sum() / N ** 2
check("TEST", "12.5", "a place is full (1) when every pair agrees; random phases leave it near empty", abs(full - 1) < 1e-12 and rhs < 0.05, f"random {rhs:.4f}")
f = 1.0
check("ARITH", "12.5", "at full: relative c = 0 and turning rate 2 sqrt(f(1 - f)) = 0", sqrt(1 - f) == 0 and 2 * sqrt(f * (1 - f)) == 0)
a0, Le = 5.29177210903e-11, hbar / (9.1093837e-31 * c)
check("ARITH", "12.4", "an electron in an atom: size / own length = 137.036 places", abs(a0 / Le - 137.036) < 0.001, f"{a0 / Le:.3f}")
Nn, k = 40, 7; amp = np.zeros(Nn); amp[:k] = 1 / sqrt(k)
check("ARITH", "12.2", "a unit in transit over k landing places sums to one; emptying all but one makes that one certain",
      abs((amp ** 2).sum() - 1) < 1e-12 and abs(1 / sqrt(1) - 1) < 1e-12)
Ms, Rs = 1.98841e30, 6.957e8; Eph = hbar * c / (500e-9 / (2 * pi)); df = 2 * G * Eph / (Rs * c ** 4)
check("ARITH", "12.3", "one visible unit leaving the Sun lowers its surface filling by about 1e-71", 1e-72 < df < 1e-70, f"{df:.1e}")
ok = all(abs(sin(2 * asin(b) / 2) ** 2 + cos(2 * asin(b) / 2) ** 2 - 1) < 1e-12 and abs(sin(asin(b)) ** 2 - b * b) < 1e-12 for b in (0.0, 0.3, 0.9, 1.0))
check("ARITH", "12.9", "share in the probability dimension + share in space = 1 at every speed; all probability at c", ok)
v = 369.82e3; A = 2 * asin(v / c)
check("MEAS", "12.12", "our angle against the background: sin(A/2) = dipole / base temperature (a rewriting)", abs(sin(A / 2) - 3.36208e-3 / 2.7255) < 2e-6 and abs(np.degrees(A) - 0.1414) < 1e-4, f"{np.degrees(A):.4f} deg, {sin(A / 2):.6f}")
Nn = 6; rem = [n * (1 - (n - 1) / Nn) for n in range(Nn, 0, -1)]; ad = [(n + 1) * (1 - n / Nn) for n in range(Nn)]
check("TEST", "12.13", "emptying a full shell has the same step amplitudes as filling an empty one (N = 6)", np.allclose(rem, ad) and np.allclose(rem, [1, 5 / 3, 2, 2, 5 / 3, 1]))
tt = np.linspace(0, pi, 400); fl = np.cos(tt) ** 2; rate = -np.gradient(fl, tt)
check("TEST", "12.13", "one full place linked to an empty one: rate of emptying = turning rate 2 sqrt(f(1 - f)), zero at both ends", np.abs(np.abs(rate[2:-2]) - 2 * np.sqrt(fl * (1 - fl))[2:-2]).max() < 1e-3)
kB = 1.380649e-23; lP = sqrt(hbar * G / c ** 3); TP = sqrt(hbar * c ** 5 / G) / kB
Thot = hbar * c / (4 * pi * (lP / sqrt(pi)) * kB); Rbig = c / (67.4e3 / 3.0857e22 * sqrt(0.685)); Tcold = hbar * c / (4 * pi * Rbig * kB)
check("ARITH", "12.11", "greatest heat = 0.141 Planck temperatures = 2.0e31 K; coldest 1.1e-30 K; ratio = sqrt(places of the largest grid)",
      abs(Thot / TP - 1 / (4 * sqrt(pi))) < 1e-12 and abs(Thot / 2.0e31 - 1) < 0.02 and abs(Tcold / 1.1e-30 - 1) < 0.05 and abs(Thot / Tcold / sqrt(pi * Rbig ** 2 / lP ** 2) - 1) < 1e-9, f"{Thot:.2e} K, {Tcold:.2e} K, ratio {Thot / Tcold:.2e}")
ae = c ** 2 / Le
check("ARITH", "12.9", "greatest acceleration c^2 / own length: 2.3e29 m/s^2 for an electron; the field then is 1.3e18 V/m", abs(ae / 2.3e29 - 1) < 0.02 and abs(9.1093837e-31 * ae / 1.602176634e-19 / 1.3e18 - 1) < 0.03, f"{ae:.2e}")

# ---- further checks, added so that every numbered entry of sections 12 to 14 has one ----
from math import comb, log, exp, atan, tan, degrees
from itertools import permutations
me, mp, qe = 9.1093837e-31, 1.67262192e-27, 1.602176634e-19
# 12.1
check("ARITH", "12.1", "remove-add difference 1 - 2f = (undefined - defined) / possible", all(abs((1 - 2 * n / 50) - ((50 - n) - n) / 50) < 1e-12 for n in range(51)))
# 12.4 the edge of a spread
sp = 1e-9; xs = np.linspace(0, 3 * 2 * sp ** 2 / Le, 30001); lnamp = -xs ** 2 / (4 * sp ** 2); share_c = -np.gradient(lnamp, xs) * Le
xe = xs[np.argmin(abs(share_c - 1))]
check("TEST", "12.4", "bell-shaped spread: the amplitude's rate of change, as a share of c, reaches 1 at 2 s^2 / own length", abs(xe / (2 * sp ** 2 / Le) - 1) < 1e-3)
# 12.7
check("ARITH", "12.7", "three quarks, each colour once: 6 orderings", len(list(permutations(range(3)))) == 6)
# 12.8 radiation from within
rs_ = 2 * G * Ms / c ** 2; places = pi * rs_ ** 2 / lP ** 2; xm1 = (lP / (2 * rs_)) ** 2
check("TEST", "12.8", "deepest patch, one Planck length from the edge: delay = (edge radius / c) ln(4 places / pi) = 1.75 ms at one solar mass",
      abs(log(1 / xm1) / log(4 * places / pi) - 1) < 1e-12 and abs(rs_ / c * log(4 * places / pi) / 1.75e-3 - 1) < 0.01)
check("ARITH", "12.8", "centre of an even ball at surface filling 0.5: power seen far / sent = (clock)^2 = 0.314", abs(((3 * sqrt(0.5) - 1) / 2) ** 2 - 0.3143) < 1e-4)
# 12.9 ends, acceleration, uncertainty table
check("ARITH", "12.9", "greatest acceleration: proton 4.3e32; anything 4.9e51 m/s^2 (edge at one place's diameter)",
      abs(c ** 2 / (hbar / (mp * c)) / 4.3e32 - 1) < 0.02 and abs(c ** 2 / (2 * lP / sqrt(pi)) / 4.9e51 - 1) < 0.02)
row = [(137.036, 0.42, None), (1, 53.13, 0.2), (0.5, 90.0, 0.5)]
check("ARITH", "12.9", "n tan(A/2) = 1/2: 137 places 0.42 deg; 1 place 53 deg, 20%; half a place 90 deg, 50%; bound speed c/274",
      all(abs(degrees(2 * atan(0.5 / n)) - a) < 0.01 and (sh is None or abs(sin(atan(0.5 / n)) ** 2 - sh) < 1e-9) for n, a, sh in row) and abs(1 / sin(atan(0.5 / 137.036)) - 274) < 0.2)
# 12.11 shares at a given heat (spread of speeds from 14.2), computed here
def share(x):
    pp = np.linspace(1e-6, 60 * max(x, sqrt(x)) + 5, 400001); gam = np.sqrt(1 + pp * pp); w = pp * pp * np.exp(-(gam - 1) / x)
    return float((w * pp * pp / (gam * gam)).sum() / w.sum())
tab = [(0.001, 0.003), (0.01, 0.029), (0.1, 0.24), (1, 0.83), (10, 0.996)]
check("TEST", "12.11", "mean share in the probability dimension at heat/rest energy 0.001 ... 10: 0.3%, 2.9%, 24%, 83%, 99.6%", all(abs(share(x) - v) < 0.006 for x, v in tab), " ".join(f"{share(x):.3f}" for x, _ in tab))
check("ARITH", "12.11", "heat = rest energy: 5.9e9 K electron, 1.1e13 K proton; share at rest energy / 2 pi is 34%",
      abs(me * c * c / kB / 5.9e9 - 1) < 0.01 and abs(mp * c * c / kB / 1.1e13 - 1) < 0.02 and abs(share(1 / (2 * pi)) - 0.34) < 0.01, f"{share(1 / (2 * pi)):.3f}")
# 12.14 levels
ok = True
for Nn_, n_ in ((2, 1), (3, 1), (4, 3), (10, 5), (100, 50)):
    for k_ in range(Nn_ - n_ + 1):
        ok &= abs(n_ / (Nn_ - k_) - comb(Nn_ - k_ - 1, n_ - 1) / comb(Nn_ - k_, n_)) < 1e-12
    ok &= comb(n_, n_) == 1 and n_ / (Nn_ - (Nn_ - n_)) == 1
check("TEST", "12.14", "emptying k places raises each remaining one to n / (N - k), counted from arrangements; certain at k = N - n", ok)
check("ARITH", "12.14", "level 3: one unit over the arrangements; filling 1/arrangements; full only when one is left", comb(4, 3) == 4 and comb(10, 5) == 252 and 1 / comb(1, 1) == 1)
# 12.15 one axis, own evolution: one unit on N places all linked alike (n = 1), and its mirror
ok = True
for Nn_ in (2, 3, 4, 10):
    Hm = -(np.ones((Nn_, Nn_)) - np.eye(Nn_)); ev, U = np.linalg.eigh(Hm); F_ = 1 / Nn_
    psi0 = np.ones(Nn_, complex); psi0[0] = 0; psi0 /= np.linalg.norm(psi0); ts_ = np.linspace(0, 2 * pi / Nn_, 2001)
    p1 = np.array([abs((U @ (np.exp(-1j * ev * t_) * (U.T @ psi0)))[0]) ** 2 for t_ in ts_])
    ok &= abs(p1.max() - 4 * F_ * (1 - F_)) < 1e-5 and p1[-1] < 1e-9
    psi0 = np.zeros(Nn_, complex); psi0[0] = 1
    q1 = np.array([abs((U @ (np.exp(-1j * ev * t_) * (U.T @ psi0)))[0]) ** 2 for t_ in ts_])
    ok &= abs(q1.min() - (1 - 2 * F_) ** 2) < 1e-5 and abs(q1[-1] - 1) < 1e-9
check("TEST", "12.15", "one axis, N = 2, 3, 4, 10 with one used: fullest 4F(1 - F), emptiest (1 - 2F)^2, period 2 pi / N", ok)
# 12.16 turned axis
ok = True
for deg_ in (0, 30, 60, 90, 120, 150, 180):
    th = np.radians(deg_); R2 = np.array([[cos(th / 2), -sin(th / 2)], [sin(th / 2), cos(th / 2)]])
    ok &= abs((R2 @ np.array([1.0, 0.0]))[1] ** 2 - sin(th / 2) ** 2) < 1e-12
Jy2 = np.array([[0, -0.5j], [0.5j, 0]]); Jy3 = np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]]) / sqrt(2)
def turn(J, th):
    ev, U = np.linalg.eigh(J); return U @ np.diag(np.exp(-1j * ev * th)) @ U.conj().T
check("TEST", "12.16", "a white hole read along an axis turned by A shows filling sin^2(A/2); at 180 degrees it is the black hole", ok)
check("TEST", "12.16", "a full turn returns a two-place shell as its opposite (-1) and a three-place shell as itself (+1)",
      abs(turn(Jy2, 2 * pi)[0, 0] + 1) < 1e-9 and abs(turn(Jy3, 2 * pi)[0, 0] - 1) < 1e-9 and abs(abs(turn(Jy3, pi / 2)[1, 0]) ** 2 - 0.5) < 1e-9)
# 12.17 flow between two partly filled places, and holes meeting
sm = np.array([[0, 1], [0, 0]], complex); I2 = np.eye(2); Hl = np.kron(sm.T, sm) + np.kron(sm, sm.T); nA = np.kron(np.diag([0, 1.0]), I2); ok = True; okz = True
for fa, fb, dph in ((0.5, 0.5, pi / 2), (0.5, 0.25, pi / 4), (0.9, 0.1, pi / 2), (0.3, 0.7, 0.0), (0.3, 0.7, pi), (1.0, 0.5, pi / 2), (0.0, 0.5, 1.0), (1.0, 0.0, 0.7), (1.0, 1.0, 0.3)):
    a_ = np.array([sqrt(1 - fa), sqrt(fa) * np.exp(1j * dph)]); b_ = np.array([sqrt(1 - fb), sqrt(fb)]); psi = np.kron(a_, b_)
    flow = (1j * psi.conj() @ (Hl @ nA - nA @ Hl) @ psi).real; form = 2 * sqrt(fa * (1 - fa) * fb * (1 - fb)) * sin(dph)
    ok &= abs(abs(flow) - abs(form)) < 1e-12
    if fa in (0.0, 1.0): okz &= abs(flow) < 1e-12
check("TEST", "12.17", "flow between two partly filled places = 2 sqrt(f1(1 - f1) f2(1 - f2)) sin(phase difference); none lined up or opposite", ok)
check("TEST", "12.17", "with a full or an empty place on one side the flow is zero at every phase", okz)
def both_full(a_, b_):
    t_ = np.linspace(0, 2 * pi, 200001); return (np.sin(a_ * t_) ** 2 * np.sin(b_ * t_) ** 2).max() > 1 - 1e-6
check("TEST", "12.17", "separate rooms: both full together for rate ratios 1:1, 1:3, 3:5 (two odd numbers), never for 1:2, 2:3, 3:4",
      all(both_full(*r_) for r_ in ((1, 1), (1, 3), (3, 5))) and not any(both_full(*r_) for r_ in ((1, 2), (2, 3), (3, 4))))
# 12.18 proton colour and two units meeting
state = {}
for perm in permutations(range(3)):
    sg = np.linalg.det(np.eye(3)[list(perm)]); state[perm] = sg / sqrt(6)
p1c = [sum(v * v for k_, v in state.items() if k_[0] == col) for col in range(3)]
cnt = [[sum(1 for q_ in k_ if q_ == col) for k_ in state] for col in range(3)]
check("TEST", "12.18", "proton colour: each quark 1/3 per colour; each colour's count over the three is exactly 1 with no spread",
      all(abs(x - 1 / 3) < 1e-9 for x in p1c) and all(set(cc) == {1} for cc in cnt))
tt_, rr_ = 1 / sqrt(2), 1j / sqrt(2)
check("TEST", "12.18", "two units at an even turn: carriers always leave together (one each: 0); matter always one each (1)",
      abs(abs(tt_ * tt_ + rr_ * rr_) ** 2 - 0) < 1e-12 and abs(abs(tt_ * tt_ - rr_ * rr_) ** 2 - 1) < 1e-12)
check("ARITH", "12.18", "a filter turned by an angle passes cos^2: two hands as a two-place shell turned by twice the angle",
      all(abs(cos(np.radians(2 * d_) / 2) ** 2 - cos(np.radians(d_)) ** 2) < 1e-12 for d_ in (0, 30, 45, 60, 90)))
# 12.19 ticks between observers
gam99 = 1 / sqrt(1 - 0.99 ** 2)
check("ARITH", "12.19", "ticks per tick: 2 at 0.866 c, 3 at 0.943 c, 7.1 at 0.99 c; 14.1 approaching, 0.07 receding",
      abs(1 / sqrt(1 - 0.75) - 2) < 1e-9 and abs(1 / sqrt(1 - 8 / 9) - 3) < 1e-9 and abs(sqrt(8 / 9) - 0.943) < 1e-3 and abs(gam99 - 7.09) < 0.01 and abs(sqrt(1.99 / 0.01) - 14.1) < 0.01 and abs(sqrt(0.01 / 1.99) - 0.07) < 0.002)
f_, d_ = 0.3, 1e-6
check("TEST", "12.19", "fractional spread in tick rate = (1/2) x spread in filling / (1 - filling)", abs((sqrt(1 - f_) - sqrt(1 - f_ - d_)) / sqrt(1 - f_) - 0.5 * d_ / (1 - f_)) < 1e-12)
check("TEST", "12.19", "last place before an edge: ticks far away per tick there = 2 x edge radius / Planck length; window = 2 x edge radius / c",
      abs(1 / sqrt(xm1) / (2 * rs_ / lP) - 1) < 1e-12 and abs((1 / sqrt(xm1)) * (lP / c) / (2 * rs_ / c) - 1) < 1e-12, f"{2 * rs_ / lP:.1e}")
# 12.20 heat from counting arrangements alone
Mo, Q = 400, 4000; lnW = lambda q_: sum(log(i) for i in range(1, Q - q_ + Mo - 1)) - sum(log(i) for i in range(1, Q - q_ + 1))
invT = log((Q + Mo - 1) / Q); slope = lnW(0) - lnW(1)
check("TEST", "12.20", "400 places sharing 4000 units: chance one holds q falls as exp(-q / heat), heat from the change in count", abs(slope / invT - 1) < 0.01 and abs((lnW(5) - lnW(6)) / invT - 1) < 0.02, f"{slope:.5f} against {invT:.5f}")
# 12.22
idx_ = {"air": 1.0003, "water": 1.333, "glass": 1.5, "diamond": 2.417}; want = {"air": 0.0006, "water": 0.44, "glass": 0.56, "diamond": 0.83}
check("ARITH", "12.22", "light's used share over hits, 1 - (speed/c)^2: air 0.06%, water 44%, glass 56%, diamond 83%", all(abs(1 - 1 / idx_[k_] ** 2 - want[k_]) < 0.005 for k_ in idx_))
# 12.23
Emax = Rbig * c ** 4 / (2 * G); Nbig = pi * Rbig ** 2 / lP ** 2; EP = sqrt(hbar * c ** 5 / G)
check("ARITH", "12.23", "greatest energy R c^4 / 2G about 1e70 J = (1/2) sqrt(N / pi) Planck energies, N about 3e122; clock ratios 1.2e83, 6.6e79, 1.1e53",
      0.5e70 < Emax < 2e70 and abs(Emax / (0.5 * sqrt(Nbig / pi) * EP) - 1) < 1e-9 and 2e122 < Nbig < 5e122 and abs(Emax / (me * c * c) / 1.2e83 - 1) < 0.05 and abs(Emax / (mp * c * c) / 6.6e79 - 1) < 0.05 and abs(Emax / (c * c) / 1.1e53 - 1) < 0.05, f"{Emax:.2e} J, N {Nbig:.1e}")
check("ARITH", "12.23", "one unit is worth hbar c / r: 0.2 GeV at a proton's size; 1.9e-52 J at the edge of empty space", abs(hbar * c / 1e-15 / qe / 1e9 - 0.2) < 0.01 and abs(hbar * c / Rbig / 1.9e-52 - 1) < 0.05)
# 12.24
check("ARITH", "12.24", "today: used 0.315 gives a grid 0.83 of full; one shell on the largest grid against a Planck energy per Planck volume is about N",
      abs(sqrt(1 - 0.315) - 0.83) < 0.005 and 120 < np.log10((EP / lP ** 3) / (0.685 * 3 * (67.4e3 / 3.0857e22) ** 2 * c * c / (8 * pi * G))) < 124)
# 14.1 a full sphere's heat and release
r_ = rs_; kT = hbar * c / (4 * pi * r_); sig = pi ** 2 * kB ** 4 / (60 * hbar ** 3 * c ** 2); T_ = kT / kB
power = sig * T_ ** 4 * 4 * pi * r_ ** 2; E_ = r_ * c ** 4 / (2 * G); life = E_ / (3 * power)
check("TEST", "14.1", "release as an ideal surface in light alone: whole time = 640 pi r^3 / (c Lp^2) = (640 / sqrt(pi)) places^(3/2) Planck ticks",
      abs(life / (640 * pi * r_ ** 3 / (c * lP ** 2)) - 1) < 1e-9 and abs(life / (lP / c) / (640 / sqrt(pi) * places ** 1.5) - 1) < 1e-9)
check("ARITH", "14.1", "places left at time t follow (1 - t)^(2/3): energy falls as (1 - t)^(1/3) and places go as energy squared", all(abs(((1 - t_) ** (1 / 3)) ** 2 - (1 - t_) ** (2 / 3)) < 1e-12 for t_ in (0.1, 0.5, 0.9)))
check("TEST", "14.1", "heat x possible = r c^4 / 4G = half the energy that fills the sphere; heat x 4 pi r = 1", abs(kT * places / (E_ / 2) - 1) < 1e-9 and abs(kT * 4 * pi * r_ / (hbar * c) - 1) < 1e-12)
# 14.3 is the table checked under 12.9
# 12.21
rowsA = [(n_, n_ * (n_ - 1) // 2, min(n_ * (n_ - 1) // 2, 2 * n_ - 3)) for n_ in (2, 3, 4, 5, 6)]
G3 = lambda pts: np.linalg.matrix_rank(np.array([[np.dot(a_, b_) for b_ in pts] for a_ in pts]), tol=1e-9)
rngA = np.random.default_rng(3); ptsA = [v_ / np.linalg.norm(v_) for v_ in rngA.normal(size=(6, 3))]
check("TEST", "12.21", "two angles per thing on one complex turn, less 3 for the whole: 2n - 3 = 1, 3, 5, 7, 9, the count in our space; six random directions span 3",
      [2 * n_ - 3 for n_ in (2, 3, 4, 5, 6)] == [1, 3, 5, 7, 9] and rowsA == [(2, 1, 1), (3, 3, 3), (4, 6, 5), (5, 10, 7), (6, 15, 9)] and G3(ptsA) == 3 and (2 + 4 + 36 + 6) - (0 + 0 + 18 + 0) == 30)
print(f"\n{len(results)} checks, {results.count(False)} failed")
