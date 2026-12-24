"""Replicate sml.tex (the Standard Model written out in full; T. D. Gutierrez from Veltman) FROM THE MODEL.
Method. The model's SHORT form is built from its own ingredients only:
   turns among the 2 weak slots and the charge (L)      -> W, Z, A and their self-links
   turns among the 3 colour slots (L)                   -> gluons and their self-links
   the 4 Higgs slots, a weak pair                       -> H, phi+, phi-, phi0
   the pattern list (E): weak sign, hypercharge, colour -> matter and what acts on it
   mass links through the Higgs slots; the family chain's mixing table C
   bookkeeping for the label choice (one per carrier)   -> G, X+, X-, X0, Y
It is then EXPANDED by the computer, on random fields, and compared piece by piece with every term of
sml.tex typed in by hand as it stands. Two expressions are the same when they give the same total over
space-time for any fields (so moving a derivative from one factor to another does not count as a
difference). The comparison is a fit: model = sum of (number) x (piece of the file). Every number should
be 1. Conventions (which sign is called phi0, the phase of phi+ and of the bookkeeping fields) carry no
physics and are chosen to agree with the file; that is the only thing scanned.
Run: python3 sm_replicate.py          (writes sml_from_model.tex)"""
import itertools, sys
import numpy as np
import sm_match as m

N = 5; KS = np.array(list(itertools.product((-1, 0, 1), repeat=4))); XS = 2 * np.pi * np.array(list(itertools.product(range(N), repeat=4))) / N
EXP = np.exp(1j * KS @ XS.T); ES = np.einsum
class Fld:
    def __init__(s, rng=None, shape=(), real=False):
        if rng is None: return
        c = rng.normal(size=shape + (81,)) + 1j * rng.normal(size=shape + (81,))
        s.v = c @ EXP; s.d = np.stack([(c * 1j * KS[:, mu]) @ EXP for mu in range(4)])
        if real: s.v = s.v.real + 0j; s.d = s.d.real + 0j
    def conj(s): o = Fld(); o.v, o.d = s.v.conj(), s.d.conj(); return o
    def times(s, z): o = Fld(); o.v, o.d = s.v * z, s.d * z; return o
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); Z2 = np.zeros((2, 2)); I2 = np.eye(2)
GAM = np.array([np.block([[Z2, -1j * s], [1j * s, Z2]]) for s in sig] + [np.block([[Z2, I2], [I2, Z2]])]); G5 = GAM[0] @ GAM[1] @ GAM[2] @ GAM[3]; I4 = np.eye(4)
def turns(n):                                                    # all turns among n slots, less the overall one (statement L)
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex); a[i, j] = a[j, i] = 1; b = np.zeros((n, n), complex); b[i, j] = -1j; b[j, i] = 1j; out += [a, b]
    for k in range(1, n):
        d = np.zeros((n, n), complex); d[range(k), range(k)] = 1; d[k, k] = -k; out.append(d * np.sqrt(2 / (k * (k + 1))))
    return np.array(out) / 2
TW, TC = turns(2), turns(3); FC = np.real(-2j * ES('abij,cji->abc', ES('aij,bjk->abik', TC, TC) - ES('bij,ajk->abik', TC, TC), TC))
LEFT = m.left; col = lambda s: len(set(s[:3])) > 1
YQ = float({m.Y(s) for s in LEFT if m.T3(s) != 0 and col(s)}.pop()); YL = float({m.Y(s) for s in LEFT if m.T3(s) != 0 and not col(s)}.pop())
YU, YD = sorted(-float(y) for y in {m.Y(s) for s in LEFT if m.T3(s) == 0 and col(s)})[::-1]; YE = min(-float(y) for y in {m.Y(s) for s in LEFT if m.T3(s) == 0 and not col(s)})
YH = 0.5                                                         # the Higgs's slots: a weak pair with hypercharge 1/2

