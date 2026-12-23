"""Checks for possibility_relativity_core.txt (version 1.2). Run: python3 possibility_relativity_checks.py
Needs numpy, scipy, mpmath. Takes about ten seconds. Each block names the section it supports.

Every check is labelled by what kind of thing it is:
   TEST    computed independently of the statement it supports; it could have failed
   MEAS    the model's formula against a measured number (general relativity or the Standard Model
           passes the same comparison, so these do not favour the model over them)
   ARITH   arithmetic or algebra on numbers typed in; it confirms the file is consistent, no more
Version 1.1 of this script (13 checks) is kept as possibility_relativity_checks_1.1.py."""
from itertools import product, combinations
from fractions import Fraction as F
from math import pi, sqrt, cos, sin
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import minimize_scalar
import mpmath as mp

fails, tally = 0, {}
def show(kind, name, value, ok):
    global fails
    fails += (not ok); tally[kind] = tally.get(kind, 0) + 1
    print(("ok    " if ok else "FAIL  ") + f"{kind:5} " + name + ": " + str(value))
fl = lambda xs, n=4: [round(float(x), n) for x in xs]
rng = np.random.default_rng(2)

# ------------------------------------------------------------------ section 2: one shell
def ops(N):
    add = np.zeros((N + 1, N + 1))
    for n in range(N): add[n + 1, n] = sqrt((n + 1) * (1 - n / N))
    return add, add.T
worst = 0
for N in (1, 2, 5, 1000):
    add, rem = ops(N); worst = max(worst, np.abs(np.diag(rem @ add - add @ rem)[:N] - (1 - 2 * np.arange(N) / N)).max())
show("TEST", "2 remove-add minus add-remove against 1 - 2f, N = 1, 2, 5, 1000, largest gap", f"{worst:.1e}", worst < 1e-12)
add, rem = ops(1); anti = np.diag(rem @ add + add @ rem)
show("TEST", "2 one place: remove-add plus add-remove", fl(anti), np.allclose(anti, 1))
st = np.array([sqrt(.8), sqrt(.2)]); turn = st @ (add + rem) @ st
show("TEST", "2 and 4: one place with shares 0.8 and 0.2 turns at the loop rate of 0.6c", round(float(turn), 6), abs(turn - sqrt(1 - .36)) < 1e-12)

# ------------------------------------------------------------------ section 3: general relativity
# 3.2 step 1, first line: f = (r^2/6) x curvature of space, small ball, random curvature
A = rng.normal(size=(3, 3)); Ein = (A + A.T) / 2
eps = np.zeros((3, 3, 3))
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    eps[i, j, k], eps[i, k, j] = 1, -1
Riem = -np.einsum('ikm,jln,mn->ikjl', eps, eps, Ein)
Rs = np.einsum('ikik', Riem)
gx, gw = np.polynomial.legendre.leggauss(40)
phis = np.linspace(0, 2 * pi, 80, endpoint=False)
def areal_radius(l):
    total = 0
    for c, w in zip(gx, gw):
        s = sqrt(1 - c * c)
        for p in phis:
            u = np.array([s * cos(p), s * sin(p), c]) * l
            e = (np.array([c * cos(p), c * sin(p), -s]), np.array([-sin(p), cos(p), 0]))
            g = np.eye(3) - np.einsum('ikjl,k,l->ij', Riem, u, u) / 3
            total += w * 2 * pi / 80 * l * l * sqrt(np.linalg.det(np.array([[a @ g @ b for b in e] for a in e])))
    return sqrt(total / (4 * pi))
ratios = []
for l in (0.08, 0.04, 0.02):
    d = l * 1e-3
    f = 1 - ((areal_radius(l + d) - areal_radius(l - d)) / (2 * d)) ** 2
    ratios.append(f / (areal_radius(l) ** 2 * Rs / 6))
show("TEST", "3.2 eq (2), first line: ratio at sizes 0.08, 0.04, 0.02 (must close on 1)", fl(ratios),
     abs(ratios[2] - 1) < 5e-4 and abs(ratios[2] - 1) < abs(ratios[1] - 1) < abs(ratios[0] - 1))

