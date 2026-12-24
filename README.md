# Possibility-Relativity
Multi-dimensional framework where every dimension has a limited number of slots. Some are used and the rest are free. How much room is left sets limits like c. Model goes through GR, QFT, and the rest of the standard model.
> Gravity, matter and forces from used and possible states

Section 16 lists the additions and changes, along with the reasons for them.

**Companion:** `possibility_relativity_speculative_new.md` (everything that is not settled).

| Label | Meaning |
| --- | --- |
| **[IN]** | Assumed |
| **[OUT]** | Follows from what is assumed |
| **[NEW]** | Predicted and not yet observed |
| **[IN+]** | An additional input outside the core, used only in section 14 and identified where it is used |

## Contents

1. [The model in brief](#1-the-model-in-brief)
2. [Rules](#2-rules)
3. [General relativity](#3-general-relativity)
4. [Quantum field theory](#4-quantum-field-theory)
5. [Matter and forces](#5-matter-and-forces)
6. [Measured inputs](#6-measured-inputs)
7. [What is assumed](#7-what-is-assumed)
8. [Predictions](#8-predictions)
9. [Related work](#9-related-work)
10. [Checks](#10-checks)
11. [Changes](#11-changes)
12. [The probability dimension: What is used and what is not](#12-the-probability-dimension-what-is-used-and-what-is-not)
13. [What follows further from the rules](#13-what-follows-further-from-the-rules)
14. [Known results reproduced with one added input each](#14-known-results-reproduced-with-one-added-input-each)
15. [Checks for sections 12–14, and predictions](#15-checks-for-sections-1214-and-predictions)
16. [What this file adds to core 1.2, and what it alters](#16-what-this-file-adds-to-core-12-and-what-it-alters)

## 1. The model in brief

Every dimension has a limited number of places. Some are used and the rest are free. How much room is left sets how fast anything can happen there, as judged from somewhere else. That one quantity, used against possible, is the working part of the model.

- Gravity. Energy uses places on the surface around it. Less room is left, so lengths stretch and clocks slow. Asked of every observer, this is Einstein's equation.

- Quantum behavior. Paths that no record tells apart are added with their phases.

- Defined and undefined. **[2.0]** Gravity is the spatial places occupied, relative to the observer. Every dimension has a probability dimension; what is undefined sits there, outside space, and fills no spatial place until it collapses (section 12).

- Matter. A particle is a pattern of plus and minus signs across a few hidden dimensions.

- Forces. Only differences in labeling between points are real. Keeping track of them requires carriers. A carrier moves filling around; it never changes how much is used.

- Mass. A slot that is full in empty space links a pattern's two hands. The turning between them is the particle's mass.

"Relativity" is meant literally. Everyone measures the same $c$ where they are. What differs between observers is the relative $c$: how much room is left there, seen from here.

What the model does: starting from the rules in section 2 and the assumptions listed in section 7, it arrives at the equations of general relativity, quantum field theory and the Standard Model. It needs every measured input those theories need, plus one to three more for a new carrier (section 6). It also adds three more matter particles.

What it does not do: explain the values of those inputs, or describe gravity near the Planck scale. Where it gives the same equations as existing theories, it passes the same tests, so those tests support it no more than they support the originals.

## 2. Rules

**[IN]**

Numbered P1 to P7. These are NOT the R1 to R8 of core 2.0.1 (section 11 has the map).

**P1 — Paths.** The amplitude is the sum over paths that no record distinguishes:

$$
\mathcal{A}=\sum_{\text{indistinguishable paths}} e^{iS/\hbar}
$$

$S/\hbar$ is the phase a path collects.

**P2 — Frequency.** The frequency of an outcome is

$$
\text{frequency}=|\mathcal{A}|^2.
$$

**P3 — Room.** In each dimension,

$$
f=\frac{\mathrm{used}}{\mathrm{possible}},\qquad c_{\mathrm{relative}}=c\sqrt{1-f}.
$$

**P4 — Motion.** Everything moves at $c$, shared among its dimensions.

**P5 — Inversion.** At a boundary, a path and the same path with every direction reversed are one thing and are summed.

**P6 — Labels.** Signs are labeled separately at every point; only turns between points are real. A turn never changes how many places are used in a dimension.

**P7 — Slots.** A slot is the difference between two patterns of opposite hand. It changes how many places are used.

One placeholder ("shell") with $N$ places, $n$ of them used, and $f=n/N$:

| Operation | Equation | Interpretation |
| --- | --- | --- |
| Add one | $a^\dagger\lvert n\rangle=\sqrt{(n+1)(1-f)}\lvert n+1\rangle$ | |
| Remove-add minus add-remove | $[a,a^\dagger]=1-2f$ | **[OUT]** |
| Unlimited $N$ ($f\to0$) | $[a,a^\dagger]=1$ | Carriers and slots |
| $N=1$ | $aa^\dagger+a^\dagger a=1$ | Matter |

## 3. General relativity

### 3.1 The counting rule

For every observer and every small sphere of radius $r$ around them holding energy $E$:

$$
\begin{aligned}
\mathrm{possible}&=\frac{\pi r^2}{L_{\mathrm P}^2} &&\text{[IN]}\\
\mathrm{used}&=\frac{2\pi rE}{\hbar c} &&\text{[IN]}\\
f&=\frac{\mathrm{used}}{\mathrm{possible}}=\frac{2GE}{rc^4} &&\text{[OUT]}
\end{aligned}
$$

Here, $L_{\mathrm P}$ is the Planck length, with $L_{\mathrm P}^2=\hbar G/c^3$.

**[2.0]** $E$ is the energy occupying spatial places relative to the observer (section 12).

$r$ is defined by the sphere's area, $4\pi r^2$. The outward distance across it is

$$
d\ell=\frac{dr}{\sqrt{1-f}}.\tag{1}
$$

Empty space has a small filling of its own, $f_0=r^2/R^2$.

### 3.2 From counting to Einstein's equation

**Step 1 — Geometry.** In curved space, a small ball around a freely falling observer obeys (1) with increasing accuracy as $r$ shrinks, with

$$
\begin{aligned}
f&=\frac{r^2}{6}\times(\text{curvature of space})\\
 &=\frac{r^2}{3}G_{ab}u^a u^b.
\end{aligned}\tag{2}
$$

Here, $G_{ab}$ is Einstein's tensor, and $u$ is the observer's direction in time. The second line is Gauss's relation, $\text{curvature of space}=2G_{ab}u^a u^b$, for the space at right angles to $u$.

**Step 2 — Counting.** The ball holds $E=\frac{4\pi}{3}r^3 T_{ab}u^a u^b$, so

$$
f=\frac{8\pi G}{3c^4}r^2 T_{ab}u^a u^b+\frac{r^2}{R^2}.\tag{3}
$$

**Step 3 — Equating (2) and (3).** The $r^2$ cancels. With $\Lambda=3/R^2$ and $g_{ab}u^a u^b=-1$,

$$
\left(G_{ab}+\Lambda g_{ab}-\frac{8\pi G}{c^4}T_{ab}\right)u^a u^b=0.\tag{4}
$$

**Step 4 — Every observer.** The bracket is symmetric, so it has 10 components. Equation (4) holds for every $u$, and ten different observers are enough to fix all ten. Therefore, the bracket itself is zero:

$$
\boxed{G_{ab}+\Lambda g_{ab}=\frac{8\pi G}{c^4}T_{ab}}\tag{5}
$$

**[OUT]**

This is Einstein's equation with a cosmological constant. The steps run backward as well, so the counting rule and Einstein's equation are the same statement in different words.

### 3.3 What carries over

Because (5) is Einstein's equation, every result proved from it holds here too: black holes with and without spin, light bending, orbits, gravitational waves, expanding universes, and the theorems about horizons and singularities, each under the assumptions it already needs.

Every measurement that agrees with general relativity agrees with this model.

Two conditions apply:

- space and time are smooth on the scale used, so r is far larger than the Planck length;

- $T_{ab}$ is the full energy, momentum and pressure of everything present. **[2.0]** "Present" means occupying spatial places relative to the observer: defined there. What is undefined is in its probability dimension and is not in $T_{ab}$ (12.2).

Where counting single places would matter, the equivalence is not claimed.

### 3.4 The model's reading of a single mass

For a nonspinning mass viewed from far away, $f=2GM/(rc^2)$.

| Quantity | Expression | Interpretation |
| --- | --- | --- |
| Clock rate | $\sqrt{1-f}$ | |
| Outward light speed | $c(1-f)$ | One factor from time, one from length |
| Sideways light speed | $c\sqrt{1-f}$ | The factor from time only |
| Pull | $\frac{GM}{r^2\sqrt{1-f}}$ | Felt by someone held in place |
| Light circles | $f=2/3$ | |
| Horizon | $f=1$ | No room left |

Inside matter, outward length still follows $f$. Clocks follow the pull, which includes pressure:

$$
\frac{d(\ln\mathrm{rate})}{dr}=\frac{f/r+8\pi Gpr/c^4}{2(1-f)}.
$$

### 3.5 Motion

From P4, a moving mass spends $(v/c)^2$ of its motion in space and $1-(v/c)^2$ in its own loop, so its clock runs at $\sqrt{1-v^2/c^2}$. Special relativity is the $f=0$ case.

In orbit, both drains add:

$$
\text{clock rate}=\sqrt{1-f-\frac{v^2}{c^2}}
$$

for sideways motion. This is not an extra rule; it follows from (5) for the space around a single mass. **[OUT]**

### 3.6 The model's reading of spin, charge, and empty space

Using units $G=c=1$, the known solution of (5) for a steady spinning, charged mass in empty space reads:

- **Distance:** $d=r+ia\cos\theta$, where $a$ is spin per mass and $\theta$ is the angle; the spin part is imaginary.
- **Mass:** fills by $\operatorname{Re}(2M/d)$.
- **Charge:** empties by $Q^2/\lvert d\rvert^2$.
- **Empty space:** fills by sideways distance squared, divided by $R^2$.

On the equator, together:

$$
F=\frac{2M}{r}-\frac{Q^2}{r^2}+\frac{r^2+a^2}{R^2}.
$$

The horizon occurs where

$$
r^2+a^2-r^2F=0.
$$

Only without spin is this $F=1$.

These are the established solutions in the model's words, not separate assumptions.

## 4. Quantum field theory

### Energy

P4 in symbols:

$$
\left(\frac{pc}{E}\right)^2+\left(\frac{mc^2}{E}\right)^2=1,
$$

which is

$$
E^2=p^2c^2+m^2c^4.
$$

**[OUT]**

### Field

One shell for each momentum $p$, each turning at its own energy, together with the shells of the opposite pattern ($\hbar=c=1$):

$$
\mathrm{field}(x)=\sum_p\frac{a_p e^{-ip\cdot x}+b_p^\dagger e^{ip\cdot x}}{\sqrt{2E}}.
$$

With $N=1$ for matter and no limit for carriers and slots, and with matter shells changing sign when two are swapped **[IN]**, nothing acts outside the light cone:

$$
[\mathrm{field}(x),\mathrm{field}(y)^\dagger]=0
$$

for $x$ and $y$ out of reach of each other (for matter, the same with a plus sign). **[OUT]**

### Paths

P1 applied to whole histories of the fields is the path integral:

$$
\mathcal{A}=\sum_{\text{histories}} e^{iS[\mathrm{fields}]/\hbar}.
$$

P1 and P2 with this $S$ give all the usual rules: propagators, vertices, and loops.

### Matter

A pattern has a right and a left hand, each moving at $c$. A link $m$ joins them:

$$
\begin{aligned}
i\left(\partial_t+\boldsymbol{s}\cdot\nabla\right)\mathrm{right}&=m\,\mathrm{left},\\
i\left(\partial_t-\boldsymbol{s}\cdot\nabla\right)\mathrm{left}&=m\,\mathrm{right}.
\end{aligned}
$$

Here, $\boldsymbol{s}$ denotes the three spin directions. Together these are Dirac's equation, and they return $E^2=p^2+m^2$. The turning between hands is the particle's loop. At speed $v$, for spin along the motion:

$$
\text{right share}=\frac{1+v/c}{2},\qquad
\text{left share}=\frac{1-v/c}{2}.
$$

**[OUT]**

## 5. Matter and forces

### 5.1 Patterns

Six signs, each $+$ or $-$ **[IN]**:

$$
s=(\underbrace{s_1 s_2 s_3}_{\text{color}}\mid\underbrace{s_4 s_5}_{\text{weak}}\mid\underbrace{s_6}_{\text{hand}}).
$$

Inversion (P5) multiplies a pattern by the product of its signs and adds it to itself:

- Product $+1$: $1+1=2$; stays.
- Product $-1$: $1-1=0$; cancels.

32 of the 64 stay **[OUT]**. Their charges:

$$
\begin{aligned}
Y&=-\frac{s_1+s_2+s_3}{6}+\frac{s_4+s_5}{4} &&\text{(hypercharge)}\\
T&=\frac{s_4-s_5}{4} &&\text{(weak)}\\
Q&=Y+T &&\text{(electric)}\\
X&=-\frac{s_1+s_2+s_3}{3} &&\text{(block charge)}
\end{aligned}
$$

Reversing all six signs gives the antiparticle. The left-handed ($s_6=-$) and right-handed ($s_6=+$) particles are:

| Particle | Hand | Colors | $Y$ | $T$ | $Q$ | $X$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Up, down quark | Left | 3 | $1/6$ | $\pm1/2$ | $2/3,-1/3$ | $1/3$ |
| Neutrino, electron | Left | 1 | $-1/2$ | $\pm1/2$ | $0,-1$ | $-1$ |
| Up quark | Right | 3 | $2/3$ | $0$ | $2/3$ | $1/3$ |
| Down quark | Right | 3 | $-1/3$ | $0$ | $-1/3$ | $1/3$ |
| Electron | Right | 1 | $-1$ | $0$ | $-1$ | $-1$ |
| Neutrino's partner **[NEW]** | Right | 1 | $0$ | $0$ | $0$ | $-1$ |

This is 16 particle states, and their 16 antiparticles complete the 32. The weak force acts only where $s_4\text{ and }s_5$ differ, which for particles is the left hand only **[OUT]**.

There are three such families **[IN]**.

### 5.2 Carriers

The color signs are one dimension and the weak signs another **[IN]**. Turns that leave the used count of each unchanged (P6):

| Number of turns | Turns | Force or carrier |
| ---: | --- | --- |
| 8 | Among the color places | Strong force |
| 3 | Among the weak places | Weak force |
| 1 | Overall turn along $Y$ | Hypercharge |
| 1 | Overall turn along $X$ | Thirteenth carrier **[NEW]** |

The step of a pattern from point to point is then

$$
D=d-ig_sG\cdot(\text{color turns})-igW\cdot(\text{weak turns})-ig'YB-ig_xXC,
$$

plus the usual turning of spin directions where space is curved. Each carrier's field is what is left over after going around a small loop:

$$
F=\frac{i}{g}[D,D].
$$

All the sums that must vanish for these forces to be consistent do vanish **[OUT]**. For the thirteenth carrier they vanish only because the neutrino's partner exists.

### 5.3 The Higgs slot

The difference between the left and right patterns of one particle is one weak sign and the hand: a weak pair with $Y=1/2$ and $X=0$. Call it $H$. It is full in empty space **[IN]**:

$$
|H|=\frac{v}{\sqrt{2}}
$$

(measured: 174 GeV).

It gives the $W$ and $Z$ their mass and leaves light with none, because light is the mix that does not move the full part ($Q=0$):

$$
m_W=\frac{gv}{2},\qquad m_Z=\frac{m_W}{\cos\theta_{\mathrm{mix}}}.
$$

$$
m_{\mathrm{particle}}=\frac{yv}{\sqrt{2}}.
$$

Here, $y$ is the particle's link and $\theta_{\mathrm{mix}}$ is the mixing angle. **[OUT]**

No slot carrying color exists. **[IN]**

### 5.4 Everything in one line

Total phase of a history, using the simplest terms the rules allow **[IN]**:

$$
\begin{aligned}
S=\int\sqrt{-g}\;\Big[&
\frac{c^4}{16\pi G}(R-2\Lambda)\\
&-\frac14(\mathrm{strong}^2+\mathrm{weak}^2+\mathrm{hypercharge}^2+C^2)\\
&+\sum_{\text{patterns}}\bar\psi\,i\gamma\cdot D\,\psi\\
&+|DH|^2-\lambda\left(|H|^2-\frac{v^2}{2}\right)^2\\
&-\left(\bar\psi_{\mathrm{left}}\,yH\,\psi_{\mathrm{right}}+\mathrm{reverse}\right)\\
&+\theta(\mathrm{strong}\cdot\mathrm{strong\text{-}dual})\Big].
\end{aligned}
$$

The six terms, in order, represent gravity, carriers, matter, the Higgs slot, links, and the strong angle.

Varying the geometry in S gives equation (5). Varying the rest gives the field equations.

Units: $\hbar=c=1$ except in the gravity term. Signs in S follow the usual particle-physics convention, with curvature signed so that gravity attracts. A small mixing of the B and C carriers is also allowed by the rules; it is set to zero here for clarity.

### 5.5 Recovering the Standard Model

Take away the thirteenth carrier ($g_x\to0$). What remains is the Standard Model with neutrino masses, term by term, coupled to general relativity in the usual way. So its calculations and its measured successes carry over, wherever the thirteenth carrier's effects are too small to see.

Force strengths change with energy exactly as in the Standard Model:

$$
\frac{d(1/\alpha)}{d\ln(\mathrm{energy})}=-\frac{b}{2\pi},\qquad
b=\sum (-1)^h\left(\frac13-h^2\right)(\mathrm{charge})^2.
$$

Here, $h$ is spin in half steps; the weights are $1/3$ for a slot, $2/3$ for matter, and $-11/3$ for a carrier.

| Force | $b$ |
| --- | ---: |
| Hypercharge | $41/6$ |
| Weak | $-19/6$ |
| Strong | $-7$ |

**[OUT]**

## 6. Measured inputs

The same ones the existing theories take from experiment:

| Sector | Inputs | Count |
| --- | --- | ---: |
| Gravity | $G$ (the size of one place) and $\Lambda$ (empty space's own filling) | 2 |
| Forces | Three strengths: $g_s$, $g$, $g'$ | 3 |
| Higgs | $v$ and $\lambda$ | 2 |
| Quarks | 6 masses and 4 mixing numbers | 10 |
| Leptons | 3 masses | 3 |
| Strong angle | $\theta$ | 1 |
| Neutrinos | 3 masses and 4 mixing numbers | 7 |
| **Total** | | **28** |

The Standard Model takes 19 of these, or 26 with neutrino masses. General relativity takes the other 2.

The new carrier adds between one and three more:

| Additional input | Status |
| --- | --- |
| Its strength $g_x$ | Always |
| Its mixing with hypercharge (set to zero in 5.4) | Allowed by the rules |
| Whatever sets its mass, if it has one | Outside this core |

So the model needs 29 to 31 numbers where the existing theories need 28.

On measured numbers: core 2.0.1 contained none. This file does, in this section, in 5.3 and in 8.1, so that it can be compared with experiment. None is used to choose a rule.

## 7. What is assumed

- rules P1 to P7

- the two counts in 3.1, and that they hold forevery observer

- **[2.0]** every dimension has a probability dimension; used is what is defined, possible minus used is what is undefined (section 12)

- three dimensions of space, one of time **[2.0]** replaced by: one dimension of space with one complex turn shared by all things seen (12.21). This removes 30 separate choices and 2 dimensions.

- matter carries a half step of spin, and swapping two alike matter things changes the sign

- six signs, split 3 + 2 + 1; color and weak are separate dimensions

- three families

- the Higgs slot is full in empty space; it is the only slot, and no slot carries color

- the simplest terms allowed by the rules are the ones that appear in S

The six signs, the three families and the Higgs slot were chosen with the known particles in view. The model shows that a short set of assumptions is enough. It does not show that these are the only ones possible.

## 8. Predictions

### 8.1 New particles

**[NEW]**

Three partners of the neutrino, one per family: right-handed, with no color, weak or electric charge. In this core each is simply the neutrino's other hand, and equally light.

One more carrier, neutral, spin 1:

- it acts on X: quarks 1/3, leptons -1 (antiparticles opposite), Higgs 0

- it acts equally on left and right hands, unlike the W and Z

These four come together: without the partners, the carrier is inconsistent.

In this core nothing gives the carrier a mass, because the Higgs has $X=0$. A massless carrier is a long-range force between ordinary objects, so its charge must be extremely small: below about $0.8\times10^{-24}$ of the electric charge (MICROSCOPE, [arXiv:1712.00856](https://arxiv.org/abs/1712.00856), abstract).

If something outside this core makes it heavy, its strength can be ordinary. It would then decay to each charged lepton pair three times as often as to each kind of light quark pair, if it is not mixed with hypercharge.

### 8.2 Things that should not exist

- a right-handed W

- a carrier that turns quarks into leptons

- a colored slot

- ordinary proton decay

- double beta decay without neutrinos. It changes X by 2, and nothing in this core changes X. Seeing it would mean something carrying two units of X is full in empty space, such as the second slot of core 2.0.1. Neutrinos would then be their own antiparticles.

- a matter particle whose charges are not in the table, such as a stray charge of 1/2

### 8.3 Things that must hold

- general relativity, wherever space is smooth: no departures outside horizons, waves at c with two polarizations

- everything falling alike under gravity alone. The new carrier, if massless, breaks this slightly, because it pulls differently on different materials. That is what limits it.

- the same c forevery observer where they are

- the Standard Model's results, up to the effects of the new particles

### 8.4 What would prove it wrong

Any item in 8.2 confirmed, any item in 8.3 broken, or proof that the neutrino has no right-handed partner. Not finding the new particles does not rule the model out: no known force acts on the partners, and nothing here sets how weak the carrier is. 8.2 and 8.3 agree with the Standard Model and general relativity, so passing them does not favor this model. Finding a force that acts on X would support it, along with other theories that contain the same carrier.

## 9. Related work

Parts of this model have been reached by other routes. These should be cited and compared.

- Einstein's equation from entropy on horizons: T. Jacobson (1995)

- the entropy counts used in 3.1: J. Bekenstein; S. Hawking

- Einstein's equation as a rule about small spheres forevery observer: R. Feynman's lectures

- particles as sign patterns: SO(10) theories (H. Georgi; H. Fritzsch and P. Minkowski)

- the thirteenth carrier: "B - L" extensions of the Standard Model

- gravity from finite capacity: "Causal Capacity Relativity" (thesis draft, GitHub user j10leblanc), whose gravity count appears to match 3.1. Seen only in excerpts so far and found after looking for a name for this theory that was not taken after finishing the core. They differ but we may be onto a similar foundational point.

## 10. Checks

All of these run from one script:

```bash
python3 possibility_relativity_checks.py
```

**Reported result: 41 checks, 0 failed.** The run takes about ten seconds. Each check is one of three kinds:

- **TEST** — 33 computed independently of the statement it supports; it could have failed. Several come with a control that must fail, and does.

- **MEAS** — 4 the model's formula against a measured number

- **ARITH** — 4 arithmetic on numbers typed in; shows the file is consistent, no more

#### Section 2

- **TEST** — remove-add minus add-remove = $1-2f$ for $N=1$, 2, 5, 1000; plus = 1 for one place

- **TEST** — one place with shares 0.8 and 0.2 turns at 0.8, the loop rate at $0.6c$

#### Section 3

- **TEST** — 3.2 eq (2), first line: small balls in a randomly curved space, ratio 0.9951, 0.9988, 0.9997 at sizes 0.08, 0.04, 0.02; the error falls four times per halving

- **TEST** — 3.2 eq (2), second line: curvature of the space at right angles to a random observer = $2G_{ab}u^a u^b$, for a random curvature of space and time

- **TEST** — 3.2 step 4: ten observers give ten independent conditions

- **TEST** — 3.4 pull from the slope of the clock rate; light circles at $f=0.666667$

- **TEST** — 3.4 clock at the center of a ball of constant density (surface filling 0.5), from the slope formula with pressure: 0.56066, the exact value. Control: with pressure left out it gives 0.5946.

- **TEST** — 3.6 the spinning, charged mass in empty space, at a point off the equator, substituted into equation (5) with the charge's own field as the source: gap $1.7\times10^{-15}$ of the largest term. Control: without the charge's field the gap is 0.4.

- **ARITH** — 3.5 the adding rule; 3.6 the edge condition on the equator

- **MEAS** — satellite clock against a ground clock: +38.5 microseconds a day (clocks are built with an offset of 38.6; the ground's own turning is left out here)

- **MEAS** — light grazing the Sun bends by 1.7512 arcseconds (measured 1.75)

- **MEAS** — Mercury's orbit turns by 42.98 arcseconds a century (measured 42.98)

#### Section 4

- **TEST** — energy from the two linked hands; hand shares 0.8 and 0.2 at $0.6c$

- **TEST** — nothing acts outside the light cone: leftover 0.00003. Controls: 0.0196 without the opposite's shells, 0.0392 with the wrong N; inside the cone it does not vanish.

- **TEST** — the weights 1/3, 2/3, -11/3 from summing the sideways shells of a charged thing

#### Section 5

- **TEST** — 5.1 32 patterns; the table's rows rebuilt from the patterns; the electric charges that occur; no right-handed particle feels the weak force

- **TEST** — 5.2 of 45 turns, 13 kept. Of the 32 removed: 30 turn quarks into leptons, 24 of those could also make a proton decay, 2 are a right-handed weak force.

- **TEST** — 5.2 ten charge sums zero; X and $X^3$ fail without the partner; weak pairs even; color triples balance

- **TEST** — 5.3 left to right of one particle is the same change for all 16: Y 1/2, T 1/2, X 0, no color

- **TEST** — 5.3 with random strengths, a full weak pair leaves one carrier without mass, and it acts as $Q=Y+T$; $\frac{m_Z}{m_W}\cos\theta_{\mathrm{mix}}=1$. Control: a weak triple in its place gives 1.414.

- **MEAS** — 5.3 measured $m_W/m_Z=0.8813$ against $\cos\theta_{\mathrm{mix,measured}}=0.8768$. They differ by the known corrections of about half a percent. (Values typed from memory.)

- **TEST** — 5.3 30 kinds of slot could decay the proton, and all 30 carry color

- **TEST** — 5.5 41/6, -19/6, -7, with the carriers' own part computed from the turns

#### Section 8

- **TEST** — a link from the partner to its own opposite would change X by 2

- **ARITH** — double beta decay without neutrinos changes X by 2; the 3 to 1 pair rates

Not in that script, because they are long or are scans of many readings:

- **`sm_replicate.py`** — 5.5: the terms built from the patterns against all 96 pieces of the written-out Standard Model, leftover $2\times10^{-15}$ (about 6 minutes; it does not include the thirteenth carrier or the partner)

- **`gravity_waves.py`** — 8.3: two polarizations from an orbiting pair

- **`two_body_orbit.py`, `kerr_offequator.py`, `gravity_one_rule.py`** — 3.3 and 3.6

These use the rule numbers of core 2.0.1.

What the checks show: the equations are consistent with each other, with the established solutions and with the classic measurements. The **MEAS** lines are passed equally by general relativity and the Standard Model, so they are not evidence for this model over those.

## 11. Changes

### From version 1.1

- **Section 10:** Checks extended from 13 to 41, each labeled TEST, MEAS, or ARITH; controls added.
- No statement, equation, or assumption changed.

### From version 1.0 (errors fixed)

| Section | Change |
| --- | --- |
| 8.3 | "Everything falling alike" now says under gravity alone. |
| 8.2 | Double beta decay without neutrinos added. |
| 8.1 | States that the carrier has no mass in this core and what follows. |
| 1, 6 | The number of inputs: one to three more than the existing theories, not the same. |
| 10 | Every check now names a script. |
| 2 | Rules renamed P1 through P7 to avoid confusion with R1 through R8. |

### From core 2.0.1

**Rule numbers:**

| This model | Core 2.0.1 |
| --- | --- |
| P1 | R1 |
| P2 | R2 |
| P3 | R3 |
| P5 | R6 |
| P4 | "Everything moves at $c$" in section 3 |
| P6 and P7 | Label, turn, and slot assumptions in section 6 |

**Not used here:**

- R4: Distance as an angle, with match = $\cos^2$.
- R5: Full means the next thing added starts a larger shell.
- R7: Dimensions can be summed (3.5 now follows from equation (5) instead).
- R8: All histories that match every record count equally.
- The picture of records, slices, and collapse.

**Slot assumption:** "No slot carries color" replaces "only complete sets with a part that can be full in empty space." It removes the same 30 proton-decay slots. It is narrower in one way: only the Higgs slot is included here.

**Fork:** Core 2.0.1 left open whether a second slot exists. This core takes the branch without it: a massless carrier, and neutrinos that are not their own antiparticles.

## 12. The probability dimension: What is used and what is not

*Added in this file.*

This is the chain worked through step by step after core 1.2. It is P1, P2 and P3 applied to each dimension's own probabilities, with one reading fixed: what "used" means.

### 12.1 Defined and undefined

**[IN]**

- **Used:** What is defined in a dimension, relative to the observer.
- **Possible minus used:** What is undefined there.

$$
c_{\mathrm{relative}}=c\sqrt{\frac{\mathrm{possible}-\mathrm{used}}{\mathrm{possible}}}
=c\sqrt{\text{undefined share}}.
$$

Every dimension has a probability dimension of its own (P1, P2): every possible filling, each with an amplitude. Above it is a summed dimension, fixed at one.

- **Full (a black hole in that dimension):** Everything is defined; relative $c=0$.
- **Empty (a white hole in that dimension):** Everything is undefined; relative $c$ is greatest.

The split is made dimension by dimension, and axis by axis. A thing can be undefined on one axis and defined on others, and the undefined axis stays tied to the defined ones.

That tie is entanglement. Nothing travels when it is revealed; it was already there.

### 12.2 Gravity is the spatial places occupied

**[OUT]**

From 3.1 with 12.1: gravity counts what occupies spatial places relative to the observer, and nothing else. What is undefined in place is spread through space's probability dimension and fills no spatial place until it collapses.

| Stage | Filling |
| --- | --- |
| In a star | Light's energy fills places: it counts and lowers relative $c$ there. |
| At emission | Those places are freed: the star's filling and pull drop. |
| In transit | No spatial place is filled anywhere; the count is in the probability dimension, spread over every place it could land, summing to one. |
| At collapse | Places are filled where it lands: its pull appears there. |

The total is conserved over the whole: places filled in space plus units in transit.

Section 3.2's four steps are unchanged with E read this way.

A change in a source's filling spreads outward at c, so an observer at distance R sees the pull fall at $R/c$: the same pull at every distance and time as in the usual account, for a source radiating into empty space.

### 12.3 One unit

**[OUT]**

Light of any color changes the count at its own reduced wavelength by exactly $2\pi$: one whole unit (see 13.6). So filling leaves a source and arrives elsewhere in whole units, and where a unit arrives is set by amplitudes, with interference between paths.

This is the model's quantum gravity: not a unit of ripple in space, but a unit of what SOURCES gravity, moving from one place to another by way of the probability dimension.

### 12.4 Matter in more than one place

**[OUT]**

The same rule. A mass that is defined in place fills spatial places. Spread over a size s, its count is in the probability dimension over $s/\ell_{\mathrm{own}}$ places, each with share $\ell_{\mathrm{own}}/s$ (137 places for an electron in an atom). At collapse the whole count returns to space at one place.

Bound matter: a thing fills spatial places at every scale on which "it is inside" is defined. An electron in an atom is undefined in place within the atom and defined as being in it, so it fills places at the atom's scale and above.

The edges of a spread. Reading the rate at which the amplitude changes from place to place as motion (P4) [this step is chosen, not derived], the speed grows outward and reaches c at $\frac{2s^2}{\ell_{\mathrm{own}}}$. There the whole share of c is spent on motion and lengths go to zero, as for a mass pushed toward light speed: the spread stretches more and more at the edges, where the chance trends to zero.

### 12.5 Collapse

**[OUT]**

For N paths reaching a place (P1, P2):

$$
\begin{aligned}
\text{chance}&=\frac{\left|\sum_{j=1}^N a_j\right|^2}{N^2}\\
&=\frac{1}{N^2}\sum_{j,k}\cos(\phi_j-\phi_k).
\end{aligned}
$$

Exactly: possible = all pairs of paths; used = pairs that agree minus pairs that oppose.

So an amplitude is a filling: the measure of arrangements that lead to a place, out of all of them. A place in the probability dimension is full only where every pair agrees.

At full, relative $c=0$ and the turning rate is 0 (section 2): nothing more can happen there. The only move left is out, into space. That is collapse: a full place in the probability dimension releasing into the spatial dimension. No mechanism is added.

Collapse is relative: a thing is collapsed relative to what has responded to it, and still undefined relative to everything else. Responding to one possibility of where a mass is IS being tied to that possibility, so gravitating and collapsing are one event.

### 12.6 The equivalence principle for matching

**[IN]**

All arrangements that match everything defined for an observer are equivalent for that observer. Nothing inside that set tells them apart.

- **Chance:** Share of the set.
- **Collapse:** The set narrowing.
- **Paths:** Summed within the set.

It has the same form as two statements already in the model: only turns between points are real (P6), and the count holds forevery observer (3.1). What nothing distinguishes is one thing. The chance rule is relative: the arrangements spread out from the observer's own point, as the gravity count is centered on the observer. Change the observer and the spread re-centers on the new point.

Every arrangement is infinite. Amplitudes are relative sizes of infinite sets, and what counts as one unit at a level is the smallest infinite set at that level. The finite counts in this file are counts of such units, not of arrangements.

The matches that are not defined for the observer still exist and are larger than the defined ones. They are the possible - used of 12.1: entanglement.

### 12.7 Any quantum property

**[OUT]**

A property that can be shown to be quantum is: (a) a dimension with places; (b) whose places shift into its probability dimension and are undefined there, while other axes stay defined; (c) with a number of distinct probability places that follows from the places it had (a sign 2, a color 3, a family 3, place $s/\ell_{\mathrm{own}}$); (d) where all matching paths to a point add (12.6); (e) and collapse is a full place there (12.5).

Electric charge is never seen undefined because no turn changes a block's used count (5.2): it is a summed axis nothing can move.

### 12.8 A horizon is collapse run the other way; the two observers

**[OUT]**

Collapse: a full place in the probability dimension releases into space.

A horizon: a full sphere in space releases into the probability dimension. That is its radiation (14.1 gives the amounts). The edge is exactly full at every size and stays full as it shrinks.

The observer held outside (Bob). The edge is full in SPACE only. What fell in is defined in place, at the edge. Its other axes stay undefined, their places in their own probability dimensions (12.1), tied to the edge's count. Each unit that leaves is tied to the hole's defined loss. There is no partner "inside" for it to be tied to as well, so the puzzle of one tie too many does not arise, and nothing is copied or lost.

The observer who falls (Alice). Her count is centered on herself (3.1), and her space is flat the whole way; nothing is full for her and she meets nothing at the edge.

Both accounts hold, each relative to its own center (12.6). They never conflict because no record can be carried from one to the other and compared.

When the hole ends is undefined relative to an outside observer, as it should be: each patch has its own possible times of release (14.1).

Radiation comes from within, not only from the edge. The count is relative to each patch, so every patch releases; the whole hole is not what releases. What a patch sends is changed on the way out by the filling along the way: its rate and its energy are each multiplied by the clock factor (13.1), and its light is delayed. So the deeper the patch, the weaker, rarer and LATER its radiation arrives: the center radiates in the outside observer's future.

- **Ball of even density, patch at the center:** Power seen far away relative to power sent is $0.31$ at surface filling $0.5$, $0.03$ at $0.8$, and $0.0004$ at $0.88$. Light takes 1.8, 5.1, and 21 times the flat-space time to get out, and without limit at $8/9$, while the surface still sends at a third of its own rate.
- **Outside an edge:** The delay is

  $$
  \text{delay}=\frac{\text{edge radius}}{c}\ln\left(\frac{1}{\text{distance from the edge}}\right).
  $$

- **Deepest patch:** The count puts a floor at one Planck length from the edge. The delay is therefore finite:

  $$
  \text{delay}=\frac{\text{edge radius}}{c}\ln\left(\frac{4\,\mathrm{places}}{\pi}\right).
  $$

  $4.6\times10^{-22}\,\mathrm{s}$ for $10^{12}\,\mathrm{kg}$, 1.8 ms for one solar mass, and 2.4 hours for 4.3 million solar masses.

Not derived: how much a patch at depth sends in the first place.

### 12.9 Motion and heat move places into the probability dimension

**[OUT]**

This is the consequence of 12.19: two observers resolve one place per own tick each, so the difference between them is an angle between space and the probability dimension.

From 3.5 and 13.3: relative to an observer, a thing moving at $v$ has the share $v^2/c^2=\sin^2(A/2)$ of its places in the probability dimension and the rest in space.

At rest it is wholly spatial; light, at $180^\circ$, is wholly in the probability dimension of space, which is 12.2 again from the other side. Both ends are full in one dimension and empty in the other.

The two ends. It is acceleration, the change of speed, that moves places between the spatial and the probability dimension (12.12); a steady speed is a fixed angle. So the angle has two ends:

| Angle | Interpretation |
| --- | --- |
| $0^\circ$ | At rest relative to the observer: 0% probabilistic, wholly spatial. Spatial full (a black hole in that dimension), probability empty. |
| $180^\circ$ | Greatest tilt, at $c$: all of the spatial has become probability. Spatial empty, probability full (a black hole in that dimension). |

Being 100% spatial is a black hole in that dimension; being 100% probability is a black hole in that one. Between them the two shares always sum to one.

The greatest rate of tilting. A pushed observer has a full edge at $c^2/\mathrm{acceleration}$ behind them [known]. Taking the limit as that edge reaching the object's own length [a reading, not derived]: greatest acceleration = $c^2/\ell_{\mathrm{own}}$, $2.3\times10^{29}$ $\mathrm{m/s^2}$ for an electron, $4.3\times10^{32}$ for a proton, and $4.9\times10^{51}$ for anything at all (edge at one place's diameter). For an electron it is the field at which pairs appear, $1.3\times10^{18}$ V/m [known].

The uncertainty principle is this same angle. The part of a thing in the probability dimension is its wave (13.5). A definite angle is one wavelength and has no place; a definite place needs many angles. Place and angle are two axes that cannot both be defined (12.1), and the smallest product of the two undefined amounts is half a shell:

$$
n\tan\left(\frac A2\right)\geq\frac12,
\qquad p=mc\tan\left(\frac A2\right).
$$

Here, $n$ is the number of places occupied (12.4), and $p$ is momentum.

| Places occupied | Angle | Probabilistic share |
| --- | ---: | ---: |
| 137 | $0.42^\circ$ | |
| 1 | $53^\circ$ | 20% |
| Half a place | $90^\circ$ | 50% |
| Squeezed to a point | $180^\circ$ | |

So squeezing a thing in place is what tilts it into the probability dimension, and at a point it is wholly there. Inside a single place the trade is exact (13.3): certainty of the filling is $|\cos A|$ and sharpness of the phase is $\sin A$, their squares summing to one. At either end, 0 or $180^\circ$, the filling is certain and there is no phase at all, which is why both ends are black holes. [The many-place form is the known principle rewritten in n and A, as 14.3 says; the one-place trade is derived.]

An electron in an atom: the bound gives a speed of $c/274$; its actual speed is $c/137$. Heat is the same shift without a direction: the share is about $3kT/(mc^2)$ while small (14.2).

Between two observers whose tick counts differ (13.1), each tick of one spans several of the other; what the other is doing within it is undefined relative to the first, and resolves when they meet. Both resolve one place per own tick.

### 12.10 Where this differs from general relativity as usually applied

**[NEW]**

- Light, or anything else, has no pull while undefined in place.

- Two masses, each in two places, become entangled through gravity alone.

- Space evenly filled with free light has no outside for a change to spread into, so free light would not count toward expansion after its release. Reasoned, not yet run against the measurements; this is the first place the section could fail.

### 12.11 Temperature is a shift into the probability dimension

**[OUT]**

Heat is the angle of 12.9 without a direction. The higher the temperature, the larger the share of a thing's places in the probability dimension, and the more spread out it is relative to the observer.

| Heat per particle / rest energy | Mean share in the probability dimension |
| ---: | ---: |
| 0.001 | 0.3% |
| 0.01 | 2.9% |
| 0.1 | 24% |
| 1 | 83% |
| 10 | 99.6% |

($3\times\text{heat}/\text{rest energy}$ while small; the spread of speeds is from 14.2.)

Mostly probabilistic once heat reaches rest energy: $5.9\times10^{9}$ K for an electron, $1.1\times10^{13}$ K for a proton, the known temperatures at which pairs are made freely.

Two lengths: the spread relative to the observer, $\sin(A/2)$ places per tick since the last collapse, grows with heat; the wavelength, $\frac{\ell_{\mathrm{own}}}{\tan(A/2)}$, shortens (13.5).

A push and a temperature are the same shift: an object pushed at its greatest rate (12.9) feels heat of $\text{rest energy}/(2\pi)$ [known link], a share of 34%.

The greatest heat is maximally probabilistic. The ceiling comes from the count: the heat of a grid of one place, from $4\pi r\times\mathrm{heat}=1$ (14.1) with $r=L_{\mathrm P}/\sqrt\pi$:

$$
T_{\max}=\frac{T_{\mathrm P}}{4\sqrt\pi}
=0.141\,T_{\mathrm P}
=2.0\times10^{31}\,\mathrm K.
$$

Here, $T_{\mathrm P}$ is the Planck temperature.

The route through the greatest acceleration gives the same value once the edge is put at the one-place diameter. At that heat everything is at $180^\circ$: nothing spatial, the probability dimension full, so it must release into space: collapse (12.5) of everything at once. This is the big bang, the empty end of the spatial dimension. A hole's last place leaves from the same state.

Heat death rolling over. The coldest is the heat of the largest grid:

$$
T_{\min}=1.1\times10^{-30}\,\mathrm K,\qquad
\frac{T_{\max}}{T_{\min}}=\sqrt{\text{places of the largest grid}}=1.8\times10^{61}.
$$

At both ends, relative to any observer, everything is probabilistic and space is empty: at heat death everything else has passed the edge. With everything at $180^\circ$ nothing ticks or has a size, so nothing distinguishes the largest grid from one place, and by 12.6 they are one state. Time is full there and can only release (12.19). So once heat reaches its greatest or its coldest, it flips, and heat is a closed loop:

**Greatest heat → Release into space → Cooling** (where everything that persists lives) **→ Coldest → Flip → Greatest heat**

In ordinary terms the two ends are opposite; what matches is the share. The flip is the statement that they are the two ends of one dimension (12.13).

Inputs to the two numbers: the count of 3.1 for one place and for the largest grid, and the heat rule of 14.1 **[IN+]**. The largest grid's size is measured (section 6).

### 12.12 The microwave background: our angle, and the tilt

It is the CHANGE of speed that moves places; a steady speed is a fixed angle and moves nothing (12.9). So an observer's angle against the background is the sum of every change in their speed since they were at rest with it: the history of relative motion, summed. **[OUT]**

The angle seen in the background is how much our speed shifts the whole structure, relative to us, into the probability dimension: a share of $\sin^2(A/2)=1.52\times10^{-6}$.

- Our speed against it: 369.82 km/s.
- Angle: $0.1414^\circ$.

$$
\sin\left(\frac A2\right)=0.001234=\frac{3.36208\,\mathrm{mK}}{2.7255\,\mathrm K}.
$$

This is the warm-to-cool difference across the sky divided by its base.

This is the measured speed in the model's variable; our speed is deduced from that difference, so it is a rewriting and not a test.

That angle is then smeared as temperature (12.11): the background's heat is the degree to which it is shifted into the probability dimension relative to us.

The tilt (measured: $1-0.965=0.035$) is the same in every direction, so it is not our own motion. A change of speed that is the same in every direction is the expansion changing its rate. The model's account: the tilt is the share shifted into the probability dimension per step by the change in the expansion's speed. A steady expansion gives no tilt. **[IN]**

NOT YET COMPUTED: no number comes out of this file for the tilt. The earlier cascade figure (0.9693) used a different method and is not part of this model.

### 12.13 Full and empty in a probability dimension are one object

**[OUT]**

From section 2, with nothing added:

- Removing from a full shell, step by step, has the same amplitudes as adding to an empty one ($N=6$: 1, 1.667, 2, 2, 1.667, 1 both ways).
- Remove-add difference: $1-2f$, which is $+1$ at empty, $0$ at half full, and $-1$ at full.

So in probability space a black hole and a white hole are the same object read from the two ends, and the half-full point is where the reading changes over.

One full place linked to one empty place cannot empty at once: its rate starts at zero, is greatest at half full, and is zero again when empty; it then refills, and repeats.

A full shell of many places emptying: a quiet wait, then a flash (brightest rate about $N/5$), with the first step always at the rate of a single place.

### 12.14 The three levels

**[OUT]**

1. **Level 1:** Each of a dimension's $N$ places has its own probability of being one of the $n$ used.
2. **Level 2:** Those probabilities sum to $n$. A turn never changes how many are used (P6), so the sum is fixed.
3. **Level 3:** Level 2 has a probability dimension of its own, one place per arrangement; its sum is the total chance, exactly 1 at every level above.

In the summed dimension a white hole cannot spread or radiate, because the sum is fixed.

It can only push certainty onto the places that remain: emptying k places raises the rest, and when $N-n$ are emptied every remaining place is certain, which is full (relative $c=0$, turning rate 0, one arrangement left).

| Dimension | Places | Used | White holes that force certainty |
| --- | ---: | ---: | ---: |
| Weak pair | 2 | 1 | 1 |
| Color | 3 | 1 | 2 |
| Higgs dimension | 4 | 3 | 1 |
| Matter place | 1 | 1 | 0 |

This is collapse (12.5) seen from the summed level: emptying the other landing places makes the one left certain. Level 3 is full only when one arrangement is left, and it can never be empty.

### 12.15 One axis within a summed dimension

**[OUT]**

One place followed in time while the sum stays fixed, with $F=n/N$:

| Starting state | Extreme reached |
| --- | --- |
| Empty | $4F(1-F)$ (fullest) |
| Full | $(1-2F)^2$ (emptiest) |

$$
\text{period}=\frac{2\pi}{N}.
$$

The period was found after running, not predicted; it is exact in every case.

So a white hole on one axis refills and empties again, forever, and reaches full only at $F=1/2$. In the Higgs dimension ($F=3/4$) it reaches 3/4 and never full.

### 12.16 A phase dimension: the white hole depends on the axis read along

**[OUT]**

A white hole on one axis, read along an axis turned by an angle A, shows filling $\sin^2(A/2)$. At $180^\circ$ it IS the black hole, with certainty. Turning the phasing carries one smoothly into the other; this is the angle of 13.3 and of 12.9.

A full turn returns a two-place shell (a sign) as its opposite, and a three-place shell as itself. The phase angle itself is sharpest at half full; a white hole and a black hole have NO phase angle and sit at every angle at once.

Phasings among more directions (n directions make $n/2$ circles):

| Number of directions | White hole reaches the black hole? |
| --- | --- |
| 2 | No |
| 3 | Yes |
| 4 | Yes |
| 5 | Yes |
| 6 | No |
| 7 | Yes |
| 8 | Yes |
| 9 | Yes |
| 10 | No |
| 12 | Yes |
| 14 | No |
| 16 | Yes |

Odd n always does. Even n does when the number of circles is even. Turning one half only gives a black hole in one half and a white hole in the other, in one dimension.

### 12.17 Where a swinging dimension meets another

**[OUT]**

Two dimensions sharing room, A swinging between its white hole and black hole:

- **B fixed at share fB** — A swings 0 to $1-f_B$ and never reaches its own black hole; the top of its swing is the INTERSECTION's

- **both swinging** — the intersection swings fully, faster than either (rates add as squares); neither part reaches full

- **direct turning $A\leftrightarrow B$** — the intersection stays full throughout while inside it a black hole in A gives way to a white hole in A and a black hole in B, and back

- **separate rooms** — both full together only when the two rates are in a ratio of two odd numbers; both empty together again whenever the ratio is of whole numbers

Phases between the two (three equal links):

- **lined up or opposite** — the routes partly cancel; neither part nor the intersection ever becomes a black hole (fullest 0.889)

- **a quarter turn apart** — nothing cancels; the whole content goes round, empty to one full to the other full to empty; the sign of the phase sets the direction

Holes meeting (two shells joined by a turn):

- two black holes, or two white holes: nothing crosses either way. They do not

- cancel; they do nothing.

- black hole meets white hole: one way only, starting at the rate of a single place

For two partly filled shells, the net flow is

$$
\mathrm{flow}=2N\sqrt{f_1(1-f_1)f_2(1-f_2)}\sin(\Delta\phi),
$$

to four decimal places, where $\Delta\phi$ is their phase difference. There is no flow when lined up or opposite, and the most flow occurs at a quarter turn. With a black hole or a white hole on either side, the flow is zero at every phase.

Together: a black hole can leak into a white hole, but that first step is a chance event with no phase. Only once both are partly filled does a phase appear and steer the flow. Phase effects, including canceling, exist only between partly filled dimensions.

### 12.18 The proton and the photon, opposite ways round

**[OUT]**

The proton's color. Each quark's own color is undefined, 1/3 each; the count of each color over the three quarks is exactly 1 with no spread, and none of the 8 strong turns acting on all three changes it. The parts are undefined and the summed axis is full and cannot move: certainty held at the summed level (12.14).

The photon. Its shell has no limit on places, so its filling is always zero: adding gets easier, there is no black hole end, and its phase sharpens without limit as more is held. Its only full end comes from space (3.1), not from its own shell.

So the proton is bounded and certain in the sum, the photon unbounded and never full: the same rules read from opposite ends. A filter turned by an angle gives the known $\cos^2$ rule from the two hands as a two-place shell; two crossed settings are one reader's white hole and the other's black hole. Two units meeting an even turn: matter leaves one in each, carriers always leave together.

### 12.19 Time: each shell is a tick

**[OUT]**

Each temporal shell is a tick. A full temporal shell across one full spatial grid is one tick of that grid, and in its own ticks every full grid is the same (14.1).

The size of a tick, as a share, is 1 / (the temporal shells still to come at that point), a total that runs to the end of the universe at that spot.

- **relative to the dimension** — that total is held and defined

- **relative to an observer** — it is undefined: the places are in the probability dimension. So a universal tick, for the observer, is a probability smear: one shell of the remaining shells, spread by amplitude over the totals that fit

- (run: early, the share is 3% wide; with 0.5% of the count left, a factor of 13)

The RATIO between two observers has no spread: the undefined total cancels, leaving the count-only relation of 13.1.

The end is fixed across all points, each adjusted for its own ticks. This is true by definition, not assumed: every point is relative to its own temporal potential, and its ratio is fixed by its own possible - used. Every point terminates at a full temporal shell. That two observers recover the same universal count is the consequence measurement tests.

So there is no local smear per tick. A temporal smear seen by an observer is a measure of c at the points looked at, relative to the observer:

$$
\frac{\text{spread in tick rate}}{\text{tick rate}}=\frac12\frac{\text{spread in filling}}{1-f}.
$$

It is relative: one tick at a point is $1/(\text{its clock factor})$ ticks far away. At the last place before a hole's edge that is $2\,\text{edge radius}/L_{\mathrm P}$ ($4\times10^{38}$ at one solar mass), and the window is $2\,\text{edge radius}/c$, the hole's own light-crossing time.

Between two observers, when k of one's ticks pass per tick of the other, nothing on the second's side separates those k ticks. By 12.6 they are one matching set: what the first did across them is undefined relative to the second, not merely unknown. A change of relative tick is itself a source of undefinedness, with nothing added.

- ticks of the one who stays per tick of the traveler: 2 at $0.866c$, 3 at $0.943c$,

- **7.1** — at $0.99c$ (at $0.99c$: 14.1 arriving while approaching, 0.07 while receding)

One cloud. When a traveler leaves near c and the other stays on Earth, many of the stayer's ticks pass for each of the traveler's, so the stayer is undefined and probabilistic, smeared, relative to the traveler. From the moment of leaving the entire Earth is in superposition relative to the traveler: all matching histories entangled (12.6), with the possible futures from that moment setting the amplitudes.

The return collapses it into one outcome, one of those possible from the state at leaving.

It is the SAME smear on both sides. The stayer's own future, from the stayer's position, is also a probability cloud; the traveler's smear of the Earth is that cloud and not a second one. It would be wrong to say that relative to the stayer the Earth was never smeared. Both resolve one shell per LOCAL tick, the same number of local ticks each; the difference between their counts is relative, and neither holds a backlog.

What this means: since both resolve at the same number of local ticks and only the difference is relative, the difference cannot sit in either one's own time. It sits in how much of the other is in space relative to you. Motion pushes an object, relative to you, from the spatial dimension into the probability dimension, and the angle in the multidimensional structure is set by the speed (12.9):

$$
\begin{aligned}
\text{share in the probability dimension}&=\sin^2\left(\frac A2\right)=\frac{v^2}{c^2},\\
\text{share in space}&=\cos^2\left(\frac A2\right).
\end{aligned}
$$

$0.5c$ is $60^\circ$, $0.866c$ is $120^\circ$, and $c$ is $180^\circ$.

The higher the angle, the more the object exists in the probability dimension.

The angle is in the multidimensional structure, between the spatial dimension and its probability dimension. It is not a direction in space and not an angle between two paths.

Light from Earth absorbed on the way is a collapse (12.2), so for a traveler who is not sealed off the resolving runs along the trip.

Time as a dimension: used = ticks elapsed, possible = the fixed total. Its relative c applies to every rate at once and so cannot be seen from inside. At the end it is full and can only release.

The only alternative to a fixed end would be a point that never terminates temporally.

That is not a separate case: a dimension that reaches full has no move left inside itself (12.5), and full and empty are one object read from the two ends (12.13). So a point that does not stop there flips: the full end is read as the empty end and the count runs again. Either way every point reaches a full temporal shell. Nothing in this section is conditional on which.

### 12.20 The spread of speeds at a given heat is the smear

**[OUT]**

Collisions are changes of speed nothing has kept, so every arrangement that fits the total is one matching set (12.6), and the spread of speeds is the smear of 12.19. No rule is borrowed for it. Counting arrangements alone, with heat from the count (14.1), gives the usual weighting $e^{-\mathrm{energy}/\mathrm{heat}}$ to six figures; states counted as whole wavelengths fitting a region (12.4) reproduce the table of 12.11.

Matter at no heat, one per state: packing alone forces an angle (44% probabilistic at a white dwarf's density).

### 12.21 Space is one dimension with a turn: fewer things assumed

**[OUT]**

Space is ONE dimension, the distance from the observer, with a turn into an imaginary:

$$
d=r+ia\cos\theta.
$$

The outward part is real; the turn (spin) part is imaginary. Here, $\theta$ is the angle.

ONE rule, stated before it was tested: each part of the distance gets empty space's factor $1-\mathrm{part}^2/R^2$, and the circle closes where it is smooth on its axis. Mass fills by the real part of $2M/d$; charge takes away $Q^2/\lvert d\rvert^2$. This is the reading already used in 3.6; here it is the set-up and not a reading.

Tested against the gravity equations at every point and any latitude, with mass, spin, charge and empty space together:

- **the one-distance rule** — miss $3\times10^{-14}$: satisfied exactly

- the five other combinations of the miss 0.20 to 1.3 separate choices

- with charge: total curvature 1.0000000000 of the wanted value; what remains is the charge's field, principal values -1, -1, +1, +1 to six digits

- controls fail: outward part only +0.79 and +0.60 in place of +1; spin part taken as real -0.09 and +1.30

The smoothness condition gives the circle's closing after $\frac{2\pi}{1+a^2/R^2}$ with no separate choice.

What it saves. Treating space as three separate directions, each step of the build needed choices that one distance with a turn does not:

| Step | Three directions | One distance + turn |
| --- | ---: | ---: |
| Mass, charge, spin, empty space | 2 | 0 |
| + Speed (orbits, circumference) | 4 | 0 |
| + Heat (energy, spin, charge of a hole) | 36 | 18 |
| + Latitude | 6 | 0 |
| Dimensions in the sequence | 12 | 10 |

Spin (the imaginary part of the distance) and latitude (the place on the circle) stop being separate dimensions. Thirty choices fewer, and two dimensions fewer. The measured inputs of section 6 are unchanged; what shrinks is what has to be chosen.

Counting states the same way: a complex turn (the two angles of a two-place phase dimension, 12.16) converges on the count three directions give (3% off at the largest region run), where a plain real circle gives two-thirds of it. The count possible = $\pi r^2$ of 3.1 is the disc one observer sees of that sphere.

Where "three dimensions" comes from. No fourth dimension is involved; "the fourth" below is the fourth THING seen. If every pair of things had its own separate circle, the angles between them would all be free: 1, 3, 6, 10, 15 for two to six things. In our space they are not: 1, 3, 5, 7, 9. Up to three things nothing distinguishes the two; the first angle that is not free appears with the fourth thing. That shortfall is the whole content of "space has three dimensions".

The turn gives it. The turn is ONE complex turn, a two-place phase dimension (12.16), shared by everything the observer sees, so each thing has two angles on it. For n things that is 2n angles, less 3 for turning the whole (the same view), leaving

$$
2n-3\text{ free angles}:\quad 1,3,5,7,9\quad\text{for }n=2,\ldots,6.
$$

which is exactly the count in our space. A separate circle per pair would give too many; a single real circle would give $n-1$, too few. So three dimensions is not a further assumption: it is one distance with one complex turn. What is assumed is only that the turn is one two-place phase dimension shared by all things seen.

Open: whether the turn is one of the six signs.

### 12.22 The point, mass and light

**[OUT]**

The point. A point is the vertex between all other points, where things intersect and collapse. Distance is zero in all directions for what hits it, by definition. It is not zero relative to everything, only to what intersects and collapses at it. There $\mathrm{possible}=0$ and $\mathrm{used}=0$: a hole by having no capacity, where full and empty are one statement.

Mass is a black hole in its dimension, across a SINGLE dimension. The count of 3.1 at a mass's own length gives $\mathrm{used}=2\pi$ (13.6): one unit, closed in a loop. Light is one unit open along space. Three kinds of hole:

- **a mass** — one dimension, at its own length

- **an ordinary hole** — the disc, at the edge radius

- **the point** — no capacity

Light. Moving at c, which is possible - used relative to it, light has every spatial shell in the probability dimension (12.9). So no spatial shells lie between where it leaves and where it collapses: one vertex, for the light. Matter keeps $\cos(A/2)$ of its path's shells (13.5).

Core 1.2 said light is "full in space"; 12.2 says light in transit fills no spatial place. These are one statement: light was known to be in the spatial dimension, and the deeper connection is that it is wholly in the probability dimension OF SPACE.

Traveling at c. A thing moving toward c converts its spatial shells into probability; at c it is 100% probabilistic and collapses only where it intersects something. Its possible hits are therefore FINITE: all possible hits across all time, in probability space, each hit a shell, one used at collapse. For light, c is possible - used over hits. This removes two puzzles: what would be experienced at c (nothing lies between; leaving and hitting are one vertex), and being everywhere at once (a finite list).

Light slows where there are things to hit; read as a used share $1-(\mathrm{speed}/c)^2$: air 0.06%, water 44%, glass 56%, diamond 83% [a rewriting of known optics; figures from memory].

### 12.23 Energy is the shells

**[OUT]**

Energy does not go into shells. It IS the shells: $E=\frac{\mathrm{used}}{2\pi}\frac{\hbar c}{r}$ (13.6). One unit at its own size gives $E=\hbar c/\bar\lambda$ for light and $E=mc^2$ for a mass. Conservation of energy is P6: a turn never changes how many are used.

Energy is relative to the size at which the shells are counted: one unit is worth about a Planck energy on a grid of one place, 0.2 GeV at a proton's size, $1.9\times10^{-52}$ J at the edge of empty space.

The greatest energy. The most energy anything can have relative to an observer is the full largest grid, $Rc^4/(2G)$, about $1\times10^{70}$ J. Reaching c takes all of it: a shell of energy is total - used, and the energy needed to push a mass to c is the maximum energy of the universe, not an unlimited amount. Nothing in the model is unlimited.

Largest clock ratio before a thing holds the whole total **[NEW]**:

| Object | Largest clock ratio |
| --- | ---: |
| Electron | $1.2\times10^{83}$ |
| Proton | $6.6\times10^{79}$ |
| One kilogram | $1.1\times10^{53}$ |

The total is exactly a full grid. So the density is the critical one and space is flat on the large scale: the "IF" of 13.7 is forced. Measured: $0.001\pm0.002$ from flat. Standard theory leaves this open and adds an early phase to explain it. **[NEW]**

This also says why there is the amount of energy there is: everything about the largest grid follows from its count of places, N (about $3\times10^{122}$):

| Quantity | Expression |
| --- | --- |
| Radius | $\sqrt{N/\pi}$ Planck lengths |
| Energy | $\frac12\sqrt{N/\pi}$ Planck energies |
| Span of heat | $\sqrt N$ (12.11) |
| Tick | About $N^{3/2}$ (14.1) |

The count $N$ is itself measured (it is the $\Lambda$ of section 6).

### 12.24 The whole as one dimension

**[OUT]**

The larger spatial dimension is all of space minus used space. A tick here is a full grid of shells; the size of the universe is the number of grids; and each grid's size changes relatively:

$$
\text{grid size}=\text{full size}\times\sqrt{\frac{\mathrm{total}-\mathrm{used}}{\mathrm{total}}}.
$$

More space increases the total. Used is the occupied spatial shells: mass, and free energy that has collapsed. Both can fluctuate. For the grid itself f is the matter share, and with a fixed count of things in a growing volume $f/(1-f)$ falls as $1/\mathrm{scale}^3$ (13.7), the known history of expansion. Today used is 0.315 and the grid is 0.83 of full: the edge radius and the expansion distance differ by $\sqrt{1-\text{used share}}$.

Defined and undefined energy. The energy that is not undefined is the used side. Energy moving into probability moves from a spatial shell to a probabilistic shell and takes its energy with it; the total size of space is the other side. As the universe expands there is more total space, and relative to an observer everything past the expansion distance is at $180^\circ$, so energy moves from spatial to probabilistic and less sits in the spatial dimension RELATIVELY. This is the base grid, stacked across dimensions.

So what is called dark energy is energy that is undefined relative to the observer, not a property of emptiness. Counted on the largest grid one shell is worth $\hbar c/R$, and the mismatch of about $1\times10^{122}$ between that and the usual estimate is N.

Matter and the undefined side are comparable today because they are two parts of one total.

Light's energy as space expands goes nowhere: it is the same shell on a larger grid, which is the same as having moved to the undefined side. Matter thins with volume; light thins once more because its shell is open and its wavelength grows with the grid.

To check, not yet checked: an even sea of free light is on the undefined side and counts toward the 68.5%, not the 31.5% (12.10).

## 13. What follows further from the rules

*Added in this file; nothing new is assumed.*

Each entry uses only sections 2 to 4. Each has a check in section 15 that runs.

Where an entry restates a known result, it says so: that shows consistency, not evidence.

### 13.1 Ticks

A tick is one temporal place. From P3, for an observer in a dimension with possible P and used U:

$$
\begin{aligned}
\text{ticks counted}&=\text{universal ticks}\times\sqrt{\frac{P-U}{P}},\\
k&=\frac{1}{\sqrt{(P-U)/P}}.
\end{aligned}
$$

There is one factor for each dimension; $k$ is universal ticks per own tick.

The universal tick is the tick where nothing is used; it is the whole of the c that P4 shares out. Two observers A and B counting the same stretch therefore satisfy

$$
(\mathrm{ticks}_A)^2\frac{P_A}{P_A-U_A}
=(\mathrm{ticks}_B)^2\frac{P_B}{P_B-U_B}.
$$

**[OUT]**

which involves counts only. A tick's absolute size never enters a comparison; only ratios do. For filling and sideways motion together the product of the two factors equals the core's adding rule (3.5). k is a whole number at f = $1-1/k^2$ (3/4, 8/9, ...). Nothing requires k to be whole.

### 13.2 Free fall

Own ticks along a path = the sum of the factor in 13.1 over the universal ticks on it.

Between two fixed events, the path that collects the MOST own ticks is the path of a freely falling body. No force is added: rising uses less filling, moving uses more of the motion share, and the fall is the best trade. **[OUT]**

This is the known statement that free fall makes a body's own time greatest; it follows from (5). Checked here for weak filling and slow motion.

### 13.3 Filling as an angle

Define the angle A of a place by $f=\sin^2(A/2)$. Then from section 2:

$$
\begin{aligned}
1-2f&=\cos A &&\text{(remove-add difference)}\\
2\sqrt{f(1-f)}&=\sin A &&\text{(turning rate)}\\
\cos^2 A+\sin^2 A&=1.
\end{aligned}
$$

The first line measures how certain the filling is; the second measures how sharp the phase is. **[OUT]**

At $A=0$ and $A=180^\circ$ the filling is certain and there is no phase; at $90^\circ$ the phase is sharpest and the filling is undecided. Certainty of filling and sharpness of phase trade against each other exactly.

For motion (3.5) the share spent in space is $v^{2}$/$c^{2}$, so

$$
\frac vc=\sin\left(\frac A2\right),\qquad\text{clock rate}=\cos\left(\frac A2\right).
$$

Light is $A=180^\circ$.

The same angle describes filling by a mass: a horizon is $A=180^\circ$.

### 13.4 Circling

For matter circling a mass at filling f, held observers there measure a motion share of $\frac{f/2}{1-f}$. One factor per dimension:

$$
(1-f)(1-\text{motion share})=1-\frac{3f}{2}.
$$

**[OUT]**

This is the core's $1-f-v^2/c^2$ (3.5). It reaches zero at $f=2/3$, the core's value for where light circles (3.4): there the two dimensions together leave no room though neither is full alone. A sharp line from circling gas arrives lower by the square root of this factor, seen face-on. [Known result.]

### 13.5 The wave of a moving mass; shells along a path

A mass's loop (section 4) turns once per own tick. For an observer it moves past, those ticks are not simultaneous across space, so the loop's phase varies with position:

$$
\bar\lambda=\ell_{\mathrm{own}}\frac{\sqrt{1-v^2/c^2}}{v/c},\qquad
\ell_{\mathrm{own}}=\frac{\hbar}{mc}.
$$

This is the known wavelength of moving matter. **[OUT]**

Lengths along the motion keep the share $\sqrt{1-v^2/c^2}=\cos(A/2)$ relative to the mover: all of them at rest, none at c. For light no spatial places and no ticks lie between where it leaves and where it arrives.

### 13.6 Energy is the count

Turning 3.1 round:

$$
E=\frac{\mathrm{used}}{2\pi}\frac{\hbar c}{r}.
$$

**[OUT]**

One unit of count ($2\pi$) at radius r is worth $\hbar c/r$. So:

| Case | Count or energy |
| --- | --- |
| A mass at its own length $\hbar/(mc)$ | $\mathrm{used}=2\pi$ (one unit); $E=mc^2$ |
| Light at its own reduced wavelength | $\mathrm{used}=2\pi$ (one unit); $E=\hbar c/\bar\lambda$ |
| A full sphere ($\mathrm{used}=\mathrm{possible}$) | $E=rc^4/(2G)$ |
| Possible on a full edge | Area divided by four Planck areas |

The last is the known entropy of a horizon (section 9). The energy a region of radius r can hold is limited by the third line; nothing in the model is unlimited.

### 13.7 The largest sphere, when space is flat

Apply 3.1 at the expansion distance $r=c/(\text{expansion rate})$, with equation (5):

$$
\text{matter's filling}+\text{empty space's own filling}=1
$$

exactly, **if space is flat**.

$$
\text{expansion distance}=R\sqrt{1-\text{matter's filling}},
$$

where $R$ is from 3.1.

$$
\frac{f}{1-f}\propto\frac{1}{\mathrm{scale}^3}
$$

for matter's filling $f$. **[OUT]**

With curvature the sum is not 1. Flatness is measured (section 6 takes L from experiment); it is NOT derived here. See 15.2 and the speculative file for the claim that it is forced.

### 13.8 A ball of even density

From 3.4 with pressure, the clock at the center runs at $\frac{3\sqrt{1-f_s}-1}{2}$ for $\text{surface filling }f_s$: 0.56066 at $f_s=0.5$ (a core check) and zero at $f_s=8/9$, where the surface counts exactly 3 universal ticks per own tick (13.1). [Known limit.]

## 14. Known results reproduced with one added input each

*Added in this file.*

These are NOT consequences of sections 2 to 7 alone. Each needs the input marked **[IN+]**.

They reproduce established results exactly, so they are reconfirmations in the model's words and not evidence. They stay outside section 7 until the inputs are accepted there.

### 14.1 The heat and release of a full sphere

- **[IN+]** Heat is the change in count per unit of energy:

  $$
  \frac1T=\frac{d(\mathrm{possible})}{dE}.
  $$

- **[IN+]** A full edge sends out heat as an ideal surface, in $g$ kinds of carrier.

| Quantity | Expression | Note |
| --- | --- | --- |
| Heat of a full sphere | $4\pi rT=1$ | $\hbar=c=k=1$; known heat of a hole |
| One kind's outflow divided by $T^4$ | $\pi^2/120$ | From summing a carrier's shell over places |
| Temporal places per spatial place | $1920/g$ | 960 for light alone |
| Whole time | $\frac{1280\pi}{g}\frac{r^3}{c L_{\mathrm P}^2}$ | Known; $640\pi$ for light |
| Whole time in Planck ticks | $\frac{640}{\sqrt\pi}(\text{spatial places})^{3/2}$ | Light alone |
| Fraction of places left at time $t$ | $(1-t)^{2/3}$ | $t$ in units of the whole time; known course |
| Energy held in the count | $T\cdot\mathrm{possible}=\frac{rc^4}{4G}$ | Half the energy that fills it |

The edge stays exactly full at every size.

One patch's own time of release, as a share of the whole: $0.60\pm0.30$. The whole is sharp (spread $1.743/\sqrt{\mathrm{places}}$) while each part is broad.

### 14.2 The spread of speeds at a given heat

**[IN+]** the heat rule of 14.1 only. The matching rule it also needs is 12.6, which is

- part of this file. The reasoning is in 12.20.

With heat defined as in 14.1 and states counted as whole wavelengths that fit a region:

$$
\text{chance of energy }q\propto e^{-q/T}
$$

(to six digits in the run).

For heat $x=kT/(mc^2)$, the mean motion share is $3x$ while small, $0.24$ at $x=0.1$, and $0.83$ at $x=1$.

These are the standard results for a thin gas. Matter holding at most one per state ($N=1$) has a motion share forced by packing alone, with no heat.

### 14.3 The uncertainty relation in the model's variables

**[IN+]** None; this is a **rewriting** of the known relation, not a derivation of it.

With $n=\text{size of a region}/\ell_{\mathrm{own}}$ and the angle of 13.3,

$$
n\tan\left(\frac A2\right)\geq\frac12.
$$

The one-place trade in 13.3 is derived. The step from it to this many-place form is not.

## 15. Checks for sections 12–14, and predictions

### 15.1 Checks

Sections 12–14 run with:

```bash
python3 possibility_relativity_new_checks.py
```

**Reported result: 63 checks, 0 failed** (TEST: 32, MEAS: 2, ARITH: 29; a few seconds).

TEST = computed independently of the statement and could have failed. ARITH = the file's figures are consistent.

- **12.1** — $1-2f=\frac{\mathrm{undefined}-\mathrm{defined}}{\mathrm{possible}}$

- **12.2** — a unit in transit sums to one; emptying the rest makes one place certain

- **12.3** — one visible unit leaving the Sun lowers its filling by about $1\times10^{-71}$

- **12.4** — 137.036 places for an electron in an atom; the edge of a spread at $2s^2/L$

- **12.5** — chance = sum over pairs of cos(phase difference) / $N^{2}$ on 500 random paths; full only when every pair agrees; at full, c and the turning rate are 0

- **12.7** — six orderings of three colors

- **12.8** — the deepest patch's delay, 1.75 ms at one solar mass; the center's power 0.314

- **12.9** — the two shares sum to 1; greatest acceleration for an electron, a proton and anything; the table for $n\tan(A/2)=1/2$ and the speed $c/274$

- **12.11** — the table of shares at five heats, computed here; $5.9\times10^{9}$ K and $1.1\times10^{13}$ K; 34%; greatest heat, coldest, and their ratio

- **12.12** — our angle $0.1414^\circ$; $\sin(A/2)=0.001234$ = the sky's difference / base

- **12.13** — emptying a full shell = filling an empty one; the single-place rate

- **12.14** — emptying k places raises the rest to $n/(N-k)$, from arrangements; level 3

- **12.15** — fullest $4F(1-F)$, emptiest $(1-2F)^2$, period $2\pi/N$, own evolution

- **12.16** — filling $\sin^2(A/2)$ on a turned axis; a full turn gives -1 and +1

- **12.17** — flow = $2\sqrt{f_1(1-f_1)f_2(1-f_2)}\sin(\Delta\phi)$, zero with a full or empty side; both full together only for odd rate ratios

- **12.18** — the proton's color counts; two units at an even turn; the $\cos^2$ rule

- **12.19** — ticks per tick at three speeds; the spread formula; the last place's window

- **12.20** — $e^{-q/\mathrm{heat}}$ from counting arrangements of 4000 units on 400 places

- **12.22** — light's used share in air, water, glass, diamond

- **12.23** — greatest energy, N, the clock ratios; what one unit is worth

- **12.24** — the grid at 0.83 of full; the mismatch of about N

- **13.1** — four observers recover one universal count; satellite +38.5 microseconds a day; product of factors against the core's adding rule

- **13.2** — path with the most own ticks is a fall at g (peak 4.9101 m both); control

- **13.3** — one place at angle A: $\cos A$, $\sin A$, squares sum to 1; angles for $0.5c$, $0.866c$, c

- **13.4** — $(1-f)(1-\mathrm{share})=1-3f/2$; zero at $f=2/3$

- **13.5** — wavelength of a moving loop from its own phase; shells left along a path

- **13.6** — one unit for a mass and for light; full sphere's energy; $\mathrm{possible}=\mathrm{area}/4$

- **13.7** — flat space: filling 1 at the expansion distance; $f/(1-f)\propto1/\mathrm{scale}^3$; control

- **13.8** — center clock 0.56066 and 0

- **14.1** — whole time $640\pi r^3/(cL_{\mathrm P}^2)$; $(1-t)^{2/3}$; half the energy in the count

Entries with no check in that script, and why:

- **12.6, 12.10** — statements of principle and of difference; nothing to compute

- **12.12 tilt** — no number has been computed

- **12.21** — the angle count is checked in the script; the gravity equations are checked by `one_distance.py` and `sequence_one_distance.py` (exact, with controls) and by the core's own check of 3.6; the count of states by `space_one_plus_turn.py` (3% off at the largest region)

- **12.13** — flash, 12.16 the table for 2 to 16 directions, 12.17 the shared-room swings and three-link phases: only by the longer runs listed below

- **14.1** — 1920 / g and the patch figures: only by the longer runs

- **14.2, 14.3** — covered by the checks under 12.20, 12.11 and 12.9

Longer runs behind section 12 (each states its set-up first; all run):

- **12.2** — `whitehole_summed_probability.py`, `whitehole_photon.py`

- **12.4** — `superposition_slots.py` 12.5 `collapse_as_full_shell.py`

- **12.7** — `whitehole_proton.py`, `neutrino_through_matter.py`

- **12.8** — `blackhole_alice_bob.py`, `blackhole_patches.py`, `radiation_from_depth.py`

- **12.9** — `motion_angle.py`, `angle_limits.py`, `tick_smear.py`, `ticks_between.py`

- **12.11** — `temperature_angle.py`, `heat_ends.py`

- **12.12** — `motion_angle.py` (the angle; no tilt number)

- **12.13 `whitehole_probability.py`** — 12.14 `whitehole_summed_probability.py`

- **12.15** — `whitehole_one_axis_probability.py`

- **12.16** — `whitehole_phase.py`, `whitehole_multiphase.py`

- **12.17** — `whitehole_intersection.py`, `whitehole_phases_meet.py`

- **12.18** — `whitehole_proton.py`, `whitehole_photon.py`

- **12.19** — `universal_tick.py`, `tick_smear.py`, `line_smear.py`

- **12.20** — `heat_from_matching.py`, `heat_from_counting.py`

- **12.21** — `one_distance.py`, `sequence_one_distance.py` (the gravity equations, with controls); `space_one_plus_turn.py` (the count of states)

#### Section 14

- **14.1** — `blackhole_time_slots.py`, `blackhole_dump_shape.py`, `blackhole_alice_bob.py`, `blackhole_patches.py`, `blackhole_time_undefined.py`

- **14.2** — `heat_from_matching.py`, `heat_from_counting.py`

- **14.3** — `angle_limits.py`

The core's own 41 checks (section 10) are unchanged, and none of them has free light or anything else undefined in place as a source, so the reading in 12.2 alters none.

What the checks of section 12 show: the counts are consistent. They do not test 12.10; only measurement can.

### 15.2 Predictions

From section 12 (part of this model; listed in 12.10): **[NEW]**

- **P-a** — two masses each in two places become entangled through gravity alone

- **P-b** — whatever is undefined in place has no pull until it collapses. For a source radiating into empty space this gives the same pull as general relativity at every distance and time. It differs for space evenly filled with free light.

From sections 13 and 14: none beyond section 8. They restate general relativity and quantum theory, pass the same tests, and gain no support from them.

- **P-c** — space is flat on the large scale, because the total is exactly a full grid (12.23). Measured curvature share: $0.001\pm0.002$.

- **P-d** — a greatest energy, $Rc^4/(2G)$, about $1\times10^{70}$ J, and a largest clock ratio for each mass (12.23)

- **P-e** — a greatest acceleration $c^2/\ell_{\mathrm{own}}$ (12.9); a greatest heat of 0.141 Planck temperatures and a coldest of $1.1\times10^{-30}$ K, with a flip between them (12.11)

- **P-f** — the tilt of the microwave background comes from the expansion's change of speed (12.12). No number yet.

Resting on a proposal that is NOT in this file (speculative file, part B):

- a galaxy's extra weight = $(1/\alpha)^4$ x its magnetic field's energy

## 16. What this file adds to core 1.2, and what it alters

### Added

12 the probability dimension: defined and undefined; gravity as the spatial places

- occupied; one unit; matter in more than one place; collapse as a full place; the equivalence principle for matching; any quantum property; a horizon as collapse run the other way, with the two observers; motion and heat as a shift into the probability dimension; temperature; the microwave background angle and the tilt; full and empty as one object; the three levels; one axis in a summed dimension; phase dimensions; intersections and phases meeting; the proton and the photon; time as shells, the tick as a smear relative to the observer, the fixed end; the spread of speeds as the smear; space as one dimension with a turn; the point, mass as a black hole across one dimension, light; energy is the shells, the greatest energy, flatness forced; the whole as one dimension, dark energy as undefined energy

13 eight entries that follow from sections 2 to 4 with nothing new assumed 14 three known results reproduced, each with its added input named **[IN+]** 15 63 new checks in their own script; predictions

### Altered in sections 1–11

Six lines, each marked **[2.0]**; all other substantive content is retained.

1 one bullet added: defined and undefined 3.1 E is the energy occupying spatial places relative to the observer 3.3 "present" means defined in place; what is undefined is not in $T_{ab}$ 7 one assumption added: probability dimensions; used = defined 7 three dimensions of space replaced by one dimension with one complex turn:

- 30 fewer choices, 2 fewer dimensions (12.21)

What the alteration changes: nothing in any equation or in any of the 41 checks. It changes what counts as a source, and so adds the two predictions P-a and P-b. It also brings back, in the form of 12.6, the matching rule (R8) that core 1.2 did not use.

Reason: this chain was worked through step by step after core 1.2 and is how the model treats gravity and quantum behavior together: gravity is the spatial places occupied, and probability spreads those places outside space until collapse.

Not moved in: dark matter (both leads), the fits to Standard Model inputs, and the open items. Those are in the speculative file with their status.


