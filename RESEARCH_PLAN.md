# Research Plan: AI-Assisted Performance Optimization of Pitch-Based Porous Carbon Scaffolds

**Principal Investigator:** Zizai Zhang (Baowu Group)  
**ORCID:** [0009-0001-7878-8892](https://orcid.org/0009-0001-7878-8892)  
**Domain:** Carbon Materials Engineering · Process Systems Engineering · Engineering Informatics

---

## 1. Research Objective & Problem Formulation

Pitch-based porous carbon is a cost-competitive, high-yield ($\ge 60\%$) carbon scaffold candidate for next-generation silicon–carbon (Si/C) lithium-ion battery anodes. Unlike phenolic resins or biomass-derived coconut shells, chemically crosslinked coal-tar pitch enables a **soft/hard-carbon hybrid microstructure** combining three-dimensional microporous rigidity with electronic conductivity and mechanical compliance.

However, optimizing performance across laboratory formulation and thousand-ton-per-year (1,000 t/a-class) continuous twin-screw reactive extrusion requires simultaneously satisfying mutually competing objectives:

| Objective Category | Target Property | Target Envelope | Physical Trade-Off |
|---|---|---|---|
| Pore Architecture | Total pore volume ($V_{\mathrm{pore}}$) | $0.9\text{--}1.2\ \mathrm{cm^3/g}$ | Higher porosity lowers mechanical strength exponentially |
| Pore Architecture | Micropore fraction ($f_{\mathrm{micro}}$) | $89\%\text{--}95\%$ ($>88\%$) | Sensitive to soft-carbon collapse and over-activation widening |
| Pore Architecture | Mean pore diameter ($d_p$) | $1.7\text{--}1.9\ \mathrm{nm}$ ($<1.9\ \mathrm{nm}$) | Upper limit required for nano-Si confinement & SEI control |
| Mechanical Integrity | Single-particle strength ($\sigma_p$) | $>200\ \mathrm{MPa}$ | Governed by Ryshkewitch scaling & degraded by exogenous QI |
| Electrochemical | Initial Coulombic efficiency ($\mathrm{ICE}$) | $\ge 93.5\%$ | Sensitive to pore-mouth defects, surface O, and $I_D/I_G$ |
| Electrochemical | $0.1\mathrm{C}$ discharge capacity ($Q_{\mathrm{Si/C}}$) | $1800\text{--}2200\ \mathrm{mAh/g}$ | Scales with confined Si loading inside accessible micropores |
| Full-Cell Life | Pouch-cell retention | $\ge 80\%$ @ 1400 cycles | Driven by mechanical resilience and stable SEI |
| Scale-Up Stability | Continuous batch consistency | $\mathrm{CV} \le 5\%$ (72 h run) | Amplified by high-order crosslinking kinetics & extruder RTD |

**Core Hypothesis:** Accelerating pitch-based porous carbon performance optimization with AI requires shifting from unconstrained black-box models to **four layers of verifiable, provenance-bound, physics-constrained engineering artifacts (L1–L4)**.

---

## 2. Four-Phase Research Roadmap

### Phase I — Provenance-Bound Material & Process Substrate (L1)
- **Goal:** Establish a zero-hallucination, machine-queryable engineering knowledge base uniting feedstock analytics, process windows, equipment specs, and characterization records.
- **Core Methods:**
  - Hybrid native-text + vision-OCR ingestion with explicit human-review queues for low-confidence scans and unverified tables.
  - Epistemic Provenance Contract $\mathcal{C}_i = \langle \mathrm{id}_i, \mathrm{src}_i, p_i, \mathbf{b}_i, v_i, \Delta_i \rangle$ anchoring every quantitative claim to a cryptographic hash, physical page, and spatial bounding box.
  - Two-tier privacy and IP isolation separating shareable scientific descriptors from restricted industrial records.
- **Deliverables & Gate G1:** Verified claim ledger, SQLite/MCP query API, and domain retrieval benchmark ($\text{Recall@10} = 100\%$, zero schema errors, zero sensitive-layer leaks).

### Phase II — Cross-Document Reconciliation & Reaction-Engineering Sensitivity (L2)
- **Goal:** Detect specification contradictions across heterogeneous engineering drafts *before* pilot commissioning and quantify how document-level ambiguity propagates into porous carbon microstructure.
- **Core Methods:**
  - Non-Silent Conflict Preservation: preserve incompatible parameter intervals explicitly rather than silently averaging.
  - Dimensionless sensitivity coupling: propagate metering, rotational speed, and throughput spreads through COPNA-type high-order crosslinking kinetics ($\alpha \approx 3.102$, $\beta \approx 1.428$) and starved-feed twin-screw residence-time scaling ($\tau \propto Q^{-1}N^{-\gamma}$) into Damköhler ($Da$) and crosslink-degree ($\chi$) maps.
  - Exogenous-QI feedstock audit: decouple virgin coal-tar pitch reactivity from bimodal softening-point blends and solid-adulterated high-QI fractions.
- **Deliverables & Gate G2:** Audited conflict register, deterministic & Monte Carlo sensitivity maps, and adjudicated canonical operating envelope.

### Phase III — Molecular-Descriptor Feedstock Screening & Physics-Constrained MOBO (L3)
- **Goal:** Navigate the coupled $(V_{\mathrm{pore}}, f_{\mathrm{micro}}, d_p, \sigma_p, \mathrm{ICE})$ Pareto frontier with minimal high-cost pilot trials.
- **Core Methods:**
  - Replace single-number softening-point acceptance with multi-descriptor feedstock fingerprints: $^1\mathrm{H}$-NMR aromaticity index, GPC molecular-weight distribution, ash/elemental discrimination of native vs. exogenous QI, and thermal-gravimetric devolatilization profiles.
  - Map modular twin-screw functional zones (preheating/protonation $\le 120\text{--}140\ ^\circ\mathrm{C}$, controlled ramp $\le 2\ ^\circ\mathrm{C/min}$, crosslinking $220\text{--}230\ ^\circ\mathrm{C}$, vacuum devolatilization, high-viscosity conveying) directly to residence-time distribution (RTD) and shear-heating state variables.
  - Deploy physics-constrained Multi-Objective Bayesian Optimization (MOBO) embedding analytical soft/hard-carbon hybrid $Da$ corridors and Ryshkewitch strength–porosity ceilings into Gaussian Process Expected Improvement acquisition.
  - Compile experimental roadmaps from single-source declarative JSON workflow specifications with deterministic validation gates.
- **Deliverables & Gate G3:** Recalibrated hybrid surrogate model, Pareto-feasible DoE candidate cards, and deterministic workflow roadmap.

### Phase IV — Bounded Closed-Loop Pilot Production Artifacts & Governance (L4)
- **Goal:** Sustain $\le 5\%$ batch-to-batch variance across continuous 72 h pilot campaigns while enforcing strict physical safety and human accountability boundaries.
- **Core Methods:**
  - Hierarchical soft-sensing bridging high-latency final characterization (BET, nanoindentation, pouch-cell cycling) with real-time extrusion telemetry (motor torque, barrel zone temperatures, vacuum pressure, inline NIR/FTIR crosslink index).
  - Bounded feedforward RTD compensation adjusting screw speed $N$ within PLC-enforced safety envelopes to stabilize $Da$ against measured feedstock and metering disturbances.
- **Deliverables & Gate G4:** Validated feedforward advisory module, batch-consistency drift dashboard, and hardwired PLC interlock + human engineer sign-off protocol.

---

## 3. Characterization-to-Artifact Feedback Protocol

To close the loop between material characterization and AI artifact updates without introducing unverified data, every experimental batch enters the L1 ledger through five standardized verification checkpoints:

1. **Feedstock & Crosslinker Intake:** Softening point, density, toluene/quinoline insolubles (TI/QI) + ash/PSD exogenous-QI screen, $^1\mathrm{H}$-NMR aromaticity, and crosslinker functional-group purity.
2. **Continuous Crosslinking Output:** Barrel zone temperature profile, actual throughput $Q$, screw speed $N$, specific mechanical energy (SME), vacuum devolatilization mass loss, and resin softening/gelation index.
3. **Carbonization & Activation:** Carbonization temperature ($600\text{--}1000\ ^\circ\mathrm{C}$), inert gas flow, carbon yield, Raman $I_D/I_G$, XRD $d_{002}$, XPS surface oxygen, $\mathrm{N_2}$ adsorption-desorption ($V_{\mathrm{pore}}$, $f_{\mathrm{micro}}$, $d_p$ via DFT pore-size distribution), and single-particle compressive strength ($\sigma_p$).
4. **Si/C Composite & Electrochemistry:** CVD-Si loading homogeneity, half-cell $\mathrm{ICE}$ and $0.1\mathrm{C}$ capacity, full-cell rate capability, EIS impedance, and post-cycling SEM/TEM failure analysis.
5. **Surrogate Recalibration:** Only records passing schema, mass-balance, and visual QA checks update the L3 Gaussian Process posterior and L4 soft-sensor calibration.

---

## 4. Governance & Verification Gate Matrix

| Gate | Target Layer | Mandatory Automated Check | Mandatory Human Check | Failure Policy |
|---|---|---|---|---|
| **G1** | L1 Substrate | SHA-256 hash, JSON schema, privacy scan, Recall@10 benchmark | Visual bbox audit on rendered source pages | Quarantine unverified records as `candidate` |
| **G2** | L2 Audit | Mass/stoichiometric balance & nonlinear kinetic/RTD sensitivity | Canonical specification adjudication by process lead | Block L3/L4 consumption until conflict resolved |
| **G3** | L3 Optimization | Analytical $Da$ corridor & Ryshkewitch feasibility filter; JSON schema | R&D engineer sign-off on proposed DoE batch | Reject physically infeasible proposals |
| **G4** | L4 Pilot Loop | Hardwired PLC thermal, torque, pressure & off-gas interlocks | Licensed operations engineer setpoint authorization | Immediate fallback to manual/PLC baseline |

---

## 5. Open Milestones & Reproducibility

- **Milestone M1 (Completed):** Formal theoretical framework (L1–L4), anonymized pilot empirical verification (303-page substrate + 5 audited conflicts), and reproducible Python surrogate & MOBO benchmark (`scripts/run_porous_carbon_opt_sim.py`).
- **Milestone M2 (Manuscript Submission):** Full research article submitted to *Advanced Engineering Informatics* (`manuscript_AEI.md` / `latex/manuscript_AEI.tex`).
- **Milestone M3 (Next Experimental Phase):** Pilot-scale molecular feedstock fingerprinting and multi-batch characterization dataset ingestion to recalibrate Eqs. (2)–(7) and validate L3 MOBO convergence on physical porous carbon batches.
- **Milestone M4 (Continuous Campaign Validation):** 72 h continuous twin-screw demonstration validating soft-sensor correlation and bounded feedforward batch-consistency stabilization ($\mathrm{CV} \le 5\%$).