# 3.2 step 1, second line (Gauss): curvature of the space at right angles to u = 2 G_ab u^a u^b,
# for a random curvature of space and time and a random observer
eta = np.diag([-1., 1, 1, 1]); R4 = np.zeros((4, 4, 4, 4))
for _ in range(6):
    a, b = (lambda m: (m + m.T) / 2)(rng.normal(size=(4, 4))), (lambda m: (m + m.T) / 2)(rng.normal(size=(4, 4)))
    R4 += np.einsum('ac,bd->abcd', a, b) - np.einsum('ad,bc->abcd', a, b) + np.einsum('ac,bd->abcd', b, a) - np.einsum('ad,bc->abcd', b, a)
Ric = np.einsum('ac,abcd->bd', eta, R4); Rsc = np.einsum('bd,bd', eta, Ric); G4 = Ric - Rsc * eta / 2
v = rng.normal(size=3); v *= 0.6 / np.linalg.norm(v); gam = 1 / sqrt(1 - v @ v); u = np.r_[gam, gam * v]
h = eta + np.outer(u, u)                                     # raised indices: eta is its own inverse
space_curv = np.einsum('ac,bd,abcd', h, h, R4)
show("TEST", "3.2 eq (2), second line: curvature of space / (2 G_ab u u)", round(float(space_curv / (2 * u @ G4 @ u)), 12),
     abs(space_curv / (2 * u @ G4 @ u) - 1) < 1e-10)

# 3.2 step 4: ten observers fix all ten components
rows = []
for _ in range(10):
    v = rng.normal(size=3); v *= 0.8 * rng.random() / np.linalg.norm(v)
    g = 1 / sqrt(1 - v @ v); u = np.r_[g, g * v]
    rows.append([u[i] * u[j] * (1 if i == j else 2) for i in range(4) for j in range(i, 4)])
rank = np.linalg.matrix_rank(np.array(rows))
show("TEST", "3.2 step 4, independent conditions from 10 observers", rank, rank == 10)

# 3.4: one mass (G = c = M = 1, f = 2/r)
r0, dr = 5.0, 1e-5; rate = lambda r: sqrt(1 - 2 / r)
pull = (np.log(rate(r0 + dr)) - np.log(rate(r0 - dr))) / (2 * dr) * sqrt(1 - 2 / r0)      # slope of ln(rate) per outward length
show("TEST", "3.4 pull from the slope of the clock rate / (M / (r^2 sqrt(1 - f)))", round(pull / (1 / (r0 ** 2 * sqrt(1 - 2 / r0))), 9),
     abs(pull * r0 ** 2 * sqrt(1 - 2 / r0) - 1) < 1e-8)
best = minimize_scalar(lambda r: -sqrt(1 - 2 / r) / r, bounds=(2.05, 20), method="bounded", options={"xatol": 1e-10}).x
show("TEST", "3.4 light circles where the sideways turning rate c sqrt(1 - f) / r is greatest: f", round(2 / best, 6), abs(2 / best - 2 / 3) < 1e-5)
# clocks inside matter: a ball of constant density, surface filling 0.5; the slope formula with pressure,
# and pressure held up by (density + pressure) x that slope, against the exact inside solution
Rb = 4.0; rho = 3 / (4 * pi * Rb ** 3)
def rhs(r, y):
    f = 2 * r * r / Rb ** 3; slope = (f / r + 8 * pi * y[0] * r) / (2 * (1 - f))
    return [-(rho + y[0]) * slope, slope]
sol = solve_ivp(rhs, (Rb, 1e-6), [0, np.log(sqrt(1 - 2 / Rb))], rtol=1e-11, atol=1e-13)
centre = np.exp(sol.y[1, -1]); exact = 1.5 * sqrt(1 - 2 / Rb) - 0.5
show("TEST", "3.4 clock rate at the centre of a ball of constant density, model / exact", (round(float(centre), 6), round(exact, 6)), abs(centre - exact) < 1e-6)
flat = np.exp(solve_ivp(lambda r, y: [(2 * r / Rb ** 3) / (2 * (1 - 2 * r * r / Rb ** 3))], (Rb, 1e-6), [np.log(sqrt(1 - 2 / Rb))], rtol=1e-11).y[0, -1])
show("TEST", "3.4 ...the same with pressure left out of the slope (must NOT agree)", round(float(flat), 6), abs(flat - exact) > 0.01)

