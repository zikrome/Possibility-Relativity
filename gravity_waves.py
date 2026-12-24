"""Does the model's filling rule give gravitational waves: speed, polarizations, and the rate at which two
orbiting bodies lose energy? (2026-12-23). Stated before computing.
The model's STEADY rules, each already selected against a known answer:
   energy    fills time and the outward direction equally (4A)                      [f = 2 x energy inside / r]
   momentum  makes a link between time and the direction of motion (4K, the spinning hole)
   speed     fills the direction of motion by (v/c)^2 x the energy (4E)
   pressure  fills the direction it pushes along; tension (what HOLDS something) is negative pressure (4I)
WAVE RULE, the one thing added here: every entry of the table at a point is the SUM over all sources of
its steady entry, taken at the time a change could have reached that point at c ("c is the edge of what can
be matched"; "fillings add"). PUT IN BY HAND: (1) the delay at c, so the wave SPEED is not a test;
(2) the pressure rule, found for outward pressure in a star, is used for any direction, including the
tension along the line joining two orbiting bodies.
I know the general-relativity answer, so this is not blind. The question that CAN fail: do the model's own
steady rules, added up, give exactly two sideways polarizations and the measured rate, or do they leave
extra kinds of wave (a 'breathing' or a lengthwise one, both excluded by observation) or the wrong rate?
Versions, to see which rules are needed:
   V1a energy only, steady rule in the equal-in-all-directions form     V1b energy only, outward-only form
   V2  + momentum links        V3a + speed filling        V3b + the tension that holds the orbit (ALL rules)
What a detector feels = the tidal stretch E_ij far away. For a wave moving along n it splits into:
   2 sideways shear modes (plus, cross)  |  breathing (sideways, both directions together)
   lengthwise (along n)                  |  2 mixed (along n and sideways)
Known: only plus and cross exist; amplitude plus = 4 G mu a^2 w^2 (1 + cos^2)/2 / (r c^4), cross = ... cos.
Measured energy loss of the Hulse-Taylor pair / general relativity: 0.9983 +- 0.0016 (from memory).
Units G = c = 1. Run: python3 gravity_waves.py"""
import numpy as np
from math import sqrt, pi, cos, sin

m1, m2, a = 1.4e-4, 1.0e-4, 1.0; M = m1 + m2; mu = m1 * m2 / M; w = sqrt(M / a ** 3); r = 1e9
def pos(t):
    c, s = cos(w * t), sin(w * t); sh = np.array([c, s, 0.0]); ph = np.array([-s, c, 0.0])
    return [(m1, a * m2 / M * sh, a * m2 / M * w * ph), (m2, -a * m1 / M * sh, -a * m1 / M * w * ph)], sh
def hbar(t, n, version):
    """r x (trace-reversed table entries) at distance r in direction n, at time t (retarded sums)."""
    h00, h0, hij = 0.0, np.zeros(3), np.zeros((3, 3)); X = r * n
    for k in range(2):
        tr = t - r
        for _ in range(60):
            (bodies, sh) = pos(tr); m, x, v = bodies[k]; tr = t - np.linalg.norm(X - x)
        (bodies, sh) = pos(tr); m, x, v = bodies[k]; d = np.linalg.norm(X - x); nh = (X - x) / d; k_ = 1 / (d * (1 - nh @ v))
        h00 += 4 * m * k_
        if version in ("V2", "V3a", "V3b"): h0 += -4 * m * v * k_
        if version in ("V3a", "V3b"): hij += 4 * m * np.outer(v, v) * k_
    if version == "V3b":
        _, sh = pos(t - r + 0.0); hij += -4 * (m1 * m2 / a) * np.outer(sh, sh) / r           # tension along the line joining them
    return r * h00, r * h0, r * hij
def table(t, n, version):
    b00, b0, bij = hbar(t, n, "V1a" if version == "V1b" else version)
    if version == "V1b": return b00 / 2, np.zeros(3), np.outer(n, n) * b00 / 2
    tr = np.trace(bij); return (b00 + tr) / 2, b0, bij + np.eye(3) * (b00 - tr) / 2
