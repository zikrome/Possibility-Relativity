# Possibility Relativity: Speculative Parts

*What was tried beyond the core, and how well each part did*


## Contents

1. [What worked best](#1-what-worked-best)
2. [Structure that would shorten the core's assumed list](#2-structure-that-would-shorten-the-cores-assumed-list)
3. [The second slot](#3-the-second-slot)
4. [Cosmology](#4-cosmology)
5. [Which entries can be used together](#5-which-entries-can-be-used-together)
6. [Withdrawn or failed](#6-withdrawn-or-failed)
7. [What would move an entry into the core](#7-what-would-move-an-entry-into-the-core)

---

> **Important:** Nothing in this file is part of the core, and the core does not depend on any of it. These are attempts to explain numbers that the Standard Model and cosmology take from measurement, plus structure that would shorten the core's list of assumptions.

**Built from the working notes, not from memory:**

- `readme.txt` section 0 (the consolidated state), sections 5 and 6

- `sm_inputs_wip.txt`, `main-points.txt`, `targets.txt`

- the 23 set-aside checks in `foundation.py` (python3 `core_check.py` lists them)

Rule numbers below (R3, R6 ...) are those of the notes and of core 2.0.1.

## How to read an entry

- **RESULT** — the number the model gives, against the measured one

- **PUT IN** — what was chosen by hand to get it

- **TRIES** — how many readings were tried before this one; the chance it is luck, if worked out

- **BRANCH** — which branch of the core's fork it needs (section 5 below):

- **NO SLOT** — = the core as written (no second slot, thirteenth carrier without mass)

- **SLOT** — = a second slot is full (neutrinos their own antiparticles)

- **EITHER**

Two entries from different branches cannot be used together.

Measured values are as quoted in the notes. They were not re-checked against sources when this file was written.

## 1. What worked best

### 1.1 Quarks from 7 numbers where the Standard Model uses 10

Three family slots linked in a chain:

```text
0  A  0
A  D  B    mass = (value)^2
0  B  1
```

up-type D = 0; down-type D = -A; first link's phase 0; one free phase on the second link. A, B and a scale for each table, plus the phase: 7 numbers.

- **RESULT** — 6 masses, 3 mixing angles and the size of the matter/antimatter difference. The last comes out at 3.16e-5 against 3.08e-5 +- 0.14e-5. `foundation.py`: worst miss 0.40 of the allowed range. `sm_inputs_wip.txt`: chi-squared 15.9 with 3 spare checks (about 3 sigma from a perfect fit); the next-best similar table scored 84. No script in this folder reproduces the 15.9, and the two figures use different error ranges.

- **PUT IN** — the chain shape; D = 0 and D = -A (no reason known); fitted at the Z energy.

- **TRIES** — many table shapes. The chain was the only shape that turned mild links into the large mass ratios; the notes call this the one place structure produced a size.

- **BRANCH** — EITHER

- **TO TEST** — the same fit at another energy, chosen for a reason beforehand.

This is the only entry that would remove inputs: 3 of them.

### 1.2 The top mass from the Higgs dimension's own filling

R3 applied to the Higgs dimension:  1 - f = 2 x (its self-link).

- **RESULT** — f = 0.748 where mass is made (174 GeV), against 3/4 (three of four parts taken) f = 1, a horizon, at 3.2e10 GeV; about 2% past full from there to 3.6e17 GeV The horizon at the midpoint, in the log of energy, between where mass is made and where heat is full: top mass 172.65 +- 0.33 (measured 172.57 +- 0.29). Lowest level of a ball bouncing in the past-full stretch: 172.62 +- 0.35. Re-emission possible only below 172.82 +- 0.35: holds, narrowly.

- **PUT IN** — the factor 2. The past-full stretch is the known false vacuum in the model's words.

- **TRIES** — the midpoint has a chance of about 27% of landing this well. The bouncing ball was the third condition tried (about 60% that one of three lands) and is not independent of the midpoint. The 3/4 is marked in the notes as a known coincidence.

- **BRANCH** — NO SLOT, or SLOT only if the partner's Higgs link is small. A second slot puts the partner below 6e14 GeV, and its link changes the running above its mass.

### 1.3 The fine-structure number from the heat count

- **RESULT** — 1/alpha at 3.6e17 GeV (where the Higgs running cancels) = 106.65, against the weighted count of particle kinds, 106.75 (matter 7/8, carriers and slots 1). If exact, it fixes the top mass at 173.44 +- 0.42 (measured 172.57 +- 0.29):

### 1.7 sigma apart.

- **PUT IN** — that the two numbers should be equal at all. There is no mechanism.

- **TRIES** — about 12.

- **BRANCH** — NO SLOT only. With a second slot the count is 116 and the relation fails as written, unless the new particles are out of balance with the heat there.

- **CONFLICT** — with 1.2: the two give top masses 1 to 1.5 sigma apart and cannot both be exact. A measurement of the top mass good to about 0.15 GeV decides between them.

### 1.4 Shares of the forces in 36ths

- **RESULT** — weak share of the charge count = 16/36 exactly, from patterns plus left-half turns weak 1/alpha at the energy set with hypercharge: 47.39 against 47.44 strong strength at the Z mass that the count needs: 0.1191 (measured 0.1180)

- **PUT IN** — each thing weighted by the half steps it carries (matter 1, carrier 2, slot 0); the unit 106.75 / 36.

- **TRIES** — the weak share missed the window set in advance by 0.0001. The strong count is weak evidence: 1 of 144 rules, 37% chance.

- **BRANCH** — NO SLOT only: the unit is 106.75 / 36, so it fails when 1.3 does.

### 1.5 Family shares ("stay share")

cos^2 of the angle between sqrt(masses) and the equal direction (1, 1, 1), against 1 - 5/(10 - k) for k = 0, 1, 2.

- **RESULT** — charged leptons 0.5000 (rule 0.5); down quarks 0.4446 (0.4444); up quarks 0.3756 (0.3750)

- **PUT IN** — the rule itself. The lepton line is the known Koide relation.

- **TRIES** — the rule was found AFTER seeing the targets: 1 of 8498 tried. Not evidence.

- **BRANCH** — EITHER

## 2. Structure that would shorten the core's assumed list

All of this is known mathematics put in the model's words. If adopted it would turn items the core assumes into consequences. None is evidence. From `readme.txt` section 0, part A.

**Three statements:**

- **S1** — space's angle phases three ways

- **S2** — a dimension's end either inverts or does not, and hands exist

- **S3** — matter is one kind of half step of the whole set of sign directions

**would give, in place of assumptions in the core's section 7:**

- three dimensions of space; spin in half steps and nothing finer

- exactly one time (0, 2, 3, 4 excluded; given that a thing's opposite has the other hand)

- two hands, and the weak force on one of them

- ten sign directions as the smallest set holding color and weak with matter unlike its mirror image; 3 + 2 as the smallest split passing four tests (`split_scan.py`)

- the charge thirds of quarks Three families: one further three-way phasing beside everything else is the only arrangement, of 675 pairs and 37125 triples tried, that gives three families without mirror copies. It gives the number three. It does not say why that phasing is there. Left out of the core because S1 to S3 were chosen with the answers in view.

## 3. The second slot

*(BRANCH: SLOT; core 2.0.1, sections 6 and 7)*

A slot is the difference between two patterns of opposite hand. Besides the Higgs, exactly two colorless, neutral kinds exist: the partner to its own opposite, and the neutrino to its own opposite (`sm_match.py`, parts f and g). If the first of these is full:

- the thirteenth carrier gets a mass, by the same counting that gives the W and Z theirs

- hypercharge is the mix that slot leaves untouched, as light is the mix the Higgs leaves untouched: one rule used twice

- the neutrino to its own opposite is a route through the partner, so

```text
neutrino mass = (the neutrino's Higgs link mass)^2 / (the partner's mass)
```

which is the known seesaw, and gives a way for neutrinos to be light

- neutrinos are their own antiparticles; double beta decay without neutrinos exists

- five new particles in place of four

This worked well as structure: it removes two unexplained tiny numbers that the core's branch needs (the carrier's charge below about 0.8e-24 of the electric charge, and a neutrino Higgs link of about 3e-13). Its price is 1.3 and 1.4. The core does not choose it because nothing in the rules says whether the slot is full.

**Neutrino statements on record before the measurements, computed with the route formula:** normal ordering; no matter/antimatter difference in oscillations; sum 0.060 to 0.061 eV; effective mass below 1 meV; sin23 below 0.707.

> **Caution:** all three lepton tables agree on these, but none fits the measured mixing angles (closest: all four numbers within 14%, 3.3 times the allowed range). At 1 meV the double beta decay is far beyond planned experiments, so seeing it soon would support the slot and contradict that figure.

## 4. Cosmology

*(from `main-points.txt`; its scripts and `results.md` are not in this folder)*

### 4.1 CMB tilt from the matching cascade

(each level keeps 1 - weak strength of the matching universes; scale halves per level)

- **RESULT** — 0.9693, zero running, power law. Against Planck 2018 0.9649 +- 0.0042 (+1.0 sigma), ACT DR6 0.9743 +- 0.0034 (-1.5), SPT-3G + DESI 0.9726 +- 0.0028 (-1.2).

- **PUT IN** — the scale ratio per level (2; with e it gives 0.9787). The amplitude rule failed once computed exactly.

- **TRIES** — about 21 readings.

- **ALSO** — tensor ratio below about 2e-4; a faint staircase of about 0.7% (needs ratio 2).

### 4.2 Other early-universe points

near scale invariance from heat capacity going as area; one heat bath, so no isocurvature; whole-sky contact with a mirror before the crossing (1.41 times what is needed), without inflation.

### 4.3 Dark energy size

the empty share of the horizon's places = 1 - matter share = 0.685. The notes mark this as a CONFLICT, not a result: it is true by definition in a flat universe, and "empty places drive expansion" clashes with "only filled places gravitate".

### 4.4 Neutron stars, one fitted number (a hard core of 0.371 fm, fitted to a 2.08 solar-mass

maximum): radius at 1.4 solar masses 12.1 km (observed 11.9 +- 1.4); tidal deformability 247 (observed 190 +390 -120).

### 4.5 Extra radiation of 0.065 +- 0.012 of a neutrino kind, if the Higgs over-filling is carried

forward from the big bang. Incomplete in both branches: it has never said what carries the radiation. Current data lean the other way. The notes' own verdict on 1.3, 4.1 and 4.4 together: consistent with chance (0.7 to 1.7 sigma) once the number of readings tried is counted.

## 5. Which entries can be used together

NO SLOT (the core as written)   1.2, 1.3, 1.4

- **SLOT** — section 3, and the neutrino statements

- **EITHER** — 1.1, 1.5, section 2, 4.1 to 4.4

- **NEITHER** — "no particle lighter than 3.6e17 GeV" (`main-points.txt`, 6 and 11): fails in both. Without the slot the carrier has no mass and the partners are as light as the neutrinos.

Inside NO SLOT, 1.2 and 1.3 disagree with each other on the top mass.

## 6. Withdrawn or failed

*(do not rebuild on these; full list in `readme.txt` section 0, part E)*

- **withdrawn** — averaging equally possible values (old R9); the quarter turn between up-type and down-type links (excluded 17 times over once masses are included)

- **failed** — all three forces equal where the patterns unify: 35.5 against 47.5. They meet in pairs at three different energies and never together.

- **failed** — heat's share of the horizon's places at the crossing: 0.109 against 1

- **failed** — neutrino mixing, six rounds; family as a circle, loop, winding or line; mixing angles from shell counts; links as overlaps or fillings; every rule tried for the depths of the two stretches

- **chance** — three conditions agreeing at top mass 173.4: they move apart when the strong strength moves

- **weakened** — the lepton factor 3: fits the charged-lepton masses to -9% and +18%; neutrino mixing disfavors it

The notes' summary: structure is accounted for; sizes are not. Every route to a size has been tried once and none reaches the family numbers or the block sizes, apart from 1.1.

## 7. What would move an entry into the core

- a reason from the rules, stated before the number is looked at

- or a prediction written down here that a later measurement confirms

The nearest candidates are 1.1 (the fit repeated at an energy chosen beforehand) and the choice between 1.2 and 1.3 (the top mass to about 0.15 GeV).