# 3.5: adding rule against the exact clock rate for one mass, sideways motion
f, v = 0.2, 0.3
clock = sqrt(-np.array([1, v]) @ np.diag([-(1 - f), 1]) @ np.array([1, v]))
show("ARITH", "3.5 adding rule, sideways", round(clock, 6), abs(clock - sqrt(1 - f - v * v)) < 1e-12)

# 3.6: filling F on the equator reproduces the known edge condition (mass, spin, charge, empty space)
M, a, Q, R, worst = 1.0, 0.6, 0.3, 30.0, 0
for r in (1.5, 3.0, 8.0, 20.0):
    Fill = 2 * M / r - Q * Q / r ** 2 + (r * r + a * a) / R ** 2
    known = (r * r + a * a) * (1 - r * r / R ** 2) - 2 * M * r + Q * Q
    worst = max(worst, abs((r * r + a * a - r * r * Fill) - known))
show("ARITH", "3.6 edge condition against the known solution, largest gap", f"{worst:.1e}", worst < 1e-9)

# 3.6: the known solution for a spinning, charged mass in empty space, at a general point off the equator,
# put into equation (5) with the charge's own field as the source. Derivatives by differences, 40 digits.
mp.mp.dps = 40
Mm, am, Qm, Rm = mp.mpf(1), mp.mpf("0.6"), mp.mpf("0.3"), mp.mpf(30); Lam = 3 / Rm ** 2; Xi = 1 + am ** 2 / Rm ** 2
def forms(x):
    r, th = x[1], x[2]; s, c = mp.sin(th), mp.cos(th); rho2 = r * r + am * am * c * c
    Dr = (r * r + am * am) * (1 - r * r / Rm ** 2) - 2 * Mm * r + Qm ** 2; Dth = 1 + am * am * c * c / Rm ** 2
    w1 = [1, 0, 0, -am * s * s / Xi]; w2 = [am, 0, 0, -(r * r + am * am) / Xi]
    return r, s, rho2, Dr, Dth, w1, w2
def metric(x):
    r, s, rho2, Dr, Dth, w1, w2 = forms(x); g = mp.zeros(4, 4)
    for i in range(4):
        for j in range(4): g[i, j] = -Dr / rho2 * w1[i] * w1[j] + Dth * s * s / rho2 * w2[i] * w2[j]
    g[1, 1] += rho2 / Dr; g[2, 2] += rho2 / Dth
    return g
def potential(x):
    r, s, rho2, Dr, Dth, w1, w2 = forms(x); return [-Qm * r / rho2 * w for w in w1]
hh = mp.mpf(10) ** -12
def shift(x, k, sgn): y = list(x); y[k] += sgn * hh; return y
def gamma(x):
    gi = metric(x) ** -1; dg = [(metric(shift(x, k, 1)) - metric(shift(x, k, -1))) / (2 * hh) for k in range(4)]
    return [[[sum(gi[a, e] * (dg[c][e, b] + dg[b][e, c] - dg[e][b, c]) for e in range(4)) / 2 for c in range(4)] for b in range(4)] for a in range(4)]
x0 = [mp.mpf(0), mp.mpf("3.1"), mp.mpf("1.1"), mp.mpf(0)]
G0 = gamma(x0); dG = [[[[(p[a][b][c] - m[a][b][c]) / (2 * hh) for c in range(4)] for b in range(4)] for a in range(4)]
                      for p, m in ((gamma(shift(x0, k, 1)), gamma(shift(x0, k, -1))) for k in range(4))]      # dG[k][a][b][c]
ricci = mp.zeros(4, 4)
for b in range(4):
    for d in range(4):
        ricci[b, d] = sum(dG[a][a][b][d] - dG[d][a][b][a] + sum(G0[a][a][e] * G0[e][b][d] - G0[a][d][e] * G0[e][b][a] for e in range(4)) for a in range(4))