def setup(seed):
    r = np.random.default_rng(seed); E = {}
    for k in ("Wp", "Z", "A"): E[k] = Fld(r, (4,), real=(k != "Wp"))
    E["Wm"] = E["Wp"].conj(); E["gl"] = Fld(r, (8, 4), real=True)
    for k in ("H", "p0"): E[k] = Fld(r, (), real=True)
    E["pp"] = Fld(r); E["pm"] = E["pp"].conj()
    for k, nc in (("u", 3), ("d", 3), ("e", 1), ("n", 1)): E[k] = Fld(r, (3, nc, 4)); E[k + "b"] = Fld(r, (3, nc, 4))
    for k in ("Xp", "Xm", "X0", "Y", "Xpb", "Xmb", "X0b", "Yb"): E[k] = Fld(r)
    E["G"] = Fld(r, (8,)); E["Gb"] = Fld(r, (8,))
    E.update(g=r.uniform(.5, 1.5), s=r.uniform(.3, .7), M=r.uniform(.5, 1.5), mh=r.uniform(.5, 1.5), gs=r.uniform(.5, 1.5), beta=r.uniform(.5, 1.5),
             me=r.uniform(.5, 1.5, 3), mu=r.uniform(.5, 1.5, 3), md=r.uniform(.5, 1.5, 3), C=np.linalg.qr(r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)))[0])
    E["c"] = np.sqrt(1 - E["s"] ** 2); E["al"] = E["mh"] ** 2 / (4 * E["M"] ** 2); return E
mean = lambda x: np.mean(x) if np.ndim(x) else x
bl = lambda ab, Gm, b: ES('fcsG,st,fctG->G', ab.v, Gm, b.v)
blv = lambda V, ab, Gm, b: ES('mG,fcsG,mst,fctG->G', V, ab.v, GAM @ Gm, b.v)
blC = lambda ab, Cm, Gm, b: ES('fcsG,fk,st,kctG->G', ab.v, Cm, Gm, b.v)
blCv = lambda V, ab, Cm, Gm, b: ES('mG,fcsG,fk,mst,kctG->G', V, ab.v, Cm, GAM @ Gm, b.v)
kin = lambda ab, b, Gm=I4: -ES('fcsG,mst,mfctG->G', ab.v, GAM @ Gm, b.d)
def ymills(V, dV, g):                                            # -1/2 trace of (field strength)^2, from the slot matrices
    cm = ES('nijG,mjkG->nmikG', V, V); F = dV - dV.transpose(1, 0, 2, 3, 4) - 1j * g * (cm - cm.transpose(1, 0, 2, 3, 4))
    return -0.5 * ES('nmijG,nmjiG->G', F, F)

