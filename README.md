# Possibility-Relativity
Multi-dimensional framework where every dimension has a limited number of slots. Some are used and the rest are free. How much room is left sets limits like c. Model goes through GR, QFT, and the rest of the standard model.
> Gravity, matter and forces from used and possible states

| Marker | Meaning |
| --- | --- |
| `[IN]` | Assumed |
| `[OUT]` | Follows from what is assumed |
| `[NEW]` | Predicted and not yet observed |

## Contents

- [1. The Model In Brief](#1-the-model-in-brief)
- [2. Rules](#2-rules)
- [3. General Relativity](#3-general-relativity)
- [4. Quantum Field Theory](#4-quantum-field-theory)
- [5. Matter And Forces](#5-matter-and-forces)
- [6. Measured Inputs](#6-measured-inputs)
- [7. What Is Assumed](#7-what-is-assumed)
- [8. Predictions](#8-predictions)
- [9. Related Work](#9-related-work)
- [10. Checks](#10-checks)
- [11. Changes](#11-changes)

## 1. The Model In Brief

Every dimension has a limited number of places. Some are used and the rest are free. How much
room is left sets how fast anything can happen there, as judged from somewhere else. That one
quantity, used against possible, is the working part of the model.

- Gravity. Energy uses places on the surface around it. Less room is left, so lengths
stretch and clocks slow. Asked of every observer, this is Einstein's equation.
- Quantum behavior. Paths that no record tells apart are added with their phases.
- Matter. A particle is a pattern of plus and minus signs across a few hidden dimensions.
- Forces. Only differences in labeling between points are real. Keeping track of them
requires carriers. A carrier moves filling around; it never changes how much is used.
- Mass. A slot that is full in empty space links a pattern's two hands. The turning between
them is the particle's mass.

"Relativity" is meant literally. Everyone measures the same c where they are. What differs
between observers is the relative c: how much room is left there, seen from here.

What the model does: starting from the rules in section 2 and the assumptions listed in
section 7, it arrives at the equations of general relativity, quantum field theory and the
Standard Model. It needs every measured input those theories need, plus one to three more for
a new carrier (section 6). It also adds three more matter particles.

What it does not do: explain the values of those inputs, or describe gravity near the Planck
scale. Where it gives the same equations as existing theories, it passes the same tests, so
those tests support it no more than they support the originals.

## 2. Rules `[IN]`

Numbered P1 to P7. These are NOT the R1 to R8 of core 2.0.1 (section 11 has the map).

**P1**  Paths.      amplitude = sum over paths that no record tells apart of exp(i S / hbar)

```text
            S / hbar is the phase a path collects
```

**P2**  Frequency.  how often an outcome occurs = |amplitude|^2
**P3**  Room.       in each dimension  f = used / possible,  relative c = c sqrt(1 - f)
**P4**  Motion.     everything moves at c, shared among its dimensions
**P5**  Inversion.  at a boundary, a path and the same path with every direction reversed are

```text
            one thing, and are summed
```

**P6**  Labels.     signs are labeled separately at every point; only turns between points are

```text
            real. A turn never changes how many places are used in a dimension.
```

**P7**  Slots.      a slot is the difference between two patterns of opposite hand. It changes

```text
            how many places are used.
```

One place-holder ("shell") with N places, n of them used, f = n/N:

```text
add one:                 a+ |n> = sqrt((n + 1)(1 - f)) |n + 1>
remove-add minus add-remove:   [a, a+] = 1 - 2f                            [OUT]
N without limit (f -> 0):      [a, a+] = 1       carriers and slots
N = 1:                         a a+ + a+ a = 1   matter
```

## 3. General Relativity

### 3.1 The counting rule

For every observer, and every small sphere of radius r around them holding energy E:

```text
possible = pi r^2 / Lp^2                    Lp = Planck length, Lp^2 = hbar G / c^3   [IN]
used     = 2 pi r E / (hbar c)                                                        [IN]
f        = used / possible = 2 G E / (r c^4)                                          [OUT]
```

r is defined by the sphere's area, 4 pi r^2. The outward distance across it is

```text
dl = dr / sqrt(1 - f)                                                                 (1)
```

Empty space has a small filling of its own, f0 = r^2 / R^2.

### 3.2 From counting to Einstein's equation

**Step 1.** Geometry. In space with curvature, a small ball around a freely falling observer

```text
    obeys (1), more and more exactly as r shrinks, with
          f = (r^2 / 6) x (curvature of space)
            = (r^2 / 3) G_ab u^a u^b                                                  (2)
    where G_ab is Einstein's tensor and u is the observer's direction in time.
    The second line is Gauss's relation, curvature of space = 2 G_ab u^a u^b, for the
    space at right angles to u.
```

**Step 2.** Counting. The ball holds E = (4 pi / 3) r^3 T_ab u^a u^b, so

```text
          f = (8 pi G / 3 c^4) r^2 T_ab u^a u^b + r^2 / R^2                           (3)
```

**Step 3.** Set (2) equal to (3). The r^2 cancels. With L = 3 / R^2 and g_ab u^a u^b = -1:

```text
          ( G_ab + L g_ab - (8 pi G / c^4) T_ab ) u^a u^b = 0                         (4)
```

**Step 4.** Every observer. The bracket is symmetric, so it has 10 components. Equation (4)

```text
    holds for every u, and ten different observers are enough to fix all ten. So the
    bracket itself is zero:
```

```text
        G_ab + L g_ab = (8 pi G / c^4) T_ab                                [OUT]      (5)
```

This is Einstein's equation with a cosmological constant. The steps run backward as well,
so the counting rule and Einstein's equation are the same statement in different words.

### 3.3 What carries over

Because (5) is Einstein's equation, every result proved from it holds here too: black holes
with and without spin, light bending, orbits, gravitational waves, expanding universes, and
the theorems about horizons and singularities, each under the assumptions it already needs.
Every measurement that agrees with general relativity agrees with this model.
Two conditions apply:
  - space and time are smooth on the scale used, so r is far larger than the Planck length;
  - T_ab is the full energy, momentum and pressure of everything present.
Where counting single places would matter, the equivalence is not claimed.

### 3.4 The model's reading of a single mass (no spin, seen from far away), f = 2 G M / (r c^2)

```text
clock rate            sqrt(1 - f)
outward light speed   c (1 - f)           one factor from time, one from length
sideways light speed  c sqrt(1 - f)       the factor from time only
pull                  G M / (r^2 sqrt(1 - f)), felt by someone held in place
light circles at      f = 2/3
horizon               f = 1: no room left
```

Inside matter, outward length still follows f. Clocks follow the pull, which includes
pressure:  d(ln rate)/dr = (f/r + 8 pi G p r / c^4) / (2 (1 - f)).

### 3.5 Motion

From P4, a moving mass spends (v/c)^2 of its motion in space and 1 - (v/c)^2 in its own
loop, so its clock runs at sqrt(1 - v^2/c^2). Special relativity is the f = 0 case.
In orbit both drains add:  clock rate = sqrt(1 - f - v^2/c^2)   for sideways motion.
This is not an extra rule. It follows from (5) for the space around a single mass.   `[OUT]`

### 3.6 The model's reading of spin, charge and empty space  (G = c = 1)

The known solution of (5) for a steady spinning, charged mass in empty space reads:

```text
distance      d = r + i a cos(angle)       a = spin per mass; the spin part is imaginary
mass          fills by the real part of 2 M / d
charge        empties by Q^2 / |d|^2
empty space   fills by sideways distance squared, over R^2
on the equator, together:   F = 2 M / r - Q^2 / r^2 + (r^2 + a^2) / R^2
horizon       where r^2 + a^2 - r^2 F = 0. Only without spin is this F = 1.
```

These are the established solutions in the model's words, not separate assumptions.

## 4. Quantum Field Theory

Energy.   P4 in symbols: (p c / E)^2 + (m c^2 / E)^2 = 1, which is

```text
          E^2 = p^2 c^2 + m^2 c^4                                          [OUT]
```

Field.    One shell for each momentum p, each turning at its own energy, together with the

```text
      shells of the opposite pattern (hbar = c = 1):
          field(x) = sum over p of [ a_p exp(-i p.x) + b_p+ exp(+i p.x) ] / sqrt(2 E)
      With N = 1 for matter and no limit for carriers and slots, and with matter shells
      changing sign when two are swapped [IN], nothing acts outside the light cone:
          [ field(x), field(y)+ ] = 0        for x, y out of reach of each other
          (for matter, the same with a plus sign)                          [OUT]
```

Paths.    P1 applied to whole histories of the fields is the path integral:

```text
          amplitude = sum over histories of exp( i S[fields] / hbar )
      P1 and P2 with this S give all the usual rules: propagators, vertices, loops.
```

Matter.   A pattern has a right and a left hand, each moving at c. A link m joins them:

```text
          i (d/dt + s.grad) right = m left
          i (d/dt - s.grad) left  = m right           s = the three spin directions
      Together these are Dirac's equation, and they return E^2 = p^2 + m^2. The turning
      between hands is the particle's loop. At speed v, for spin along the motion:
          right share = (1 + v/c)/2      left share = (1 - v/c)/2          [OUT]
```

## 5. Matter And Forces

### 5.1 Patterns

Six signs, each + or -  `[IN]`:    s = ( s1 s2 s3 | s4 s5 | s6 )

```text
                                  color     weak    hand
```

Inversion (P5) multiplies a pattern by the product of its signs and adds it to itself:

```text
product +1:  1 + 1 = 2, stays        product -1:  1 - 1 = 0, cancels
```

32 of the 64 stay `[OUT]`. Their charges:

```text
hypercharge   Y = -(s1 + s2 + s3)/6 + (s4 + s5)/4
weak          T = (s4 - s5)/4
electric      Q = Y + T
block charge  X = -(s1 + s2 + s3)/3
```

Reversing all six signs gives the antiparticle. The left-handed (s6 = -) and right-handed
(s6 = +) particles are:

```text
particle                 hand     colors   Y       T        Q         X
up, down quark           left     3         1/6     +-1/2    2/3,-1/3   1/3
neutrino, electron       left     1        -1/2     +-1/2    0, -1     -1
up quark                 right    3         2/3     0        2/3        1/3
down quark               right    3        -1/3     0       -1/3        1/3
electron                 right    1        -1       0       -1         -1
neutrino's partner       right    1         0       0        0         -1       [NEW]
```

This is 16 particle states, and their 16 antiparticles complete the 32. The weak force acts
only where s4 and s5 differ, which for particles is the left hand only `[OUT]`.
There are three such families `[IN]`.

### 5.2 Carriers

The color signs are one dimension and the weak signs another `[IN]`. Turns that leave the
used count of each unchanged (P6):

```text
8   among the color places             the strong force
3   among the weak places               the weak force
1   the overall turn along Y            hypercharge
1   the overall turn along X            the thirteenth carrier                  [NEW]
```

The step of a pattern from point to point is then

```text
D = d - i gs G.(color turns) - i g W.(weak turns) - i g' Y B - i gx X C
(plus the usual turning of spin directions where space is curved)
```

Each carrier's field is what is left over after going round a small loop: F = (i/g) [D, D].
All the sums that must vanish for these forces to be consistent do vanish `[OUT]`. For the
thirteenth carrier they vanish only because the neutrino's partner exists.

### 5.3 The Higgs slot

The difference between the left and right patterns of one particle is one weak sign and the
hand: a weak pair with Y = 1/2 and X = 0. Call it H. It is full in empty space `[IN]`:

```text
|H| = v / sqrt(2)          (measured: 174 GeV)
```

It gives the W and Z their mass and leaves light with none, because light is the mix that
does not move the full part (Q = 0):

```text
W mass = g v / 2          Z mass = (W mass) / cos(mix angle)               [OUT]
particle mass = (its link y) x v / sqrt(2)                                 [OUT]
```

No slot carrying color exists `[IN]`.

### 5.4 Everything in one line

Total phase of a history, using the simplest terms the rules allow `[IN]`:

```text
S = integral of sqrt(-g) x [ (c^4 / 16 pi G)(R - 2 L)                      gravity
```

- 1/4 (strong^2 + weak^2 + hypercharge^2 + C^2)                      carriers

```text
      + sum over patterns of  psi-bar  i gamma.D  psi                      matter
      + |D H|^2 - lambda (|H|^2 - v^2/2)^2                                 Higgs slot
```

- ( psi-bar_left  y  H  psi_right + reverse )                        links

```text
      + theta x (strong x strong-dual) ]                                   strong angle
```

Varying the geometry in S gives equation (5). Varying the rest gives the field equations.
Units: hbar = c = 1 except in the gravity term. Signs in S follow the usual particle-physics
convention, with curvature signed so that gravity attracts. A small mixing of the B and C carriers is
also allowed by the rules; it is set to zero here for clarity.

### 5.5 Recovering the Standard Model

Take away the thirteenth carrier (gx -> 0). What remains is the Standard Model with neutrino
masses, term by term, coupled to general relativity in the usual way. So its calculations
and its measured successes carry over, wherever the thirteenth carrier's effects are too
small to see.
Force strengths change with energy exactly as in the Standard Model:

```text
d(1/alpha)/d(ln energy) = -b / (2 pi),    b = sum of (-1)^h (1/3 - h^2) (charge)^2
h = half steps of spin: slot 1/3, matter 2/3, carrier -11/3
hypercharge 41/6      weak -19/6      strong -7                            [OUT]
```

## 6. Measured Inputs

The same ones the existing theories take from experiment:

```text
gravity     G (the size of one place) and L (empty space's own filling)            2
forces      three strengths: gs, g, g'                                             3
Higgs       v and lambda                                                           2
quarks      6 masses and 4 mixing numbers                                         10
leptons     3 masses                                                               3
strong angle theta                                                                 1
neutrinos   3 masses and 4 mixing numbers                                          7
                                                                                 ----
                                                                                  28
```

The Standard Model takes 19 of these, or 26 with neutrino masses. General relativity takes
the other 2.
The new carrier adds between one and three more:

```text
its strength gx                                                    always
its mixing with hypercharge (set to zero in 5.4)                   allowed by the rules
whatever sets its mass, if it has one                              outside this core
```

So the model needs 29 to 31 numbers where the existing theories need 28.

On measured numbers: core 2.0.1 contained none. This file does, in this section, in 5.3
and in 8.1, so that it can be compared with experiment. None is used to choose a rule.

## 7. What Is Assumed

- rules P1 to P7
- the two counts in 3.1, and that they hold for every observer
- three dimensions of space, one of time
- matter carries a half step of spin, and swapping two alike matter things changes the sign
- six signs, split 3 + 2 + 1; color and weak are separate dimensions
- three families
- the Higgs slot is full in empty space; it is the only slot, and no slot carries color
- the simplest terms allowed by the rules are the ones that appear in S
The six signs, the three families and the Higgs slot were chosen with the known particles
in view. The model shows that a short set of assumptions is enough. It does not show that
these are the only ones possible.

## 8. Predictions

### 8.1 New particles                                                                    [NEW]

Three partners of the neutrino, one per family: right-handed, with no color, weak or
electric charge. In this core each is simply the neutrino's other hand, and equally light.
One more carrier, neutral, spin 1:
- it acts on X: quarks 1/3, leptons -1 (antiparticles opposite), Higgs 0
- it acts equally on left and right hands, unlike the W and Z
These four come together: without the partners, the carrier is inconsistent.

In this core nothing gives the carrier a mass, because the Higgs has X = 0. A massless
carrier is a long-range force between ordinary objects, so its charge must be extremely
small: below about 0.8e-24 of the electric charge (MICROSCOPE, arXiv:1712.00856, abstract).
If something outside this core makes it heavy, its strength can be ordinary. It would then
decay to each charged lepton pair three times as often as to each kind of light quark pair,
if it is not mixed with hypercharge.

### 8.2 Things that should not exist

- a right-handed W
- a carrier that turns quarks into leptons
- a colored slot
- ordinary proton decay
- double beta decay without neutrinos. It changes X by 2, and nothing in this core changes
X. Seeing it would mean something carrying two units of X is full in empty space, such as
the second slot of core 2.0.1. Neutrinos would then be their own antiparticles.
- a matter particle whose charges are not in the table, such as a stray charge of 1/2

### 8.3 Things that must hold

- general relativity, wherever space is smooth: no departures outside horizons, waves at c
with two polarizations
- everything falling alike under gravity alone. The new carrier, if massless, breaks this
slightly, because it pulls differently on different materials. That is what limits it.
- the same c for every observer where they are
- the Standard Model's results, up to the effects of the new particles

### 8.4 What would prove it wrong

Any item in 8.2 confirmed, any item in 8.3 broken, or proof that the neutrino has no
right-handed partner. Not finding the new particles does not rule the model out: no known
force acts on the partners, and nothing here sets how weak the carrier is.
8.2 and 8.3 agree with the Standard Model and general relativity, so passing them does not
favor this model. Finding a force that acts on X would support it, along with other theories
that contain the same carrier.

## 9. Related Work

Parts of this model have been reached by other routes. These should be cited and compared.
- Einstein's equation from entropy on horizons: T. Jacobson (1995)
- the entropy counts used in 3.1: J. Bekenstein; S. Hawking
- Einstein's equation as a rule about small spheres for every observer: R. Feynman's lectures
- particles as sign patterns: SO(10) theories (H. Georgi; H. Fritzsch and P. Minkowski)
- the thirteenth carrier: "B - L" extensions of the Standard Model
- gravity from finite capacity: "Causal Capacity Relativity" (thesis draft, GitHub user
j10leblanc), whose gravity count appears to match 3.1. Seen only in excerpts so far and not seen until after searching for titles for this framework after all core work was complete. Key differences seen, needs closer look, but included here as we may be onto something similar)

## 10. Checks

All of these run from one script:  python3 possibility_relativity_checks.py   (ten seconds)
Result for this version: 41 checks, 0 failed. Each is one of three kinds:

```text
TEST   33   computed independently of the statement it supports; it could have failed.
            Several come with a control that must fail, and does.
MEAS    4   the model's formula against a measured number
ARITH   4   arithmetic on numbers typed in; shows the file is consistent, no more
```

### Section 2

```text
TEST   remove-add minus add-remove = 1 - 2f for N = 1, 2, 5, 1000; plus = 1 for one place
TEST   one place with shares 0.8 and 0.2 turns at 0.8, the loop rate at 0.6c
```

### Section 3

```text
TEST   3.2 eq (2), first line: small balls in a randomly curved space, ratio 0.9951,
       0.9988, 0.9997 at sizes 0.08, 0.04, 0.02; the error falls four times per halving
TEST   3.2 eq (2), second line: curvature of the space at right angles to a random
       observer = 2 G_ab u u, for a random curvature of space and time
TEST   3.2 step 4: ten observers give ten independent conditions
TEST   3.4 pull from the slope of the clock rate; light circles at f = 0.666667
TEST   3.4 clock at the center of a ball of constant density (surface filling 0.5), from
       the slope formula with pressure: 0.56066, the exact value.
       Control: with pressure left out it gives 0.5946.
TEST   3.6 the spinning, charged mass in empty space, at a point off the equator, put
       into equation (5) with the charge's own field as the source: gap 1.7e-15 of the
       largest term. Control: without the charge's field the gap is 0.4.
ARITH  3.5 the adding rule; 3.6 the edge condition on the equator
MEAS   satellite clock against a ground clock: +38.5 microseconds a day (clocks are built
       with an offset of 38.6; the ground's own turning is left out here)
MEAS   light grazing the Sun bends by 1.7512 arcseconds (measured 1.75)
MEAS   Mercury's orbit turns by 42.98 arcseconds a century (measured 42.98)
```

### Section 4

```text
TEST   energy from the two linked hands; hand shares 0.8 and 0.2 at 0.6c
TEST   nothing acts outside the light cone: leftover 0.00003. Controls: 0.0196 without the
       opposite's shells, 0.0392 with the wrong N; inside the cone it does not vanish.
TEST   the weights 1/3, 2/3, -11/3 from summing the sideways shells of a charged thing
```

### Section 5

```text
TEST   5.1 32 patterns; the table's rows rebuilt from the patterns; the electric charges
       that occur; no right-handed particle feels the weak force
TEST   5.2 of 45 turns, 13 kept. Of the 32 removed: 30 turn quarks into leptons, 24 of
       those could also make a proton decay, 2 are a right-handed weak force.
TEST   5.2 ten charge sums zero; X and X^3 fail without the partner; weak pairs even;
       color triples balance
TEST   5.3 left to right of one particle is the same change for all 16: Y 1/2, T 1/2,
       X 0, no color
TEST   5.3 with random strengths, a full weak pair leaves one carrier without mass, and
       it acts as Q = Y + T; Z / W x cos(mix angle) = 1.
       Control: a weak triple in its place gives 1.414.
MEAS   5.3 measured W / Z = 0.8813 against cos(measured mix angle) = 0.8768. They differ
       by the known corrections of about half a per cent. (Values typed from memory.)
TEST   5.3 30 kinds of slot could decay the proton, and all 30 carry color
TEST   5.5 41/6, -19/6, -7, with the carriers' own part computed from the turns
```

### Section 8

```text
TEST   a link from the partner to its own opposite would change X by 2
ARITH  double beta decay without neutrinos changes X by 2; the 3 to 1 pair rates
```

Not in that script, because they are long or are scans of many readings:

```text
sm_replicate.py      5.5: the terms built from the patterns against all 96 pieces of the
                     written-out Standard Model, leftover 2e-15 (about 6 minutes; it does
                     not include the thirteenth carrier or the partner)
gravity_waves.py     8.3: two polarizations from an orbiting pair
two_body_orbit.py, kerr_offequator.py, gravity_one_rule.py    3.3 and 3.6
```

These use the rule numbers of core 2.0.1.

What the checks show: the equations are consistent with each other, with the established
solutions and with the classic measurements. The MEAS lines are passed equally by general
relativity and the Standard Model, so they are not evidence for this model over those.

## 11. Changes

### From version 1.1

10    checks extended from 13 to 41, each labeled TEST, MEAS or ARITH; controls added
no statement, equation or assumption changed

### From version 1.0 (errors fixed)

8.3   "everything falling alike" now says under gravity alone
8.2   double beta decay without neutrinos added
8.1   states that the carrier has no mass in this core, and what follows
1, 6  the number of inputs: one to three more than the existing theories, not the same
10    every check now names a script
2     rules renamed P1 to P7 to avoid confusion with R1 to R8

### From core 2.0.1

Rule numbers        P1 = R1    P2 = R2    P3 = R3    P5 = R6

```text
                P4 was "everything moves at c" in section 3
                P6 and P7 were the label, turn and slot assumptions in section 6
```

Not used here       R4 distance as an angle, with match = cos^2

```text
                R5 full means the next thing added starts a larger shell
                R7 dimensions can be summed (3.5 now follows from equation (5) instead)
                R8 all histories that match every record count equally
                the picture of records, slices and collapse
```

Slot assumption     "no slot carries color" replaces "only complete sets with a part that

```text
                can be full in empty space". It removes the same 30 proton-decay slots.
                It is narrower in one way: only the Higgs slot is included here.
```

Fork                core 2.0.1 left open whether a second slot exists. This core takes the

```text
                branch without it: a massless carrier, and neutrinos that are not their
                own antiparticles.
```