g0 = metric(x0); gi0 = g0 ** -1; rsc = sum(gi0[i, j] * ricci[i, j] for i in range(4) for j in range(4)); ein = ricci - g0 * rsc / 2
dA = [[(potential(shift(x0, k, 1))[n] - potential(shift(x0, k, -1))[n]) / (2 * hh) for n in range(4)] for k in range(4)]
Fm = mp.matrix(4, 4)
for i in range(4):
    for j in range(4): Fm[i, j] = dA[i][j] - dA[j][i]
Fup = Fm * gi0                                                   # F_a^c
F2 = sum((gi0 * Fm * gi0)[i, j] * Fm[i, j] for i in range(4) for j in range(4))
Tm = (Fup * Fm.T - g0 * F2 / 4) / (4 * mp.pi)                    # F_ac F_b^c - g F^2 / 4, over 4 pi
left = ein + Lam * g0; resid = left - 8 * mp.pi * Tm
size = max(abs(left[i, j]) for i in range(4) for j in range(4)); gap = max(abs(resid[i, j]) for i in range(4) for j in range(4))
show("TEST", "3.6 spinning charged mass in empty space, off the equator: largest gap in equation (5) / largest term",
     f"{float(gap / size):.1e}", gap / size < 1e-12)
noQ = max(abs(left[i, j]) for i in range(4) for j in range(4)) / max(abs(ein[i, j]) for i in range(4) for j in range(4))
show("TEST", "3.6 ...the same with the charge's field left out (must NOT vanish)", f"{float(noQ):.1e}", noQ > 1e-6)

# 3.4, 3.5 against measurement
c0 = 299792458.0; GMe = 3.986004e14; day = 86400
f_ground, f_sat, v2 = 2 * GMe / (6.371e6 * c0 ** 2), 2 * GMe / (2.6560e7 * c0 ** 2), GMe / 2.6560e7 / c0 ** 2
gain = (sqrt(1 - f_sat - v2) - sqrt(1 - f_ground)) * day * 1e6
show("MEAS", "3.5 satellite clock against a ground clock, microseconds a day (clocks are built offset by 38.6)", round(gain, 2), abs(gain - 38.6) < 0.3)
mu = 2 * 1476.625 / 6.957e8                                      # filling at the Sun's edge
bend = 2 * quad(lambda t: 1 / sqrt(1 - mu * (1 + sin(t) + sin(t) ** 2) / (1 + sin(t))), 0, pi / 2, epsabs=0, epsrel=1e-12)[0] - pi
show("MEAS", "3.4 light grazing the Sun, bend in arcseconds (measured 1.75)", round(bend * 206264.806, 4), abs(bend * 206264.806 - 1.75) < 0.01)
Ms = 1476.625; am_, ec = 5.7909e10, 0.2056; u1, u2 = 1 / (am_ * (1 + ec)), 1 / (am_ * (1 - ec))
turn_ = 2 * quad(lambda t: 1 / sqrt(1 - 2 * Ms * (u1 + u2 + (u1 + u2) / 2 + (u2 - u1) / 2 * sin(t))), -pi / 2, pi / 2, epsabs=0, epsrel=1e-12)[0] - 2 * pi
merc = turn_ * 206264.806 * 36525 / 87.969
show("MEAS", "3.4 Mercury's orbit turning, arcseconds a century (measured 42.98)", round(merc, 2), abs(merc - 42.98) < 0.05)

# ------------------------------------------------------------------ section 4: quantum field theory
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
p, m = np.array([.3, -.7, .5]), .9
sp = np.einsum('i,ijk', p, S)
E = np.linalg.eigvalsh(np.block([[sp, m * np.eye(2)], [m * np.eye(2), -sp]]))[-1]
show("TEST", "4 energy from two linked hands", round(float(E), 9), abs(E - sqrt(p @ p + m * m)) < 1e-12)
g = 1.25
vec = np.linalg.eigh(np.array([[g * .6, 1], [1, -g * .6]]))[1][:, 1]
show("TEST", "4 hand shares at 0.6c", fl(vec ** 2, 6), abs(vec[0] ** 2 - .8) < 1e-12)
# nothing acts outside the light cone: one space direction, mass 1
k = np.arange(-3000, 3000, 0.0005); Ek = np.sqrt(k * k + 1); damp = np.exp(-0.002 * Ek); trap = getattr(np, "trapezoid", None) or np.trapz
D = lambda t, x: trap(np.exp(-1j * Ek * t + 1j * k * x) * damp / (4 * pi * Ek), k)
out1, out2 = D(0.5, 2.0), D(-0.5, -2.0); in1, in2 = D(2.0, 0.5), D(-2.0, -0.5)
show("TEST", "4 outside the light cone: with the opposite's shells | without them (must NOT vanish) | wrong N (must NOT vanish)",
     fl((abs(out1 - out2), abs(out1), abs(out1 + out2)), 5), abs(out1 - out2) < 2e-4 and abs(out1) > 0.01 and abs(out1 + out2) > 0.01)