def model(E, conv):
    """The model's short form. conv = (phase of phi+, sign of phi0, phases of X+, X-, signs of X0, Y)."""
    p, q, xp, xm, x0, y0 = conv; g, s, c, M, gs, al = (E[k] for k in "g s c M gs al".split()); gp = g * s / c; v = 2 * M / g; out = {}
    Wp, Wm, Z, A, H, p0, pp, pm = (E[k] for k in "Wp Wm Z A H p0 pp pm".split()); W3v, W3d, Bv, Bd = c * Z.v + s * A.v, c * Z.d + s * A.d, -s * Z.v + c * A.v, -s * Z.d + c * A.d
    def wmat(a, b, cc): return np.array([[cc / 2, a / np.sqrt(2)], [b / np.sqrt(2), -cc / 2]])
    W = ES('ijmG->mijG', wmat(Wp.v, Wm.v, W3v)); dW = ES('ijnmG->nmijG', wmat(Wp.d, Wm.d, W3d))
    out["weak carriers"] = ymills(W, dW, g) - 0.25 * ES('nmG,nmG->G', Bd - Bd.transpose(1, 0, 2), Bd - Bd.transpose(1, 0, 2))
    Gm = ES('amG,aij->mijG', E["gl"].v, TC); dG = ES('namG,aij->nmijG', E["gl"].d, TC); out["colour carriers"] = ymills(Gm, dG, gs)
    K = np.array([p * pp.v, (v + H.v + 1j * q * p0.v) / np.sqrt(2)]); dK = np.array([p * pp.d, (H.d + 1j * q * p0.d) / np.sqrt(2)]).transpose(1, 0, 2)
    DK = dK - 1j * g * ES('mijG,jG->miG', W, K) - 1j * gp * YH * Bv[:, None] * K[None]; KK = (K.conj() * K).sum(0)
    out["Higgs"] = -(DK.conj() * DK).sum((0, 1)) - 0.5 * g * g * al * KK ** 2 + 2 * al * M * M * KK - E["beta"] * KK
    r2, r1 = -1j * p, -q                                          # fixes the bookkeeping fields' masses to the carriers'
    Cp = -ES('mmG->G', Wp.d) + r2 * M * pp.v; Cz = -ES('mmG->G', Z.d) + r1 * M / c * p0.v; Ca = -ES('mmG->G', A.d); Cg = -ES('mamG->aG', E["gl"].d)
    out["label fixing"] = -Cp * Cp.conj() - 0.5 * Cz ** 2 - 0.5 * Ca ** 2 - 0.5 * (Cg ** 2).sum(0)
    # matter: left pair (weak turns + hypercharge), right singles (hypercharge), colour turns on quarks
    PL, PR = (I4 + G5) / 2, (I4 - G5) / 2; u, d, e, n, ub, db, eb, nb = (E[k] for k in "u d e n ub db eb nb".split()); C = E["C"]
    L = sum(kin(a, b) for a, b in ((ub, u), (db, d), (eb, e), (nb, n)))
    for (ab, a, bb, b, Cm, YLH, YRa, YRb) in ((ub, u, db, d, C, YQ, YU, YD), (nb, n, eb, e, np.eye(3), YL, 0.0, YE)):
        L = L + 1j * blv(g * W3v / 2 + gp * YLH * Bv, ab, PL, a) + 1j * blv(-g * W3v / 2 + gp * YLH * Bv, bb, PL, b)
        L = L + 1j * g / np.sqrt(2) * (blCv(Wp.v, ab, Cm, PL, b) + blCv(Wm.v, bb, Cm.conj().T, PL, a)) + 1j * gp * (YRa * blv(Bv, ab, PR, a) + YRb * blv(Bv, bb, PR, b))
    for ab, a in ((ub, u), (db, d)): L = L + 1j * gs * ES('amG,fisG,aij,mst,fjtG->G', E["gl"].v, ab.v, TC, GAM, a.v)
    yk = g / (np.sqrt(2) * M); K1, K2, K1c, K2c = K[0], K[1], K[0].conj(), K[1].conj(); md, mu_, me = np.diag(E["md"]), np.diag(E["mu"]), np.diag(E["me"]); Cd = C.conj().T
    L = L - yk * (K1 * blC(ub, C @ md, PR, d) + K2 * blC(db, md, PR, d) + K1c * blC(db, md @ Cd, PL, u) + K2c * blC(db, md, PL, d))
    L = L - yk * (K2c * blC(ub, mu_, PR, u) - K1c * blC(db, Cd @ mu_, PR, u) + K2 * blC(ub, mu_, PL, u) - K1 * blC(ub, mu_ @ C, PL, d))
    L = L - yk * (K1 * blC(nb, me, PR, e) + K2 * blC(eb, me, PR, e) + K1c * blC(eb, me, PL, n) + K2c * blC(eb, me, PL, e)); out["matter"] = L
    # bookkeeping fields: minus (anti-field) x (change of the fixing condition under a label change)
    Xp, Xm, X0, Y = E["Xp"].times(xp), E["Xm"].times(xm), E["X0"].times(x0), E["Y"].times(y0); Xpb, Xmb, X0b, Yb = E["Xpb"].times(1 / xp), E["Xmb"].times(1 / xm), E["X0b"].times(x0), E["Yb"].times(y0)
    th3v, th3d, thBv, thBd = c * X0.v + s * Y.v, c * X0.d + s * Y.d, -s * X0.v + c * Y.v, -s * X0.d + c * Y.d
    Th = wmat(Xp.v, Xm.v, th3v); dTh = ES('ijmG->mijG', wmat(Xp.d, Xm.d, th3d)); dWv = dTh + 1j * g * (ES('ijG,mjkG->mikG', Th, W) - ES('mijG,jkG->mikG', W, Th))
    dWp, dWm, dW3 = np.sqrt(2) * dWv[:, 0, 1], np.sqrt(2) * dWv[:, 1, 0], 2 * dWv[:, 0, 0]; dZ, dA = c * dW3 - s * thBd, s * dW3 + c * thBd
    dKv = 1j * g * ES('ijG,jG->iG', Th, K) + 1j * gp * YH * thBv * K; Kc = K.conj(); dKc = -1j * g * ES('iG,ijG->jG', Kc, Th) - 1j * gp * YH * thBv * Kc
    dpp, dpm, dp0 = dKv[0] / p, dKc[0] / np.conj(p), (dKv[1] - dKc[1]) / (np.sqrt(2) * 1j * q)
    gh = -(Xpb.d * dWp).sum(0) - r2 * M * Xpb.v * dpp - (Xmb.d * dWm).sum(0) - np.conj(r2) * M * Xmb.v * dpm - (X0b.d * dZ).sum(0) - r1 * M / c * X0b.v * dp0 - (Yb.d * dA).sum(0)
    ThC = ES('aG,aij->ijG', E["G"].v, TC); dg = E["G"].d.transpose(1, 0, 2) + 2 * ES('mijG,aji->amG', 1j * gs * (ES('ijG,mjkG->mikG', ThC, Gm) - ES('mijG,jkG->mikG', Gm, ThC)), TC)
    out["bookkeeping"] = gh - ES('maG,amG->G', E["Gb"].d, dg); return out

