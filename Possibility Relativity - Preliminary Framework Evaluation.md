# Possibility Relativity | A critical review of version 2.0

An independent reading of the [model](possibility_relativity_new.md) and its [speculative companion](possibility_relativity_speculative_new.md), both dated December 23, 2026.

**My assessment:** Possibility Relativity has a useful organizing idea and a specific physical conjecture worth investigating. The organizing idea is that a fraction of available states can describe several familiar physical quantities. The conjecture is that energy contributes to gravity only when its location is sufficiently defined relative to an observer. The draft gives the first idea considerably more mathematical support than the second. The second is where I would concentrate the next version.

The most important passage is easy to miss. In **companion §8.10(h)**, the author asks whether the energy inside a region can be definite even when the positions of the individual particles are indefinite. The answer could change the model's predictions for radiation, cosmology, and laboratory experiments. I would move this question to the opening of the model.

## Contents

- [What the framework achieves](#what-the-framework-achieves)
- [Gravity and the missing source rule](#gravity-and-the-missing-source-rule)
- [A photon in a box](#a-photon-in-a-box)
- [Quantum amplitudes and collapse](#quantum-amplitudes-and-collapse)
- [Particles and parameter fits](#particles-and-parameter-fits)
- [The magnetic field proposal](#the-magnetic-field-proposal)
- [Other claims worth separating](#other-claims-worth-separating)
- [Priorities for the next draft](#priorities-for-the-next-draft)
- [Scope and references](#scope-and-references)

## What the framework achieves

The draft uses the words *place*, *shell*, *filling*, and *turn* across several branches of physics. This makes it possible to ask the same question in each setting. What is being counted, and what prevents the count from changing?

| Claim | What I think the draft establishes | What would strengthen it |
| --- | --- | --- |
| Finite shells | The proposed raising rule gives a concrete algebra with useful limiting cases. | Show how independent shells combine and why different particle species have different capacities. |
| Gravity | The proposed counts reproduce the familiar compactness factor. | Define a conserved source for states whose positions are indefinite. |
| Motion and phase | One angle gives a compact description of complementary shares. | Derive how those shares evolve during interactions. |
| Particle charges | A short sign table organizes one family, including a right-handed neutrino. | Explain why nature selects these signs, charge coefficients, and allowed transformations. |
| Galaxy rotation | The magnetic proposal gives a numerical density from a field measurement. | Predict independent galaxies with a fixed rule and quantified uncertainties. |

### The strongest calculation in the draft

In model §2, let $N$ be shell capacity and $n$ the occupation. If lowering is the adjoint of raising, the two orders of operation give

$$
\begin{aligned}
aa^\dagger|n\rangle &=(n+1)(1-n/N)|n\rangle,\\
a^\dagger a|n\rangle &=n[1-(n-1)/N]|n\rangle.
\end{aligned}
$$

Subtracting gives

$$
[a,a^\dagger]|n\rangle=\left(1-\frac{2n}{N}\right)|n\rangle.
$$

This is a genuine consequence of the stated rule. A reader can verify it without accepting the cosmology or the interpretation of measurement. At $N=1$ the shell holds at most one excitation. That local restriction leaves a separate question about exchange between distinct modes. The draft appropriately lists the exchange sign as an input in §4.

I would use this calculation as the standard for every **[OUT]** claim. A reader should be able to identify the assumptions, repeat the steps, and see exactly where a different assumption would change the answer.

## Gravity and the missing source rule

### What follows from the counts

Model §3.1 assumes two counts. Calling them $P$ and $U$ gives

$$
P=\frac{\pi r^2}{L_P^2},\qquad
U=\frac{2\pi rE}{\hbar c},\qquad
L_P^2=\frac{\hbar G}{c^3}.
$$

Their ratio is

$$
f=\frac{U}{P}=\frac{2GE}{rc^4}.
$$

For $E=Mc^2$, this becomes $2GM/(rc^2)$. The cancellation of $\hbar$ is appealing. It also makes the role of the inputs clear. The area law, energy scaling, and numerical coefficients already fix the normalization of the result. A deeper derivation would explain why those two counts must have those particular forms.

The small-sphere argument in §3.2 has a useful logical structure. If the contraction of a single symmetric tensor vanishes for every timelike observer, the tensor vanishes. Ten suitably independent measurements suffice in four dimensions. The key word is *single*. All observers must be evaluating compatible components of the same object for this argument to work. The geometry also needs a specified spatial slice and conditions under which the extrinsic-curvature terms in the Gauss relation vanish at the point.

### Where version 2.0 changes the problem

Section 12 allows observers with different records to disagree about whether particular energy occupies space. That creates a concrete mathematical obligation. Can their assigned energy densities all be obtained from one tensor?

For example, in a local orthonormal frame with $c=1$, boosts along one axis give

$$
\rho(v)=\gamma^2\left(T_{00}+2vT_{01}+v^2T_{11}\right),
\qquad \gamma=(1-v^2)^{-1/2}.
$$

This gives a direct check. Calculate the assigned density for several observers at the same event. After dividing by $\gamma^2$, the results must lie on a single quadratic in $v$ if they describe one tensor. Two observers with identical four-velocities and different records provide an even simpler case. If they assign different densities, the draft needs a rule relating their respective geometries when they compare records.

There is a second constraint. With constant $G$ and $\Lambda$, the Einstein equation implies local conservation through the contracted Bianchi identity [1].

$$
G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T^{\mathrm{eff}}_{\mu\nu}
\quad\Longrightarrow\quad
\nabla_\mu T_{\mathrm{eff}}^{\mu\nu}=0.
$$

Model §12.2 conserves a count across space and the probability dimension. Local conservation also requires a description of energy and momentum flux at emission, during transit, and at absorption. The draft does not yet supply that description. A compensating contribution could restore conservation, but its gravitational effect would have to be calculated. It might restore some of the effects that the model currently predicts will disappear.

## A photon in a box

Consider a perfectly reflecting, isolated box. An excited atom inside emits a photon of energy $E_\gamma$. The photon travels through the box and is later absorbed. The photon can be known to remain inside the box while its position within the box remains indefinite.

This combines the bound-electron argument in model §12.4 with the free-light argument in §12.2. It exposes three possible readings.

| Reading | During transit | Consequence |
| --- | --- | --- |
| Count only localized energy | The photon drops out of the spatial source. | Explain how the exterior field responds and how local conservation holds. |
| Count definite regional totals | The whole box retains the photon's energy. | Specify how nested regions contribute without double-counting. |
| Assign sources separately for each observer | The assignment can depend on available records. | Predict the records of two observers when they later meet. |

I favor examining the **regional-total reading first** because the model already uses it for bound matter. It has a surprising consequence. A large region of free radiation could count gravitationally even if no photon has an individually definite position. That could weaken the proposed cosmological difference in §12.10.

A simple calculation makes the problem sharper. Suppose each of $N$ independent photons has probability $p$ of being in a chosen subregion. For equal photon energies, the number $K$ inside has relative spread

$$
\frac{\sigma_K}{\langle K\rangle}
=\sqrt{\frac{1-p}{Np}}.
$$

For $p=1/2$ and $N=10^{12}$, the relative spread is one part per million. For the enclosing box, $p=1$ and the spread is exactly zero. The model must say whether gravity responds to exact certainty, a threshold, or a continuous function of uncertainty. Each choice behaves differently as the region grows. This example assumes independent occupations and serves as a diagnostic. Correlated radiation requires its own calculation.

**The most useful next result would be a plot of the predicted exterior gravitational field throughout this cycle**, including the atom, photon, recoil, and wall stresses. Even an answer identical to general relativity would establish which interpretation survives.

## Quantum amplitudes and collapse

The pair-count formula in model §12.5 is an exact identity for equally weighted paths with unit phase factors.

$$
\left|\frac1N\sum_{j=1}^N e^{i\phi_j}\right|^2
=\frac1{N^2}\sum_{j,k}\cos(\phi_j-\phi_k).
$$

It measures phase alignment. For two equal paths with relative phase $\Delta\phi$, the expression reduces to $\cos^2(\Delta\phi/2)$. The draft's language of agreeing and opposing pairs is helpful here, provided the intermediate cosine weights are retained.

The difficulty appears when there are several possible outcomes. Imagine a balanced interferometer adjusted so that the two detector probabilities are each $1/2$. Neither output is full under the proposed probability criterion, yet an ideal single-photon trial produces one detector record. Conditioning on that record makes the observed outcome certain. The missing step is the physical process that selects a record with the correct frequency.

I would ask the model to calculate three things for the same apparatus.

1. The probabilities of both outcomes for arbitrary path weights and phase.
2. The change in interference when a detector acquires partial path information.
3. The joint records of observers who interact with the apparatus at different times.

The same issue arises in the proposed gravity-mediated entanglement experiment. A useful prediction would give the phase and visibility as functions of separation, mass, and interaction time, including the point at which the gravitational response counts as a record. The literature contains competing arguments about what such an observation would establish [2–3]. A quantitative comparison would make the proposal much easier to distinguish from other accounts.

## Particles and parameter fits

The charge table in §5.1 is a concise way to organize the particle states. The extra charge $X$ assigns $1/3$ to quarks and $-1$ to leptons. Those are the familiar baryon-minus-lepton assignments. The key research question is whether the shell rules independently select this extension and exclude alternatives.

The quark-chain fit in companion §1.1 deserves priority among the numerical proposals. Seven continuous inputs for ten observables can impose real constraints. The companion also reports two different error conventions, a search over matrix shapes, and a missing reproduction script for the quoted $\chi^2=15.9$. These details limit what the reported agreement establishes.

A useful replication package would include the mass definitions, energy scale, covariance matrix, matrix-selection history, and executable fit. Freeze the model before evaluating held-out quantities. Running the same fitted inputs to another energy is a consistency check when both predictions and comparison values come from the same evolution equations. An independently measured quantity would carry more weight.

The competing top-mass estimates in §§1.2–1.3 also need a common mass definition and uncertainty budget. A more precise measurement can discriminate between them only when the theory uncertainties and conversion errors are small enough.

## The magnetic field proposal

Companion §10.7 proposes that magnetic energy determines the additional gravitating energy density. In Gaussian cgs units, the proposed relation is

$$
u_{\mathrm{extra}}=\alpha^{-4}\frac{B^2}{8\pi}.
$$

### An independent numerical check

Using the draft's multiplier $3.5265\times10^8$, a field of $6\,\mu\mathrm G$, and $1\,\mathrm{GeV}=1.602176634\times10^{-3}\,\mathrm{erg}$ gives

$$
u_{\mathrm{extra}}
=\frac{(3.5265\times10^8)(6\times10^{-6})^2}
{8\pi(1.602176634\times10^{-3})}
\approx0.3153\,\mathrm{GeV/cm^3}.
$$

That reproduces the local value in the companion. The manuscript quotes $0.355\,\mathrm{GeV/cm^3}$ as the density needed by its orbital model. The calculation below shows how much the assumed field matters.

| Field strength | Predicted energy density | Difference from the quoted target |
| ---: | ---: | ---: |
| 5 μG | 0.219 GeV/cm³ | −38% |
| 6 μG | 0.315 GeV/cm³ | −11% |
| 7 μG | 0.429 GeV/cm³ | +21% |

The field needed to hit the target is about $6.37\,\mu\mathrm G$. That is a useful sensitivity estimate. The author records that the required multiplier was already known approximately when $137^4$ was selected. I agree with the draft's decision to treat this as exploratory.

### Why the shape matters more than the local match

For a spherical distribution with $B\propto r^{-1}$, the model gives $u_{\mathrm{extra}}\propto r^{-2}$. Its enclosed mass then grows linearly with radius, making its contribution to $v_c^2=GM(<r)/r$ constant. Several points on a flat rotation curve therefore test much the same slope assumption.

A real galaxy offers a stronger test. Magnetic energy concentrated in a disk and the same energy distributed through a spherical halo produce different gravitational fields. The local rule should predict the three-dimensional source before anyone fits the orbit speeds.

1. Select galaxies with both independent magnetic-field constraints and measured rotation curves. SPARC supplies a starting set of rotation curves and baryonic models [4]. Magnetic data must be obtained separately.
2. Fix the multiplier, field reconstruction method, vertical distribution, and outer boundary before examining residuals.
3. Compute the gravitational potential from the resulting distribution. Include ordinary matter and propagate field uncertainties.
4. Publish failures alongside successes. Give special attention to systems with similar visible mass but substantially different field strengths.

The decisive theoretical question is where the additional energy comes from. The draft proposes temporary transfer from the Higgs sector. To predict the standing density, it needs a transfer rate, a residence time, and an account of the stress-energy remaining in that sector. Otherwise the multiplier specifies the amount the mechanism is being asked to explain.

## Other claims worth separating

| Proposal | Assessment |
| --- | --- |
| One distance and a complex turn | The count $2n-3$ for generic configurations with $n\ge2$ is a useful geometric check. Granting two angular coordinates and three global rotations already supplies much of the desired structure. Deriving the metric and the rotation group would strengthen the dimensional claim. |
| Maximum acceleration | Setting the acceleration length $c^2/a$ equal to $\hbar/(mc)$ gives $a=mc^3/\hbar$. The equality of those lengths is the physical assumption that needs justification. |
| Maximum energy and clock ratio | For a massive particle, $E=\gamma mc^2$ and finite $E_{\max}$ imply $v_{\max}=c\sqrt{1-(mc^2/E_{\max})^2}<c$ whenever the cap permits the particle. The claim that a massive object reaches $c$ at finite energy requires a change to the stated dispersion relation or a different endpoint. |
| Flatness | Recovering total filling of one after imposing flatness is a consistency check. Deriving flatness requires an independent reason the largest grid must be full, including an explanation of why curved solutions are excluded. |
| Black-hole release | The ideal-surface calculation is worth keeping. Label the temperature law and ideal emission law separately. Both enter §14.1, despite the section title saying one added input per result. |
| Microwave background tilt | The companion distinguishes an older numerical fit from a newer physical interpretation. Keep them separate until the new method yields a spectrum and a numerical tilt from specified inputs. |

## Priorities for the next draft

| Priority | Deliverable | What would count as progress |
| --- | --- | --- |
| 1 | A precise definition of *defined in a region* | The same rule handles a bound electron, a photon in a box, and a radiation bath. |
| 2 | A conserved gravitational source | The emission and absorption calculation balances energy and momentum locally and gives compatible observer records. |
| 3 | A measurement model | A two-output experiment produces normalized probabilities and individual records without assuming which outcome occurred. |
| 4 | One frozen observational prediction | A new data set tests a numerical rule fixed in advance, with a stated failure criterion. |

I would also split **[OUT]** into three labels. **Derived** would mark a result proved from explicit premises. **Reformulated** would identify a known equation expressed in the model's variables. **Proposed** would flag a physical interpretation that still needs a dynamical rule. This would make the strongest results easier to find and the open work easier to pursue.

**Bottom line.** I would describe version 2.0 as a speculative framework with several reproducible mathematical relationships and an unresolved theory of gravitational sourcing. The most promising question is whether certainty about a whole region can coexist with uncertainty about its parts in a way that changes a measurable gravitational field. The photon-in-a-box calculation would make that question precise enough for another researcher to test.

## Scope and references

This review covers the two supplied drafts. I checked selected algebra and the magnetic-density conversion directly. I did not run the referenced simulation scripts, reproduce the global fits, or independently verify every measurement quoted in the manuscripts. The proposed tests and editorial labels are my recommendations.

1. David Tong, [General Relativity, chapter 4, The Einstein Equations](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html). Background on Einstein's equation, the Bianchi identity, and local conservation.
2. Aziz and Howl, [Classical theories of gravity produce entanglement](https://arxiv.org/abs/2510.19714). One position in the debate about interpreting gravitational entanglement.
3. [Classical gravity cannot mediate entanglement](https://arxiv.org/abs/2511.07348). A response disputing that interpretation.
4. Lelli, McGaugh, and Schombert, [SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves](https://arxiv.org/abs/1606.09251). Rotation curves and baryonic mass models.