show("TEST", "4 inside the light cone the same combination does not vanish", round(float(abs(in1 - in2)), 4), abs(in1 - in2) > 0.05)
# the weights 1/3, 2/3, -11/3 from summing the sideways shells of a charged thing in a field
def shell_sum(x, sig, nmax=400000): n = np.arange(nmax); return np.exp(-x * (2 * n + 1 - 2 * sig)).sum()
def weight(states, h):
    xs = np.array([0.02, 0.03, 0.04, 0.06, 0.08]); y = np.mean([[2 * x * shell_sum(x, s) for x in xs] for s in states], axis=0)
    return -(-1) ** h * len(states) * np.linalg.lstsq(np.vstack([xs ** 2, xs ** 4, xs ** 6]).T, y - 1, rcond=None)[0][0]
wts = [weight([0, 0], 0), weight([.5, -.5], 1), weight([1, -1], 2)]
show("TEST", "4 and 5.5: weights of a slot, matter, a carrier from summing shells (1/3, 2/3, -11/3)", fl(wts),
     np.allclose(wts, [1 / 3, 2 / 3, -11 / 3], atol=1e-4))

# ------------------------------------------------------------------ section 5: matter and forces
allp = list(product((1, -1), repeat=6))
P = [s for s in allp if np.prod(s) == 1]
show("TEST", "5.1 patterns kept", len(P), len(P) == 32)
X = lambda s: F(-sum(s[:3]), 3)
Y = lambda s: F(-sum(s[:3]), 6) + F(s[3] + s[4], 4)
T = lambda s: F(s[3] - s[4], 4)
col = lambda s: len(set(s[:3])) > 1
wk = lambda s: s[3] != s[4]
L = [s for s in P if s[5] == -1]
particle = lambda s: X(s) == (F(1, 3) if col(s) else -1)
got = sorted({("left" if s[5] == -1 else "right", 3 if col(s) else 1, Y(s), abs(T(s)), X(s)): 0 for s in P if particle(s)})
table = sorted([("left", 3, F(1, 6), F(1, 2), F(1, 3)), ("left", 1, F(-1, 2), F(1, 2), F(-1)), ("right", 3, F(2, 3), F(0), F(1, 3)),
                ("right", 3, F(-1, 3), F(0), F(1, 3)), ("right", 1, F(-1), F(0), F(-1)), ("right", 1, F(0), F(0), F(-1))])
show("TEST", "5.1 the table: rows from the patterns against the rows as printed; particle states", (got == table, sum(map(particle, P))),
     got == table and sum(map(particle, P)) == 16)
show("TEST", "5.1 electric charges that occur", sorted({str(Y(s) + T(s)) for s in P}), {Y(s) + T(s) for s in P} == {F(0), F(1), F(-1), F(1, 3), F(-1, 3), F(2, 3), F(-2, 3)})
show("TEST", "5.1 right-handed particles the weak force acts on", sum(wk(s) for s in P if particle(s) and s[5] == 1), not any(wk(s) for s in P if particle(s) and s[5] == 1))

# 5.2 turns among the ten sign directions: which leave the used count of colour and of weak unchanged
blk = lambda i: 0 if i < 3 else 1; kept, removed = 5, []
for i, j in combinations(range(5), 2):
    for si, sj in ((1, -1), (-1, 1), (1, 1), (-1, -1)):
        if blk(i) == blk(j) and si != sj: kept += 1
        else: removed.append((i, j, si, sj))