def file_terms(E):
    """Every term of sml.tex as it stands, in order. A trailing * marks an alternative reading tested beside it."""
    g, s, c, M, mh, gs, al, be = (E[k] for k in "g s c M mh gs al beta".split()); Wp, Wm, Z, A, H, p0, pp, pm, gl = (E[k] for k in "Wp Wm Z A H p0 pp pm gl".split())
    u, d, e, n, ub, db, eb, nb = (E[k] for k in "u d e n ub db eb nb".split()); C = E["C"]; Cd = C.conj().T; T = {}; r2 = np.sqrt(2)
    vv = lambda X, Y: (X.v * Y.v).sum(0); dd = lambda X, Y: ES('nmG,nmG->G', X.d, Y.d); sd = lambda a, b: (a.d * b.d).sum(0); sv = lambda Wf, a, b: (Wf.v * (a.v * b.d - b.v * a.d)).sum(0)
    def tri(V): return (ES('nmG,mG,nG->G', V.d, Wp.v, Wm.v) - ES('nmG,nG,mG->G', V.d, Wp.v, Wm.v) - (ES('nG,mG,nmG->G', V.v, Wp.v, Wm.d) - ES('nG,mG,nmG->G', V.v, Wm.v, Wp.d))
                        + ES('mG,nG,nmG->G', V.v, Wp.v, Wm.d) - ES('mG,nG,nmG->G', V.v, Wm.v, Wp.d))
    T["gluon motion"] = -0.5 * ES('namG,namG->G', gl.d, gl.d); T["three gluons"] = -gs * ES('abc,manG,bmG,cnG->G', FC, gl.d, gl.v, gl.v)
    T["four gluons"] = -0.25 * gs ** 2 * ES('abc,ade,bmG,cnG,dmG,enG->G', FC, FC, gl.v, gl.v, gl.v, gl.v)
    T["quark-gluon *with g_s and the colour turn"] = 1j * gs * sum(ES('amG,fisG,aij,mst,fjtG->G', gl.v, ab.v, TC, GAM, a.v) for ab, a in ((ub, u), (db, d)))
    T["G motion"] = -ES('maG,maG->G', E["Gb"].d, E["G"].d); T["G-gluon"] = gs * ES('abc,maG,bG,cmG->G', FC, E["Gb"].d, E["G"].v, gl.v)
    T["W motion"] = -dd(Wp, Wm); T["W mass"] = -M * M * vv(Wp, Wm); T["Z motion"] = -0.5 * dd(Z, Z); T["Z mass"] = -M * M / (2 * c * c) * vv(Z, Z); T["A motion"] = -0.5 * dd(A, A)
    T["H motion"] = -0.5 * sd(H, H); T["H mass"] = -0.5 * mh ** 2 * H.v ** 2; T["phi+- motion"] = -sd(pp, pm); T["phi+- mass"] = -M * M * pp.v * pm.v; T["phi0 motion"] = -0.5 * sd(p0, p0)
    T["phi0 mass (file: M)"] = -M / (2 * c * c) * p0.v ** 2; T["phi0 mass *M^2"] = -M * M / (2 * c * c) * p0.v ** 2
    X = H.v ** 2 + p0.v ** 2 + 2 * pp.v * pm.v; T["beta_h term"] = -be * (2 * M * M / g ** 2 + 2 * M / g * H.v + 0.5 * X); T["constant"] = 2 * M ** 4 / g ** 2 * al + 0 * H.v
    T["Z W W"] = -1j * g * c * tri(Z); T["A W W"] = -1j * g * s * tri(A)
    T["W W W W (1)"] = -0.5 * g * g * vv(Wp, Wm) ** 2; T["W W W W (2)"] = 0.5 * g * g * vv(Wp, Wp) * vv(Wm, Wm)
    T["Z Z W W"] = g * g * c * c * (vv(Z, Wp) * vv(Z, Wm) - vv(Z, Z) * vv(Wp, Wm)); T["A A W W"] = g * g * s * s * (vv(A, Wp) * vv(A, Wm) - vv(A, A) * vv(Wp, Wm))
    T["A Z W W"] = g * g * s * c * (vv(A, Wp) * vv(Z, Wm) + vv(A, Wm) * vv(Z, Wp) - 2 * vv(A, Z) * vv(Wp, Wm))
    T["three-Higgs (file: g alpha)"] = -g * al * H.v * X; T["three-Higgs *g alpha_h M"] = -g * al * M * H.v * X; T["four-Higgs"] = -g * g * al / 8 * X ** 2
    T["W W H"] = -g * M * vv(Wp, Wm) * H.v; T["Z Z H"] = -0.5 * g * M / c ** 2 * vv(Z, Z) * H.v
    T["W phi0 phi: W+ part"] = -0.5j * g * sv(Wp, p0, pm); T["W phi0 phi: W- part"] = 0.5j * g * sv(Wm, p0, pp)
    T["W H phi: W+ part"] = 0.5 * g * sv(Wp, H, pm); T["W H phi: W- part (file: minus)"] = -0.5 * g * sv(Wm, H, pp)
    T["Z H phi0"] = 0.5 * g / c * sv(Z, H, p0); T["Z W phi M"] = -1j * g * s * s / c * M * (vv(Z, Wp) * pm.v - vv(Z, Wm) * pp.v); T["A W phi M"] = 1j * g * s * M * (vv(A, Wp) * pm.v - vv(A, Wm) * pp.v)
    T["Z phi+ phi-"] = -1j * g * (1 - 2 * c * c) / (2 * c) * sv(Z, pp, pm); T["A phi+ phi-"] = 1j * g * s * sv(A, pp, pm)
    T["W W (H, phi)^2"] = -0.25 * g * g * vv(Wp, Wm) * X; T["Z Z (H^2 + phi0^2) (file: 1/4)"] = -0.25 * g * g / c ** 2 * vv(Z, Z) * (H.v ** 2 + p0.v ** 2)
    T["Z Z phi+ phi- (file: 1/4)"] = -0.25 * g * g / c ** 2 * vv(Z, Z) * 2 * (2 * s * s - 1) ** 2 * pp.v * pm.v
    T["Z phi0 W phi"] = -0.5 * g * g * s * s / c * p0.v * (vv(Z, Wp) * pm.v + vv(Z, Wm) * pp.v); T["Z H W phi"] = -0.5j * g * g * s * s / c * H.v * (vv(Z, Wp) * pm.v - vv(Z, Wm) * pp.v)
    T["A phi0 W phi"] = 0.5 * g * g * s * p0.v * (vv(A, Wp) * pm.v + vv(A, Wm) * pp.v); T["A H W phi"] = 0.5j * g * g * s * H.v * (vv(A, Wp) * pm.v - vv(A, Wm) * pp.v)
    T["Z A phi+ phi-"] = -g * g * s / c * (2 * c * c - 1) * vv(Z, A) * pp.v * pm.v; T["A A phi+ phi- (file: g^1)"] = -g * s * s * vv(A, A) * pp.v * pm.v; T["A A phi+ phi- *g^2"] = -g * g * s * s * vv(A, A) * pp.v * pm.v
    ms = lambda ab, mm, a, Gm=I4: ES('fcsG,f,st,fctG->G', ab.v, mm, Gm, a.v)
    T["e motion + mass"] = kin(eb, e) - ms(eb, E["me"], e); T["nu motion"] = kin(nb, n); T["u motion + mass"] = kin(ub, u) - ms(ub, E["mu"], u); T["d motion + mass"] = kin(db, d) - ms(db, E["md"], d)
    T["A e"] = -1j * g * s * blv(A.v, eb, I4, e); T["A u"] = 1j * g * s * 2 / 3 * blv(A.v, ub, I4, u); T["A d"] = -1j * g * s / 3 * blv(A.v, db, I4, d)
    zc = 1j * g / (4 * c); T["Z nu"] = zc * blv(Z.v, nb, I4 + G5, n); T["Z e"] = zc * blv(Z.v, eb, (4 * s * s - 1) * I4 - G5, e)
    T["Z u (file)"] = zc * blv(Z.v, ub, (4 / 3 * s * s - 1) * I4 - G5, u); T["Z u *(1 - 8/3 s^2 + g5)"] = zc * blv(Z.v, ub, (1 - 8 / 3 * s * s) * I4 + G5, u)
    T["Z d (file)"] = zc * blv(Z.v, db, (1 - 8 / 3 * s * s) * I4 - G5, d); T["Z d *(4/3 s^2 - 1 - g5)"] = zc * blv(Z.v, db, (4 / 3 * s * s - 1) * I4 - G5, d)
    wc = 1j * g / (2 * r2); T["W+ nu e"] = wc * blv(Wp.v, nb, I4 + G5, e); T["W+ u d"] = wc * blCv(Wp.v, ub, C, I4 + G5, d); T["W- e nu"] = wc * blv(Wm.v, eb, I4 + G5, n); T["W- d u"] = wc * blCv(Wm.v, db, Cd, I4 + G5, u)
    yc = 1j * g / (2 * r2 * M); me, mu_, md = np.diag(E["me"]), np.diag(E["mu"]), np.diag(E["md"])
    T["phi+ nu e"] = -yc * pp.v * blC(nb, me, I4 - G5, e); T["phi- e nu"] = yc * pm.v * blC(eb, me, I4 + G5, n)
    T["H e e"] = -g / (2 * M) * H.v * ms(eb, E["me"], e); T["phi0 e e"] = -1j * g / (2 * M) * p0.v * ms(eb, E["me"], e, G5)
    T["phi+ u d (m_d)"] = -yc * pp.v * blC(ub, C @ md, I4 - G5, d); T["phi+ u d (m_u)"] = yc * pp.v * blC(ub, mu_ @ C, I4 + G5, d)
    T["phi- d u (m_d)"] = yc * pm.v * blC(db, md @ Cd, I4 + G5, u); T["phi- d u (m_u)"] = -yc * pm.v * blC(db, Cd @ mu_, I4 - G5, u)
    T["H u u"] = -g / (2 * M) * H.v * ms(ub, E["mu"], u); T["H d d"] = -g / (2 * M) * H.v * ms(db, E["md"], d)
    T["phi0 u u"] = 1j * g / (2 * M) * p0.v * ms(ub, E["mu"], u, G5); T["phi0 d d"] = -1j * g / (2 * M) * p0.v * ms(db, E["md"], d, G5)
    Xp, Xm, X0, Y, Xpb, Xmb, X0b, Yb = (E[k] for k in "Xp Xm X0 Y Xpb Xmb X0b Yb".split()); gv = lambda V, ab, a: (V.v * ab.d * a.v).sum(0)
    T["X+ motion + mass"] = -sd(Xpb, Xp) - M * M * Xpb.v * Xp.v; T["X- motion + mass"] = -sd(Xmb, Xm) - M * M * Xmb.v * Xm.v; T["X0 motion + mass"] = -sd(X0b, X0) - M * M / c ** 2 * X0b.v * X0.v; T["Y motion"] = -sd(Yb, Y)
    T["W+ X (c_w)"] = 1j * g * c * (gv(Wp, X0b, Xm) - gv(Wp, Xpb, X0)); T["W+ X (s_w)"] = 1j * g * s * (gv(Wp, Yb, Xm) - gv(Wp, Xpb, Y))
    T["W- X (c_w)"] = 1j * g * c * (gv(Wm, Xmb, X0) - gv(Wm, X0b, Xp)); T["W- X (s_w)"] = 1j * g * s * (gv(Wm, Xmb, Y) - gv(Wm, Yb, Xp))
    T["Z X X"] = 1j * g * c * (gv(Z, Xpb, Xp) - gv(Z, Xmb, Xm)); T["A X X"] = 1j * g * s * (gv(A, Xpb, Xp) - gv(A, Xmb, Xm))
    T["X X H"] = -0.5 * g * M * H.v * (Xpb.v * Xp.v + Xmb.v * Xm.v + X0b.v * X0.v / c ** 2)
    T["X+- X0 phi"] = (1 - 2 * c * c) / (2 * c) * 1j * g * M * (Xpb.v * X0.v * pp.v - Xmb.v * X0.v * pm.v); T["X0bar X phi"] = 1j * g * M / (2 * c) * (X0b.v * Xm.v * pp.v - X0b.v * Xp.v * pm.v)
    T["s_w M X phi (file: X0bar X-+)"] = 1j * g * M * s * (X0b.v * Xm.v * pp.v - X0b.v * Xp.v * pm.v); T["s_w M X phi *Xbar+- Y"] = 1j * g * M * s * (Xpb.v * Y.v * pp.v - Xmb.v * Y.v * pm.v)
    T["X X phi0"] = 0.5j * g * M * (Xpb.v * Xp.v * p0.v - Xmb.v * Xm.v * p0.v)
    return {k: mean(x) for k, x in T.items()}

