# Reading the map: worked examples and limits

These examples explain the intended scientific interpretation of SEED-G. They are established textbook relationships or elementary mathematical consequences under supplied assumptions. They are not new physical discoveries or a report that every example has an implemented verifier. Consult [DATA_MODEL.md](DATA_MODEL.md) and the graph fixtures for the implemented subset.

The recurring question is: which information is reused, and which information must still be supplied?

## 1. Mechanical and electrical oscillators

An ideal mechanical oscillator obeys

\[
m\ddot{x}+kx=0.
\]

An ideal LC circuit obeys

\[
L_{\mathrm{ind}}\ddot{q}+\frac{q}{C}=0.
\]

For positive constant coefficients, both have the form

\[
\ddot{u}+\omega_0^2u=0,
\qquad
\omega_0^2=\frac{k}{m}
\quad\text{or}\quad
\frac{1}{L_{\mathrm{ind}}C}.
\]

The standard correspondence is described in [Feynman I.23, section 23–3 and Table 23–1](https://www.feynmanlectures.caltech.edu/I_23.html). The source was consulted in extracts.

| Model role | Mechanical quantity | Electrical quantity |
| --- | --- | --- |
| State variable | Displacement | Charge |
| Inertial coefficient | Mass | Inductance |
| Restoring coefficient | Spring stiffness | Inverse capacitance |
| Initial data | Displacement and velocity | Charge and current |

The map can reuse the oscillator solution and preserve the mapping back to physical quantities. It must retain the idealizations, coefficient values, time scale and initial data. Their different units do not disappear when a common mathematical pattern is recognized.

For nonzero reference amplitude and positive frequency, a dimensionless coordinate and time reduce the equation to

\[
\frac{d^2X}{d\tau^2}+X=0.
\]

This normalization simplifies the equation but does not predict the physical amplitude or frequency. A decoder that silently inserts those values has imported information.

**Graph reading:** use a structural correspondence with explicit mappings, or a precisely scoped mathematical equivalence between normalized model equations. Do not merge the physical quantities “mass” and “inductance” into one entity. A numerical agreement between two sample trajectories is a control for the implementation, not a proof of universal physical identity.

## 2. Continuity plus a transport law

For a conserved density with no sources,

\[
\partial_t\rho+\nabla\cdot\mathbf J=0.
\]

Introduce the constitutive relation

\[
\mathbf J=-D\nabla\rho.
\]

Substitution gives

\[
\partial_t\rho=\nabla\cdot(D\nabla\rho).
\]

For spatially constant scalar \(D\), this reduces to

\[
\partial_t\rho=D\nabla^2\rho.
\]

The heat-conduction construction in [Feynman II.3, section 3–4](https://www.feynmanlectures.caltech.edu/II_03.html), and the transport analogues in [Feynman II.12](https://www.feynmanlectures.caltech.edu/II_12.html), illustrate the separation of conservation and material response. These selected sections were consulted as extracts.

```mermaid
flowchart TD
    A["Continuity equation"] --> D["Joint substitution"]
    B["Constitutive flux law"] --> D
    C["Constant scalar coefficient"] --> D
    D --> E["Constant-coefficient diffusion equation"]
    E --> G["Specific solution"]
    F["Initial and boundary data"] --> G
```

All three inputs to the derivation are required together. An edge from conservation directly to the constant-coefficient equation hides the flux law and its assumptions.

For a differentiable spatially varying scalar coefficient, expansion gives

\[
\nabla\cdot(D\nabla\rho)
=D\nabla^2\rho+\nabla D\cdot\nabla\rho.
\]

This supplies a useful negative control: the shorter formula is not generally valid when the omitted term is nonzero. A schema checker may accept both equations as well-formed records. Determining whether the shorter expression follows in a particular context is a separate mathematical check.

**Information accounting:** knowing the balance law does not determine \(D\). The coefficient may be measured, supplied by a microscopic model or fitted. Each route is a different provenance path. A prediction also needs geometry and preparation data.

## 3. Atomic scales and shared parameters

Consider a nonrelativistic electron in the Coulomb potential of a pointlike, fixed proton. The quantum model and its physical boundary conditions must be supplied before solving for bound states. The Coulomb Schrödinger problem and its mass conventions are set out in [NIST DLMF §33.22](https://dlmf.nist.gov/33.22), consulted as an extract.

Two characteristic scales are

\[
a_0=\frac{\hbar}{m_ec\alpha},
\qquad
E_{\mathrm R}=hcR_\infty=\frac12m_ec^2\alpha^2.
\]

These relations appear in [CODATA 2022, Table XXXIII](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf), published in 2025. The table and relevant sections were consulted; that does not constitute a full review of the adjustment.

Here \(a_0\) is a characteristic length scale, and \(E_{\mathrm R}\) is a positive energy scale. Neither should be relabelled as an arbitrary measured radius or as the exact ionization energy of the real atom. Within this idealized model,

\[
E_n=-\frac{E_{\mathrm R}}{n^2}.
\]

For finite proton mass in the nonrelativistic two-body problem, introduce

\[
\mu=\frac{m_em_p}{m_e+m_p}.
\]

The corresponding Coulomb length and binding-energy scales use \(\mu\) in place of \(m_e\). More precise atomic predictions require further corrections and additional physical information. The map should expose that extension rather than treat the simplest formula as exact for every observable.

### A dimensionless view

Define \(\bar\lambda_C=\hbar/(m_ec)\). Algebra applied to the preceding expressions gives

\[
\frac{a_0}{\bar\lambda_C}=\frac1\alpha,
\qquad
\frac{E_{\mathrm R}}{m_ec^2}=\frac{\alpha^2}{2}.
\]

Several named scales now visibly share one dimensionless input. This makes the dependency structure easier to inspect. It does not determine the value of \(\alpha\), and it does not derive quantum mechanics or the Coulomb interaction from that value.

The unit convention is another distinct layer. [BIPM's defining-constants reference](https://www.bipm.org/en/measurement-units/si-defining-constants) explains how exact numerical values define SI units. Selecting units in which some constants are one changes the representation, not the physical content to be explained.

### A local influence map

Holding other inputs fixed, logarithmic differentiation of the scale formulas yields:

| Output | Sensitivity to \(\alpha\) | Sensitivity to \(m_e\) |
| --- | ---: | ---: |
| \(a_0\) | \(-1\) | \(-1\) |
| \(E_{\mathrm R}\) | \(2\) | \(1\) |
| \(E_{\mathrm R}/h\) | \(2\) | \(1\) |

The last row repeats the same parameter dependence when \(h\) is fixed. This is an algebraic demonstration, not a numerical fit or experimental result. It illustrates why three output labels do not necessarily supply three independent constraints.

**Graph reading:** distinguish parameter dependencies from measurement independence. Two instruments could provide independent observations of related quantities, but the theoretical relation and shared calibration still belong in the inference model.

## 4. A local double zero in AVED

AVED's [C-0058 derivation](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/proofs/C-0058.md) provides a conditional example involving

\[
L=\ln(\mu/\mu_*).
\]

The relevant local structure has a nondegenerate double zero. To illustrate its mathematical core, assume an analytic expansion

\[
f(L)=A L^2\left(1+bL+O(L^2)\right),\qquad A>0.
\]

For nonzero \(L\) sufficiently close to zero,

\[
\frac{d\ln f}{dL}=\frac2L+b+O(L).
\]

The leading coefficient reflects the order of the zero. To interpret this expansion physically, AVED supplies additional assumptions about the scalar potential, minimizing direction and smooth behaviour near the selected scale. The pinned source also records limitations on using the local expansion farther from the expansion point.

The illustrative derivation above states analytic regularity explicitly. It does not independently establish every regularity or dynamical assumption of an AVED model, or reproduce its numerical inflation calculation.

**Graph reading:** attach the zero-order, regularity and scale-variable conditions to the mathematical edge. Attach the model assumptions to the edges connecting it to physical observables. The square in this expansion is a structural resemblance to other quadratic models; \(L\) is a logarithmic energy-scale coordinate, not physical time or an oscillator displacement.

**Negative control:** changing the zero to a different order changes the leading logarithmic derivative. Moving outside the controlled local regime requires additional terms or another calculation. Neither failure proves that the underlying field is absent.

## 5. Dynamical coupling is a different graph

In classical electromagnetism, charge and current densities enter Maxwell's equations, the resulting fields enter the force law, and the force changes matter's motion. A selected matter model relates that motion back to the sources. The equations therefore participate in a coupled system. [Feynman II.18, Table 18–1](https://www.feynmanlectures.caltech.edu/II_18.html) supplies the relevant equations; the table and surrounding discussion were consulted in extracts.

A dependency map for this system can contain feedback cycles. That does not constitute a circular proof: a model can define simultaneous dynamical relations and be solved with appropriate conditions. A proof that derives an equation from premises has a different logical role.

SEED-G should let a reader ask both “what premises justify this equation?” and “which other equations use its variables?”. Combining the two into a single untyped tree would obscure the distinction.

## What the examples establish

These examples motivate representation requirements: explicit domains, joint premises, distinct quantity roles, parameter provenance, and different relationship types. The equations alone do not establish a universal family tree or identify a minimal physical seed.

Their practical use is to construct inspectable controls, then ask whether the same representation and verification procedure works on an additional family. The controlled evaluation process is specified in [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md).

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](middle-ground-pressure-intake.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.