def tidal(t, n, version, dt):
    def S(tt):
        h00, h0, hij = table(tt, n, version); return hij + np.outer(n, n) * h00 + np.outer(n, h0) + np.outer(h0, n)
    return -0.5 * (S(t + dt) - 2 * S(t) + S(t - dt)) / dt ** 2
def modes(version, th, ntimes=16):
    """(plus, cross, largest other mode) in units of the known face-on plus amplitude."""
    T = 2 * pi / w; dt = T / 400; times = np.linspace(0, T, ntimes, endpoint=False); unit = 0.5 * (2 * w) ** 2 * 4 * mu * a ** 2 * w ** 2
    n = np.array([sin(th), 0, cos(th)]); e1 = np.array([cos(th), 0, -sin(th)]); e2 = np.array([0, 1.0, 0])
    E = np.array([tidal(t, n, version, dt) for t in times]); E = E - E.mean(axis=0); rms = lambda q: sqrt(2 * np.mean(q ** 2)) / unit
    c = lambda u, v: np.einsum("i,tij,j", u, E, v)
    return rms((c(e1, e1) - c(e2, e2)) / 2), rms(c(e1, e2)), max(rms((c(e1, e1) + c(e2, e2)) / 2), rms(c(n, n)), rms(c(n, e1)), rms(c(n, e2)))
if __name__ == "__main__":
    T = 2 * pi / w; dt = T / 400; times = np.linspace(0, T, 48, endpoint=False)
    print(f"orbit speed {a * w:.4f} c; all amplitudes in units of the known plus-mode amplitude seen from above the orbit\n")
    unit = 0.5 * (2 * w) ** 2 * 4 * mu * a ** 2 * w ** 2
    print(f"{'version':5} {'view angle':>10} | {'plus':>7} {'cross':>7} | {'breathing':>9} {'lengthwise':>10} {'mixed':>7} | known plus, cross")
    power = {}
    for version in ("V1a", "V1b", "V2", "V3a", "V3b"):
        tot = 0; extra = 0
        for th in (0.0, pi / 4, pi / 2):
            n = np.array([sin(th), 0, cos(th)]); e1 = np.array([cos(th), 0, -sin(th)]); e2 = np.array([0, 1.0, 0])
            E = np.array([tidal(t, n, version, dt) for t in times]); E = E - E.mean(axis=0)
            rms = lambda q: sqrt(2 * np.mean(q ** 2)) / unit
            pl, cr = rms((np.einsum("i,tij,j", e1, E, e1) - np.einsum("i,tij,j", e2, E, e2)) / 2), rms(np.einsum("i,tij,j", e1, E, e2))
            br, ln = rms((np.einsum("i,tij,j", e1, E, e1) + np.einsum("i,tij,j", e2, E, e2)) / 2), rms(np.einsum("i,tij,j", n, E, n))
            mx = sqrt(rms(np.einsum("i,tij,j", n, E, e1)) ** 2 + rms(np.einsum("i,tij,j", n, E, e2)) ** 2)
            print(f"{version:5} {np.degrees(th):10.0f} | {pl:7.3f} {cr:7.3f} | {br:9.3f} {ln:10.3f} {mx:7.3f} | {(1 + cos(th) ** 2) / 2:.3f}, {cos(th):.3f}")
            tot += (pl ** 2 + cr ** 2); extra = max(extra, br, ln, mx)
        power[version] = (tot, extra)
    ref = sum(((1 + cos(th) ** 2) / 2) ** 2 + cos(th) ** 2 for th in (0.0, pi / 4, pi / 2))
    print("\nsummary: energy carried by the two sideways modes / known (three view angles), and the largest other mode")
    for v, (tot, extra) in power.items(): print(f"   {v:4}  {tot / ref:6.3f}   other modes up to {extra:.3f}   {'PASSES' if abs(tot / ref - 1) < 0.01 and extra < 0.02 else 'fails'}")