def fit(conv, seeds, keep=None):
    rows, rhs = [], []
    for sd_ in seeds:
        E = setup(sd_); T = file_terms(E); names = [k for k in T if keep is None or keep(k)]; rows.append([T[k] for k in names]); rhs.append(sum(mean(x) for x in model(E, conv).values()))
    A, b = np.array(rows), np.array(rhs); co = np.linalg.lstsq(A, b, rcond=None)[0]; return names, co, np.linalg.norm(A @ co - b) / np.linalg.norm(b)

CONV = (1j, -1, 1, 1, 1, 1)                                      # phase of phi+, sign of phi0, bookkeeping phases: chosen to agree with the file
FIXES = [(r"+\frac{1}{2}ig^{2}_{s}(\bar{q}^{\sigma}_{i}", r"+\frac{1}{2}ig_{s}\lambda^{a}_{ij}(\bar{q}^{\sigma}_{i}"), (r"\frac{1}{2c^{2}_{w}}M\phi^{0}\phi^{0}", r"\frac{1}{2c^{2}_{w}}M^{2}\phi^{0}\phi^{0}"),
         (r"-g\alpha[H^3", r"-g\alpha_{h}M[H^3"), (r"-W^{-}_{\mu}(H\partial_{\mu}\phi^{+}-\phi^{+}\partial_{\mu}H)]", r"+W^{-}_{\mu}(H\partial_{\mu}\phi^{+}-\phi^{+}\partial_{\mu}H)]"),
         (r"-\frac{1}{4}g^{2}\frac{1}{c^{2}_{w}}Z^{0}_{\mu}Z^{0}_{\mu}[H^{2}", r"-\frac{1}{8}g^{2}\frac{1}{c^{2}_{w}}Z^{0}_{\mu}Z^{0}_{\mu}[H^{2}"), (r"g^{1}s^{2}_{w}A_{\mu}A_{\mu}", r"g^{2}s^{2}_{w}A_{\mu}A_{\mu}"),
         (r"(\bar{u}^{\lambda}_{j}\gamma^{\mu}(\frac{4}{3}s^{2}_{w}-1-\gamma^{5})u^{\lambda}_{j})", r"(\bar{u}^{\lambda}_{j}\gamma^{\mu}(1-\frac{8}{3}s^{2}_{w}+\gamma^{5})u^{\lambda}_{j})"),
         (r"(\bar{d}^{\lambda}_{j}\gamma^{\mu}(1-\frac{8}{3}s^{2}_{w}-\gamma^{5})d^{\lambda}_{j})", r"(\bar{d}^{\lambda}_{j}\gamma^{\mu}(\frac{4}{3}s^{2}_{w}-1-\gamma^{5})d^{\lambda}_{j})"),
         (r"+igMs_{w}[\bar{X}^{0}X^{-}\phi^{+}-\bar{X}^{0}X^{+}\phi^{-}]", r"-igMs_{w}[\bar{X}^{+}Y\phi^{+}-\bar{X}^{-}Y\phi^{-}]"),
         (r"+\frac{1}{2}g\frac{1}{c_{w}}(Z^{0}_{\mu}(H", r"+\frac{1}{2}g\frac{1}{c_{w}}Z^{0}_{\mu}(H")]
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 104
    print("ingredients from the model: weak turns", len(TW), " colour turns", len(TC), " hypercharges (left pair quarks, up, down, left pair leptons, electron):", round(YQ, 4), round(YU, 4), round(YD, 4), YL, YE)
    names, co, res = fit(CONV, range(n)); one = [k for k, c in zip(names, co) if abs(c - 1) < 1e-6]
    print(f"model's short form, expanded, against {len(names)} pieces of sml.tex on {n} random sets of fields and numbers: leftover {res:.1e}")
    print(f"pieces of the file that come out with the number 1: {len(one)}.  The others:")
    for k, c in zip(names, co):
        if abs(c - 1) > 1e-6: print(f"   {k:45} {c.real:+.4f} {c.imag:+.4f}i")
    tex = open("sml.tex").read(); done = 0
    for a_, b_ in FIXES:
        if a_ in tex: tex = tex.replace(a_, b_); done += 1
    tex = tex.replace("% Extracted and typed", "% sml_from_model.tex: the model's short form (model.tex, lines L1 to L5), expanded and checked by sm_replicate.py.\n% It is sml.tex with the " + str(done) + " places corrected where the expansion disagrees with the file as typed.\n% Original header follows.\n% Extracted and typed", 1)
    open("sml_from_model.tex", "w").write(tex); print(f"wrote sml_from_model.tex ({done} of {len(FIXES)} corrections applied)")
