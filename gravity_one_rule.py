"""Are the model's five gravity rules ONE rule, and is that rule general relativity? (2026-12-23)
Stated before computing.
The five rules that matched every test (energy fills; momentum links; speed fills; pressure and tension
fill; a source inside a filling fills less) were each found in a special case. Candidate single statement:

   G*  For EVERY observer, however placed and however moving, a small sphere around them has filling
           f = 2 G x (energy inside, as that observer measures it) / (r c^2),
       where the filling is read from the sphere itself, as in 4A (time and the outward direction):
           1 - f = (rate at which its radius-by-area grows outward)^2 - (rate it grows in time)^2 / c^2,
       averaged over the sphere.

4A is G* for one observer at rest at the centre of a mass. What is added: "every observer, every point".
Two things to check, both with known answers [the sphere quantity is the Hawking mass; that its small-sphere
limit is the energy density is a 1982 result of Horowitz and Schmidt; that the energy equation holding
for all observers gives all ten of Einstein's equations is textbook]:
 A. For ANY curvature at a point (random, obeying only the symmetries every curvature has), is the filling
    of a small sphere, computed directly from its geometry, equal to (r^2 / 3) x [Einstein's tensor along
    the observer's time]? If yes, G* says: Einstein's tensor along u = 8 pi G x energy density seen by u.
 B. Does that one equation, required for every observer, fix all ten components (so momentum, speed,
    pressure, tension and the slowing of sources are not separate rules but what moving observers see)?
Sign checks built in: a closed space of curvature K must give f = K r^2; a flat expanding one f = (H r)^2.
Units G = c = 1. Run: python3 gravity_one_rule.py"""
import numpy as np
from math import pi, sqrt

ETA = np.diag([-1.0, 1, 1, 1])
def random_riemann(rng):
    T = rng.normal(size=(4, 4, 4, 4)); A = T - T.transpose(1, 0, 2, 3) - T.transpose(0, 1, 3, 2) + T.transpose(1, 0, 3, 2)
    S = A + A.transpose(2, 3, 0, 1); return S - (S + S.transpose(0, 2, 3, 1) + S.transpose(0, 3, 1, 2)) / 3
def einstein_tt(R):
    ric = np.einsum("ab,ambn->mn", ETA, R); return ric[0, 0] + 0.5 * np.einsum("mn,mn", ETA, ric)      # G_00 = R_00 - g_00 R / 2
def metric(R, x): return ETA - np.einsum("manb,a,b->mn", R, x, x) / 3
def dmetric(R, x): return -(np.einsum("msnb,b->smn", R, x) + np.einsum("mbns,b->smn", R, x)) / 3     # d_s g_mn
def filling(R, s, nth=16, nph=32):
    """Filling of the sphere of radius s around the origin, in the rest space of the observer at rest there."""
    xs, ws = np.polynomial.legendre.leggauss(nth); tot = 0.0; area = 0.0
    def F(x3):                                           # sqrt(gamma) x unit outward normal (upper index), and pieces
        x = np.array([0.0, *x3]); g = metric(R, x); gam = g[1:, 1:]; gi = np.linalg.inv(gam); w = x3 / np.linalg.norm(x3)
        nrm = sqrt(w @ gi @ w); return sqrt(np.linalg.det(gam)) * (gi @ w) / nrm, gam, gi, w, nrm, g
    for ct, wt in zip(xs, ws):
        for ph in (np.arange(nph) + 0.5) * 2 * pi / nph:
            st = sqrt(1 - ct * ct); x3 = s * np.array([st * np.cos(ph), st * np.sin(ph), ct]); h = 1e-6 * s
            f0, gam, gi, w, nrm, g = F(x3); sg = sqrt(np.linalg.det(gam))
            k = sum((F(x3 + h * e)[0][i] - F(x3 - h * e)[0][i]) / (2 * h) for i, e in enumerate(np.eye(3))) / sg      # outward growth rate of area
            x = np.array([0.0, *x3]); dg = dmetric(R, x); N = 1 / sqrt(-np.linalg.inv(g)[0, 0])
            dbeta = np.array([[dg[i + 1, 0, j + 1] for j in range(3)] for i in range(3)])                             # d_i beta_j
            K = (-dg[0][1:, 1:] + dbeta + dbeta.T) / (2 * N); r_up = gi @ w / nrm
            p = np.einsum("ij,ij", gi, K) - r_up @ K @ r_up                                                           # growth rate of area in time
            dA = sg * nrm * s * s * wt * 2 * pi / nph; tot += (k * k - p * p) * dA; area += dA
    return 1 - tot / (16 * pi), area
if __name__ == "__main__":
    print("sign checks")
    K = 0.7; Rc = np.zeros((4, 4, 4, 4))
    for i in range(1, 4):
        for j in range(1, 4):
            if i != j: Rc[i, j, i, j] = K; Rc[i, j, j, i] = -K
    s = 0.01; print(f"   closed space, curvature {K}: filling / r^2 = {filling(Rc, s)[0] / s ** 2:.4f}  (want {K}; Einstein's tensor / 3 = {einstein_tt(Rc) / 3:.4f})")
    H = 0.6; Rf = np.zeros((4, 4, 4, 4))
    for i in range(1, 4):
        Rf[0, i, 0, i] = Rf[i, 0, i, 0] = -H * H; Rf[0, i, i, 0] = Rf[i, 0, 0, i] = H * H
        for j in range(1, 4):
            if i != j: Rf[i, j, i, j] = H * H; Rf[i, j, j, i] = -H * H
    print(f"   expanding, rate {H}, steady (empty space with an edge): filling / r^2 = {filling(Rf, s)[0] / s ** 2:.4f}  (want {H * H:.4f}; Einstein's tensor / 3 = {einstein_tt(Rf) / 3:.4f})")
    print("\nA. random curvature at a point: filling of a small sphere / r^2, against Einstein's tensor along the observer's time / 3")
    rng = np.random.default_rng(5); worst = 0
    for n in range(6):
        R = random_riemann(rng); want = einstein_tt(R) / 3; got = [filling(R, s)[0] / s ** 2 for s in (0.02, 0.01, 0.005)]
        worst = max(worst, abs(got[2] - want)); print(f"   case {n + 1}: r = 0.02, 0.01, 0.005 -> {got[0]:+.5f} {got[1]:+.5f} {got[2]:+.5f}   Einstein / 3 = {want:+.5f}")
    print(f"   largest difference at r = 0.005: {worst:.1e}")
    print("\nB. one equation per observer: how many of the ten components do N observers fix?")
    rng = np.random.default_rng(1); idx = [(a, b) for a in range(4) for b in range(a, 4)]
    for N in (4, 9, 10, 20):
        rows = []
        for _ in range(N):
            v = rng.uniform(-0.5, 0.5, 3); u = np.array([1.0, *v]) / sqrt(1 - v @ v); rows.append([u[a] * u[b] * (1 if a == b else 2) for a, b in idx])
        print(f"   {N:2d} observers moving differently: {np.linalg.matrix_rank(np.array(rows))} of 10 fixed")