show("TEST", "5.2 turns kept, of 45", (kept, len(removed)), kept == 13 and len(removed) == 32)
Bq = lambda s: 0 if not col(s) else (1 if X(s) > 0 else -1)      # quark number, in thirds
def acts(turn):                                                  # changes of quark number a removed turn can make
    i, j, si, sj = turn; out = set()
    for s in P:
        if s[i] == -si and s[j] == -sj:
            t = list(s); t[i], t[j] = si, sj; out.add(Bq(tuple(t)) - Bq(s))
    return out
ql = [t for t in removed if any(abs(d) == 1 for d in acts(t))]; pd = [t for t in removed if len(acts(t)) > 1]
rw = [t for t in removed if t[0] >= 3 and t[1] >= 3]
show("TEST", "5.2 removed turns: quark to lepton | of those, also quark to antiquark (proton decay) | right-handed weak", (len(ql), len(pd), len(rw)),
     (len(ql), len(pd), len(rw)) == (30, 24, 2))

fns = (Y, X, lambda s: Y(s) ** 3, lambda s: X(s) ** 3, lambda s: X(s) * Y(s) ** 2, lambda s: X(s) ** 2 * Y(s),
       lambda s: Y(s) * wk(s), lambda s: X(s) * wk(s), lambda s: Y(s) * col(s), lambda s: X(s) * col(s))
sums = [sum(h(s) for s in L) for h in fns]
show("TEST", "5.2 ten sums over charges, all zero", [str(x) for x in sums], not any(sums))
noP = [s for s in L if col(s) or wk(s) or Y(s) != 0]
show("TEST", "5.2 without the partner, sums of X and X^3", (str(sum(map(X, noP))), str(sum(X(s) ** 3 for s in noP))), sum(map(X, noP)) != 0)
pairs = sum(map(wk, L)) // 2; tri = sum(1 for s in L if col(s) and X(s) > 0) // 3; anti = sum(1 for s in L if col(s) and X(s) < 0) // 3
show("TEST", "5.2 the two remaining conditions: weak pairs per family (must be even) | colour triples minus opposite triples (must be 0)",
     (pairs, tri - anti), pairs % 2 == 0 and tri == anti)

# 5.3 the Higgs slot from the patterns, and what it does to the carriers
same = [(s, s[:4] + (-s[4], -s[5])) for s in L if s[:4] + (-s[4], -s[5]) in P]         # one weak sign and the hand
ch = {(abs(Y(t) - Y(s)), abs(T(t) - T(s)), X(t) - X(s), tuple(t[i] - s[i] for i in range(3))) for s, t in same}
show("TEST", "5.3 left to right of one particle: change of (Y, T, X, colour), the same for all 16",
     [tuple(str(x) for x in c[:3]) for c in ch], ch == {(F(1, 2), F(1, 2), F(0), (0, 0, 0))})
gw_, gy_, vv = 0.65 + 0.3 * rng.random(), 0.3 + 0.2 * rng.random(), 1.0
def carrier_masses(gens, H):
    m2 = np.array([[2 * (np.conj(a @ H) @ (b @ H)).real for b in gens] for a in gens]); w, vec = np.linalg.eigh(m2); return w, vec
pauli = [S[0] / 2, S[1] / 2, S[2] / 2]; Hp = np.array([0, vv / sqrt(2)])
gens = [gw_ * t for t in pauli] + [gy_ * 0.5 * np.eye(2)]; w, vec = carrier_masses(gens, Hp)
cosm = gw_ / sqrt(gw_ ** 2 + gy_ ** 2); light = sum(vec[i, 0] * gens[i] for i in range(4))
show("TEST", "5.3 weak pair, random strengths: masses^2 over (g v / 2)^2 | Z / W x cos(mix)", (fl(w / (gw_ * vv / 2) ** 2, 6), round(float(sqrt(w[3] / w[1]) * cosm), 9)),
     abs(w[0]) < 1e-12 and abs(w[1] / (gw_ * vv / 2) ** 2 - 1) < 1e-9 and abs(w[2] - w[1]) < 1e-9 and abs(sqrt(w[3] / w[1]) * cosm - 1) < 1e-9)
qmat = light / light[0, 0]
show("TEST", "5.3 the carrier left without mass acts as Q = Y + T (1 on the upper part, 0 on the full part)", fl(np.diag(qmat).real, 9),
     np.allclose(qmat, np.diag([1, 0]), atol=1e-9))
