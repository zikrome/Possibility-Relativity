"""Target T5, last piece: the filling f away from the equator of a spinning hole (G = c = M = 1).
From kerr_scan.py: f sits on the summed direction, sideways length^2 = (r^2 + a^2) sin^2, and on the
equator f = 2/r. Here r labels the flattened shells:  x^2 + y^2 = (r^2 + a^2) sin^2,  z = r cos.
Options for how f depends on angle (all listed, none tuned):
   same      f = 2/r                              no angle dependence
   centre    f = 2 / (straight distance to the centre)
   ring      f = 2 x average of 1/distance to a ring of radius a   (mass spread on the ring; "average")
   size      f = 2 / |r + i a cos|                the SIZE of a distance that carries a phase
   real      f = real part of 2 / (r + i a cos)   the REAL PART of the same  (= 2r / (r^2 + a^2 cos^2))
Tests (known answers):
   equator   gives 2/r on the equator
   empty     nothing outside the hole acts as a source: the flat-space spread of f sums to zero
   one r     the surface where outward speed is zero sits at one r for every latitude
   rigid     that surface turns at one rate at every latitude
   size      it sits at the known radius 1 + sqrt(1 - a^2), turning rate a / (2 r)
Run: python3 kerr_offequator.py"""
import numpy as np
from math import sqrt, pi, cos, sin
from scipy.integrate import quad
from scipy.optimize import brentq

def ring_avg(r, th, a):
    rho, z = sqrt(r * r + a * a) * sin(th), r * cos(th)
    return quad(lambda p: 1 / sqrt(rho * rho + a * a - 2 * rho * a * cos(p) + z * z), 0, pi)[0] / pi

options = {"same":   lambda r, th, a: 2 / r,
           "centre": lambda r, th, a: 2 / sqrt(r * r + a * a * sin(th) ** 2),
           "ring":   lambda r, th, a: 2 * ring_avg(r, th, a),
           "size":   lambda r, th, a: 2 / sqrt(r * r + a * a * cos(th) ** 2),
           "real":   lambda r, th, a: 2 * r / (r * r + a * a * cos(th) ** 2)}

def to_shell(x, y, z, a):
    R2 = x * x + y * y + z * z
    r = sqrt(((R2 - a * a) + sqrt((R2 - a * a) ** 2 + 4 * a * a * z * z)) / 2)
    return r, np.arccos(np.clip(z / r, -1, 1))

def spread(fn, a, r0=3.0, th0=0.7, h=2e-3):
    """flat-space Laplacian of f at a point outside, relative to f / r^2."""
    x0, y0, z0 = sqrt(r0 * r0 + a * a) * sin(th0), 0.0, r0 * cos(th0)
    F = lambda x, y, z: fn(*to_shell(x, y, z, a), a)
    lap = (F(x0 + h, y0, z0) + F(x0 - h, y0, z0) + F(x0, y0 + h, z0) + F(x0, y0 - h, z0)
           + F(x0, y0, z0 + h) + F(x0, y0, z0 - h) - 6 * F(x0, y0, z0)) / (h * h)
    return abs(lap) / (F(x0, y0, z0) / r0 ** 2)

def surface(fn, a, th):
    g = lambda r: r * r + a * a - fn(r, th, a) * (r * r + a * a * cos(th) ** 2)   # outward speed^2 x Sigma
    rs = np.linspace(3.0, 0.3, 600); v = [g(r) for r in rs]
    for r1, r2, v1, v2 in zip(rs, rs[1:], v, v[1:]):
        if v1 > 0 >= v2:
            return brentq(g, r2, r1)
    return float("nan")

def turning(fn, a, r, th):
    f = fn(r, th, a)
    return f * a / ((r * r + a * a) + f * a * a * sin(th) ** 2)

if __name__ == "__main__":
    lats = np.linspace(0.05, pi / 2, 12)
    print(f"{'option':8}{'spin':>5}  {'equator':8}{'empty':8}{'one r':8}{'rigid':8}{'size':8}   surface r (pole .. equator), turning rate range")
    tally = {}
    for name, fn in options.items():
        allok = True
        for a in (0.6, 0.9):
            eq = abs(fn(3.0, pi / 2, a) - 2 / 3.0) < 1e-6
            empty = spread(fn, a) < 1e-3
            rs = np.array([surface(fn, a, t) for t in lats])
            oms = np.array([turning(fn, a, r, t) for r, t in zip(rs, lats)])
            one_r = bool(np.all(np.isfinite(rs)) and np.ptp(rs) < 1e-6)
            rigid = bool(np.all(np.isfinite(oms)) and np.ptp(oms) < 1e-6)
            rp = 1 + sqrt(1 - a * a)
            size = bool(one_r and abs(rs[0] - rp) < 1e-6 and abs(oms[0] - a / (2 * rp)) < 1e-6)
            ok = eq and empty and one_r and rigid and size; allok &= ok
            y = lambda b: "yes" if b else "-"
            print(f"{name:8}{a:5.1f}  {y(eq):8}{y(empty):8}{y(one_r):8}{y(rigid):8}{y(size):8}   "
                  f"{rs[0]:.4f} .. {rs[-1]:.4f},  {np.nanmin(oms):.4f} .. {np.nanmax(oms):.4f}")
        tally[name] = allok
    print(f"\noptions tried: {len(options)}; pass every test at both spins: {[k for k, v in tally.items() if v]}")