J = [np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / sqrt(2), np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]]) / sqrt(2), np.diag([1., 0, -1])]
w3, _ = carrier_masses([gw_ * t for t in J] + [gy_ * np.eye(3)], np.array([0, 0, vv / sqrt(2)]))
show("TEST", "5.3 a weak triple in its place gives Z / W x cos(mix) (must NOT be 1)", round(float(sqrt(w3[3] / w3[1]) * cosm), 6), abs(sqrt(w3[3] / w3[1]) * cosm - sqrt(2)) < 1e-9)
mW, mZ, sin2 = 80.37, 91.19, 0.2312                              # from memory of the published values
show("MEAS", "5.3 measured W / Z against cos(measured mix angle); they differ by known corrections of about half a percent",
     (round(mW / mZ, 4), round(sqrt(1 - sin2), 4)), abs(mW / mZ / sqrt(1 - sin2) - 1) < 0.01)

links = {}
for s in P:
    for t in P:
        if s[5] != t[5]:
            links.setdefault(tuple((y - x) // 2 for x, y in zip(s, t))[:5], set()).add(Bq(t) - Bq(s))
bad = [d for d, c in links.items() if len(c) > 1]
show("TEST", "5.3 slots that could decay the proton: number, and how many carry colour",
     (len(bad), sum(len(set(d[:3])) > 1 for d in bad)), len(bad) == 30 and all(len(set(d[:3])) > 1 for d in bad))

# 5.5 running totals, with nothing typed in: the carriers' own part from the turns themselves
def turns(n):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex); a[i, j] = a[j, i] = .5; out.append(a)
            a = np.zeros((n, n), complex); a[i, j], a[j, i] = -.5j, .5j; out.append(a)
    for d in range(1, n):
        a = np.zeros((n, n), complex); a[:d, :d] = np.eye(d); a[d, d] = -d; out.append(a / sqrt(2 * d * (d + 1)))
    return out
def self_charge(n):
    t = turns(n); f = np.array([[[(-2j * np.trace((a @ b - b @ a) @ c)).real for c in t] for b in t] for a in t]); return round(float(np.einsum('acd,acd', f, f) / len(t)), 9)
c_weak, c_col = self_charge(2), self_charge(3); fam = 3
b = (F(2, 3) * fam * sum(Y(s) ** 2 for s in L) + F(1, 3) * 2 * F(1, 2) ** 2,
     -F(11, 3) * F(c_weak).limit_denominator(1000) + F(2, 3) * fam * F(pairs, 2) + F(1, 3) * F(1, 2),
     -F(11, 3) * F(c_col).limit_denominator(1000) + F(2, 3) * fam * F(tri + anti, 2))
show("TEST", "5.5 running totals from the weights, the patterns and the turns (carriers' own charge: %g weak, %g colour)" % (c_weak, c_col),
     [str(x) for x in b], b == (F(41, 6), -F(19, 6), -7))

# ------------------------------------------------------------------ section 8
Xn = Xp = 1; Xe = -1                                             # three quarks at 1/3; an electron
change = (2 * Xp + 2 * Xe) - 2 * Xn
show("ARITH", "8.2 double beta decay without neutrinos changes X by", change, change != 0)
partner = [s for s in P if particle(s) and not col(s) and not wk(s) and Y(s) == 0][0]; opp = tuple(-x for x in partner)
show("TEST", "8.2 a link from the partner to its own opposite would change X by (the Higgs has X = 0, so nothing here supplies it)", str(X(opp) - X(partner)),
     X(opp) - X(partner) == 2)
show("ARITH", "8.1 pair rates, charged lepton : light quark", str(F(1) / (3 * F(1, 9))), F(1) / (3 * F(1, 9)) == 3)

print("\n%d checks: %s.  %d failed" % (sum(tally.values()), ", ".join(f"{v} {k}" for k, v in tally.items()), fails))
print("Not run here (long, or a scan of many readings): sm_replicate.py, the Standard Model term by term (about 6 minutes);")
print("gravity_waves.py, two polarizations from an orbiting pair; two_body_orbit.py; kerr_offequator.py.")
