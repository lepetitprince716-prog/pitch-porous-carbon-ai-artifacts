# From Provenance Substrates to Bounded Closed-Loop Artifacts: A Theoretical and Empirical Study of AI-Assisted Performance Optimization for Pitch-Based Porous Carbon

**Author:** Zizai Zhang\*  
**Affiliation:** Baowu Group  
**ORCID:** [0009-0001-7878-8892](https://orcid.org/0009-0001-7878-8892)  
**Target Journal:** *Advanced Engineering Informatics* (Elsevier)  
**Article Type:** Full Length Research Article

---

## Highlights

- Proposes a four-layer AI artifact framework for porous carbon optimization.
- Formalizes an epistemic provenance contract with non-silent conflict retention.
- Audits a 303-page pilot dossier (219 claims, 100% Recall@10, 5 spec conflicts).
- Quantifies +27.0% kinetic amplification and 2.14x Damköhler error propagation.
- Physics-constrained BO lifts feasible target-box hits 3.94x over drifted DoE.

---

## Abstract

Optimizing pitch-based porous carbon scaffolds for silicon–carbon (Si/C) lithium-ion battery anodes requires navigating tightly coupled trade-offs among pore volume ($0.9\text{--}1.2\ \mathrm{cm^3/g}$), microporosity ($>88\%$), pore diameter ($<1.9\ \mathrm{nm}$), single-particle mechanical strength ($>200\ \mathrm{MPa}$), electrochemical efficiency ($\mathrm{ICE} \ge 93.5\%$), and pilot-scale batch consistency ($\mathrm{CV} \le 5\%$). Although artificial intelligence (AI) and large language models (LLMs) promise accelerated materials development, their industrial deployment frequently fails because conventional pipelines treat AI outputs as unstructured predictions rather than auditable engineering artifacts subject to epistemic and physical constraints. This study investigates the theoretical possibility space and verification boundaries of AI-assisted research and production artifacts for pitch-based porous carbon performance optimization. We introduce a four-layer artifact architecture—spanning provenance-bound knowledge substrates (L1), cross-document specification reconciliation and sensitivity audits (L2), declarative optimization workflows with physics-constrained multi-objective Bayesian optimization (L3), and bounded closed-loop pilot production advisories (L4)—governed by a formal Epistemic Provenance Contract and Artifact Trust Ladder. Empirically grounded in an anonymized 1,000 t/a-class continuous twin-screw crosslinking pilot program, our L1 substrate achieves 100% Recall@10 across 64 domain queries with 219 visually verified claims and zero sensitive-layer leaks, while L2 auditing uncovers five pre-commissioning engineering conflicts, including a 2.4 percentage-point crosslinker ratio discrepancy and a $2\times$ screw-speed limit conflict. A coupled kinetic–residence-time–Ryshkewitch surrogate study demonstrates that unreconciled specification ambiguity alone amplifies into a +26.96% crosslinker-term rate shift, a $2.144\times$ Damköhler span, a 7.88% crosslink-degree batch CV (breaching the 5% pilot ceiling), and a drop in target-box yield to 78.46%. Resolving conflicts via L1/L2 artifacts elevates simulated target-box yield to 99.48% ($\chi$ CV 3.02%), while L3 provenance- and physics-constrained optimization achieves 65.0% target-box feasible hit rates across 40 evaluations ($3.94\times$ higher than unreconciled design of experiments and +20.4% above unconstrained black-box Bayesian optimization). The results establish a rigorous engineering-informatics blueprint demarcating which AI-assisted optimization artifacts are immediately deployable, near-term realizable, or permanently human-gated.

**Keywords:** Engineering informatics; Pitch-based porous carbon; Performance optimization; AI-assisted engineering artifacts; Cross-document specification reconciliation; Physics-constrained Bayesian optimization

---

## 1. Introduction

Silicon–carbon (Si/C) composite anodes represent one of the most promising pathways toward next-generation high-energy-density lithium-ion batteries, offering gravimetric capacities exceeding $1800\ \mathrm{mAh/g}$ when nano-silicon is spatially confined within a mechanically robust porous carbon matrix [1,2]. Among competing carbon precursors, coal-tar pitch has attracted intense industrial interest over phenolic resins and biomass-derived coconut shells because of its low feedstock cost, high carbon yield ($\ge 60\%$), and tunable aromaticity [3,4]. Unlike phenolic resins—which incur high raw-material costs—or coconut-shell carbons—which suffer from natural compositional variability and low tap density ($<0.6\ \mathrm{g/cm^3}$)—chemically crosslinked coal-tar pitch (commonly via condensed polynuclear aromatic, or COPNA-type, electrophilic crosslinking) enables the synthesis of *soft/hard-carbon hybrid* porous scaffolds [5–7]. In such hybrid architectures, non-graphitizable crosslinked hard-carbon domains sustain a rigid three-dimensional microporous network that resists high-temperature pore collapse, while distributed graphitizable soft-carbon domains enhance electronic conductivity and matrix compliance.

Despite this structural potential, **optimizing the performance of pitch-based porous carbon at pilot and industrial scales remains a notoriously difficult, coupled multi-objective inverse problem**. Achieving competitive Si/C anode performance requires simultaneously satisfying mutually antagonistic targets:
1. High total pore volume ($V_{\mathrm{pore}} \in [0.9, 1.2]\ \mathrm{cm^3/g}$) to accommodate ~300% silicon volume expansion during lithiation;
2. Ultra-high microporosity ($f_{\mathrm{micro}} > 88\%$) and narrow average pore diameter ($d_p < 1.9\ \mathrm{nm}$) to restrict silicon deposition to nanoscale domains and suppress excessive solid-electrolyte interphase (SEI) formation;
3. High single-particle compressive strength ($\sigma_p > 200\ \mathrm{MPa}$) to survive electrode calendering and cyclic stress—a requirement that physically competes with high internal porosity under exponential porous-solid strength scaling [8,9];
4. High initial Coulombic efficiency ($\mathrm{ICE} \ge 93.5\%$) and long-term pouch-cell retention ($\ge 80\%$ after 1400 cycles); and
5. Strict scale-up consistency ($\le 5\%$ batch-to-batch performance variation) across continuous thousand-ton-per-year (1,000 t/a-class) production lines utilizing modular twin-screw reactive extruders.

In real industrial research and development (R&D), performance optimization does not occur inside a clean, single-table laboratory spreadsheet. Instead, feedstock chemical variability (e.g., softening-point blending and exogenous quinoline-insoluble [QI] solid adulterants), multi-stage process windows (protonation $\le 120\text{--}140\ ^\circ\mathrm{C}$, controlled ramp $\le 2\ ^\circ\mathrm{C/min}$, crosslinking at $220\text{--}230\ ^\circ\mathrm{C}$, carbonization at $600\text{--}1000\ ^\circ\mathrm{C}$, and activation), equipment design specifications, regulatory constraints, and electrochemical evaluations are scattered across hundreds of heterogeneous engineering documents, scanned equipment specs, feasibility studies, and test reports.

Recent advances in artificial intelligence (AI), including tool-augmented large language models (LLMs) [10,11], engineering knowledge graphs [12,13], and Bayesian optimization (BO) [14,15], have fueled high expectations for "AI-assisted materials R&D and smart manufacturing." However, industrial practitioners frequently encounter a sharp disconnect between laboratory demonstrations and pilot-scale engineering reality. Standard retrieval-augmented generation (RAG) pipelines silently average or hallucinate conflicting numeric specifications [16]; black-box surrogate optimizers operate blindly on unverified parameter bounds and violate physical or safety envelopes; and unstructured chat outputs cannot pass industrial design reviews or quality audits.

To bridge this gap, we argue that **the central unit of analysis in AI-assisted materials R&D and manufacturing should shift from "AI models" to "AI-assisted engineering artifacts"**—machine-verifiable, provenance-bound, domain-constrained intermediate and operational deliverables produced through human–AI collaboration. Specifically, this study addresses three foundational research questions focused on pitch-based porous carbon performance optimization:

- **RQ1 (Artifact Taxonomy & Epistemic Governance):** What structured taxonomy of AI-assisted research and production artifacts is required to span the full lifecycle of pitch-based porous carbon performance optimization, and what formal verification gates govern their trustworthiness?
- **RQ2 (Epistemic-to-Performance Coupling):** How do upstream document-level epistemic discrepancies—discovered by AI auditing in real pilot-scale engineering dossiers—propagate nonlinearly through crosslinking kinetics and twin-screw residence-time physics to degrade porous carbon pore architecture, mechanical strength, and batch consistency?
- **RQ3 (Optimization Possibility Space):** Within a physics-grounded porous carbon design space, how much sample-efficiency and target-feasibility gain can provenance-reconciled, physics-constrained AI optimization artifacts unlock compared with unreconciled experimentation and unconstrained black-box machine learning, and where do the hard epistemic and safety boundaries lie?

The main contributions of this paper are fourfold:
1. **A Four-Layer AI Artifact Architecture and Epistemic Trust Ladder** tailored to complex carbon material performance optimization, formalized through an Epistemic Provenance Contract and a Non-Silent Conflict Preservation axiom.
2. **Empirical Grounding in a Real Pilot-Scale Program**, reporting verified metrics from a 303-page heterogeneous pitch-based porous carbon dossier (219 visually verified claims, 100% Recall@10 across 64 queries, zero privacy leaks across 631 general-layer files), five pre-commissioning cross-document specification conflicts, and a deterministically verified declarative optimization workflow artifact.
3. **A Mechanistically Motivated Epistemic-to-Performance Propagation Model** coupling COPNA crosslinking kinetics (order 3.102 in crosslinker concentration), twin-screw residence-time scaling, soft/hard-carbon hybrid pore evolution, and Ryshkewitch–Duckworth mechanical strength scaling, quantitatively proving that unreconciled specification conflicts alone breach the 5% industrial batch-consistency ceiling.
4. **A Reproducible Multi-Objective Optimization Benchmark and Possibility-Space Demarcation**, demonstrating that Layer 1–3 provenance and physics constraints raise target-box feasible trial rates by $3.94\times$ over unreconciled DoE and $+20.4\%$ over unconstrained black-box GP-BO, while rigorously delineating permanently human-gated safety boundaries for Layer-4 closed-loop production.

---

## 2. Related Work and Theoretical Gap

### 2.1 Performance Optimization of Pitch-Based Porous Carbon and COPNA Crosslinking

Coal-tar pitch is a complex, polydisperse mixture of polycyclic aromatic hydrocarbons (PAHs) whose inherent thermoplasticity causes molten mesophase flow and graphitic stacking during carbonization, yielding low surface area and insufficient microporosity unless chemically stabilized [3,6]. Chemical crosslinking—pioneered through Otani's condensed polynuclear aromatic (COPNA) resin chemistry—bridges aromatic nuclei via electrophilic substitution using aldehyde- or hydroxymethyl-bearing crosslinkers under acid catalysis, locking three-dimensional covalent networks prior to pyrolysis [5,17]. Recent kinetic investigations of pitch/tar-based COPNA synthesis have revealed pronounced nonlinear reaction orders exceeding unity with respect to crosslinker concentration ($\alpha = 3.102$), aromatic feedstock concentration ($\beta = 1.428$), and stoichiometric ratio ($1.802$) [18]. Oxygen-bearing multifunctional aromatic crosslinkers further enhance electrophilic reactivity, carbon yield, and electrochemical storage capacity relative to conventional benzenedimethanol crosslinkers [19].

For Si/C battery anodes, the resulting carbon scaffold must balance seemingly contradictory microstructural attributes. High micropore volume ($>0.9\ \mathrm{cm^3/g}$) with sub-2 nm pore mouths ($<1.9\ \mathrm{nm}$) enables uniform chemical vapor deposition (CVD) of nano-silicon while preventing electrolyte penetration and continuous SEI growth [1,2]. Yet increasing total internal porosity $\phi$ exponentially weakens skeletal compressive strength according to the classical Ryshkewitch–Duckworth relation $\sigma_p = \sigma_0 \exp(-b\phi)$ [8] and cellular-solid mechanics [9]. Consequently, industrial R&D has converged on *soft/hard-carbon hybrid* pitch precursors controlled by continuous twin-screw reactive extrusion [20,21]. In starved-feed co-rotating twin-screw extruders, mean residence time $\tau$, shear dissipation, and thermal history depend sensitively on throughput $Q$, screw rotational speed $N$, and modular element geometry [22]. Any mismatch between feedstock aromaticity (or non-reactive exogenous QI solids), crosslinker metering, and extruder residence time shifts the effective crosslinking Damköhler number ($Da$), risking either under-crosslinked soft-carbon pore collapse or over-crosslinked premature gelation and barrel blockage.

### 2.2 Machine Learning and Bayesian Optimization in Porous Carbon Engineering

Data-driven modeling and active learning have shown substantial promise in accelerating porous carbon and electrode optimization. Supervised surrogates—including random forests, gradient boosting, and neural networks—have been trained to map activation temperature, activating-agent ratio, and precursor elemental composition to specific surface area, pore volume, and capacitance [23,24]. Multi-objective Bayesian optimization (MOBO) has demonstrated superior sample efficiency over grid or factorial designs in chemical reaction optimization [14] and porous electrode microstructure tailoring [25,26].

However, most ML-for-carbon studies rely on curated, small-scale laboratory datasets collected from batch tube furnaces under tightly controlled reagent purity. When ported to industrial pilot-scale continuous processing, purely data-driven black-box optimizers encounter three severe failure modes: (i) *label and specification noise*, where nominal experimental inputs recorded in engineering documents contradict actual metering or equipment limits; (ii) *extrapolation across feedstock batches*, where conventional bulk metrics (such as softening point alone) fail to distinguish virgin coal-tar pitch from blended or solid-adulterated fractions; and (iii) *unconstrained physical infeasibility*, where acquisition functions propose operating points that violate gelation, devolatilization, or mechanical strength boundaries.

### 2.3 Engineering Informatics, Tool-Augmented LLMs, and Specification Verification

Within engineering informatics and process systems engineering (PSE), recent research has begun integrating LLMs with deterministic tools, knowledge graphs, and formal verification [10–13,27]. Landmark demonstrations such as Coscientist [10] and ChemCrow [11] illustrated that tool-augmented LLMs can plan syntheses, query literature, and execute robotic or computational scripts, while warning that hallucination and safety hazards escalate sharply without deterministic grounding. In *Advanced Engineering Informatics*, LLM-assisted knowledge graph construction, design-rule checking, and patent/engineering concept extraction have emerged as active research fronts [12,13,28,31]. Similarly, process-engineering communities have explored LLMs for automated hazard analysis, flowsheet generation, and operational support [27,29].

Despite rapid progress, retrieval-augmented engineering pipelines remain vulnerable to *silent conflict resolution*: when multiple engineering documents (e.g., an equipment datasheet, a process feasibility report, and a management presentation) contain incompatible parameter values, dense vector retrieval typically returns whichever chunk has the highest cosine similarity and synthesizes a fluent but physically unverified single answer [16,30]. In high-stakes chemical materials scale-up, silently smoothing over a 2× discrepancy in reactor speed or a 2.4 wt% discrepancy in a high-order crosslinker ratio can invalidate months of porous carbon performance optimization trials.

### 2.4 Theoretical Gap

Synthesizing Sections 2.1–2.3 exposes a clear theoretical gap at the intersection of materials performance optimization and engineering informatics: **existing literature lacks an artifact-centric framework that formally links document-level epistemic provenance and conflict auditing (engineering informatics) to nonlinear reaction-engineering error propagation and multi-objective performance optimization (materials/process engineering)**. Without such a framework, organizations lack principled criteria to decide which AI-assisted optimization outputs can be trusted, how verification gates should be engineered, and where human engineering authority must remain non-delegable.

---

## 3. Theoretical Framework: Artifact Taxonomy, Epistemic Provenance Contract, and Trust Ladder

To formalize the possibility space of AI-assisted research and production artifacts for pitch-based porous carbon performance optimization, we construct a three-part theoretical framework comprising (i) a **Four-Layer Artifact Taxonomy**, (ii) a **Formal Epistemic Provenance Contract with Non-Silent Conflict Preservation**, and (iii) an **Artifact Trust Ladder** mapping physical coupling to mandatory verification gates (Fig. 1).

![Four-layer AI-assisted artifact architecture and epistemic trust ladder](figures/fig1_artifact_architecture_trust_ladder.png)  
**Fig. 1.** Four-layer AI-assisted artifact architecture and epistemic trust ladder for pitch-based porous carbon performance optimization, illustrating artifact deliverables, deterministic/physical verification gates (G1–G4), and direct performance-optimization impacts across increasing levels of physical coupling and governance strictness.

### 3.1 Four-Layer AI Artifact Taxonomy

An *AI-assisted engineering artifact* is defined as a persistent, versioned, machine-readable deliverable co-produced by AI components (vision-OCR parsers, LLM extractors, symbolic auditors, surrogate optimizers) and deterministic engineering tools, intended to inform or execute a material performance optimization decision. We partition the artifact space into four strictly ordered dependency layers (Table 1):

- **Layer 1 (L1) — Provenance-Bound Material & Process Knowledge Substrates:** Structured claims, page-indexed document maps, normalized tables, and privacy-segmented query APIs extracted from heterogeneous engineering dossiers (PDFs, scans, spreadsheets, test logs). L1 artifacts do not optimize material properties directly; they establish an auditable ground truth of target specifications, feedstock descriptors, and historical baselines.
- **Layer 2 (L2) — Cross-Document Reconciliation & Physics-Sensitivity Artifacts:** Formal conflict registers, mass-balance reconciliations, regulatory/compliance gates, and analytical sensitivity maps that test L1 facts against conservation laws and reaction-engineering scaling relations. L2 artifacts prevent epistemic discrepancies from poisoning downstream optimization.
- **Layer 3 (L3) — Declarative Optimization Workflows & Physics-Constrained Active Design Artifacts:** Single-source-of-truth workflow graphs (linking raw feedstock diagnostics, crosslinker qualification, reactor zone mapping, and characterization feedback) coupled with physics-informed multi-objective Bayesian optimization (MOBO) protocols and candidate Design-of-Experiments (DoE) cards targeting the porous carbon Pareto frontier.
- **Layer 4 (L4) — Bounded Closed-Loop Production & Consistency Artifacts:** Online feedforward compensators (e.g., adjusting twin-screw speed to stabilize $Da$ under feedstock/metering perturbations), soft sensors predicting micropore/strength drift from torque and devolatilization telemetry, and batch-consistency advisories engineered to hold continuous production within the $\le 5\%$ batch-variance ceiling.

**Table 1.** Taxonomy of AI-assisted research and production artifacts for pitch-based porous carbon performance optimization, their verification gates, empirical maturity, and governance boundaries.

| Layer | Artifact Class | Concrete Deliverables for Porous Carbon Optimization | Mandatory Verification Gate | Maturity in Present Study | Delegation / Governance Mode |
|---|---|---|---|---|---|
| **L1** | Provenance-Bound Substrate | Hybrid native/OCR corpus; bbox-verified claim ledger; SQLite/MCP query API; two-tier redaction layer | **G1:** SHA-256 integrity, schema check, visual bbox audit, benchmark Recall@10, privacy regex scan | **Empirically verified** (303 pp., 219 claims, 100% Recall@10) | Autonomous generation with deterministic G1 gate & human review queue |
| **L2** | Reconciliation & Sensitivity Audit | Cross-document conflict table; kinetic/RTD error-propagation map; mass-balance & regulatory audit | **G2:** Exact line-level citation check, stoichiometry/mass balance, high-order kinetic sensitivity test | **Empirically verified + modeled** (5 real conflicts; $2.14\times$ $Da$ span) | AI-drafted audit; engineer adjudicates canonical specification |
| **L3** | Declarative Workflow & Physics-Constrained MOBO | Single-source JSON workflow graph; soft/hard-carbon Pareto surrogates; DoE candidate cards | **G3:** Deterministic layout/rule validation; analytical $Da$ & Ryshkewitch feasibility priors | **Partial empirical (workflow) + simulated (MOBO)** | AI recommends Pareto-feasible experiments; R&D engineer approves runs |
| **L4** | Closed-Loop Pilot Production Artifacts | Feedforward RTD compensator; batch-variance ($\le 5\%$) soft sensors; anomaly advisories | **G4:** Hard PLC safety interlocks (T, P, torque, acidic off-gas) + mandatory human sign-off | **Theoretical possibility boundary** (MC simulation verified) | Advisory/bounded feedforward only; no unconstrained autonomous actuation |

### 3.2 Formal Epistemic Provenance Contract and Non-Silent Conflict Preservation

To eliminate ungrounded LLM assertions in materials optimization, every quantitative or normative fact entering L1–L3 must satisfy an **Epistemic Provenance Contract**, defined as a six-tuple:

$$\mathcal{C}_i = \langle \mathrm{id}_i,\ \mathrm{src}_i,\ p_i,\ \mathbf{b}_i,\ v_i,\ \Delta_i \rangle \tag{1}$$

where $\mathrm{id}_i$ is a persistent claim identifier; $\mathrm{src}_i$ is a cryptographic source fingerprint (SHA-256 of the immutable source artifact); $p_i \in \mathbb{Z}^+$ is the 1-based physical page or line anchor; $\mathbf{b}_i = (x_1, y_1, x_2, y_2)$ is the spatial bounding box enabling one-click visual verification on rendered source pages; $v_i \in \{\texttt{candidate\_ocr},\ \texttt{candidate\_table},\ \texttt{visually\_verified},\ \texttt{adjudicated}\}$ encodes epistemic verification status; and $\Delta_i$ is an explicit conflict-link set referencing any competing claim $\mathcal{C}_j$ governing the same engineering variable under differing scopes or values.

From Eq. (1), we state two operational axioms governing all downstream optimization artifacts:

- **Axiom 1 (Non-Silent Conflict Preservation):** *If two verified source claims $\mathcal{C}_i$ and $\mathcal{C}_j$ report incompatible values for a process or material variable $\theta$ (i.e., $|\theta_i - \theta_j| / \min(\theta_i,\theta_j) > \varepsilon_{\mathrm{tol}}$), an AI artifact must never silently overwrite, average, or select a single value without an explicit human adjudication record ($\texttt{adjudicated}$). Instead, the unreconciled interval $[\theta_{\min}, \theta_{\max}]$ must be preserved explicitly and propagated as epistemic uncertainty.*
- **Axiom 2 (Monotonic Epistemic Dependency):** *An artifact at Layer $L_k$ ($k \ge 2$) inherits the lowest verification tier of its upstream L1–$L_{k-1}$ inputs. Consequently, no physics surrogate (L3) or production compensator (L4) may claim engineering validity while consuming unreconciled ($\Delta_i \neq \emptyset$) or unverified ($\texttt{candidate}$) specification inputs.*

### 3.3 The Artifact Trust Ladder

Physical risk in continuous carbon-precursor processing increases monotonically from offline literature parsing (zero physical hazard) to closed-loop adjustment of a $230\ ^\circ\mathrm{C}$ twin-screw reactor handling acidic aromatic volatiles and crosslinkable pitch melts (high thermal-runaway and blockage hazard). The **Artifact Trust Ladder** (Fig. 1) enforces proportional verification:
- **Rung 1 (G1 — Syntactic & Visual Verifiability):** Automated hash checks, schema validation, dual-layer privacy scans, and human visual verification on rendered page crops.
- **Rung 2 (G2 — Conservation & Kinetic Sensitivity Verifiability):** Deterministic mass-balance reconciliation and dimensionless sensitivity propagation (Damköhler $Da$, residence-time scaling) exposing which document discrepancies materially threaten porous carbon performance.
- **Rung 3 (G3 — Deterministic Compilation & Physical Feasibility):** Schema-validated workflow compilation plus analytical physics priors (e.g., soft/hard-carbon crosslinking corridor and Ryshkewitch strength-porosity ceiling) pruning infeasible experimental queries.
- **Rung 4 (G4 — Hard Physical Interlocks & Non-Delegable Human Sign-Off):** Physical programmable logic controller (PLC) safety envelopes, hazardous-waste regulatory compliance sign-off, and human authorization before modifying pilot-plant setpoints.

---

## 4. Empirical Grounding: Pilot-Scale Pitch-Based Porous Carbon Case Study

To ground the theoretical framework in industrial reality rather than abstract conjecture, we analyze verified AI-assisted artifacts constructed during an anonymized **1,000 t/a-class continuous pitch-based porous carbon precursor and Si/C anode material R&D program** (hereafter *Pilot Program P*). All organizational identities, commercial suppliers, financial grants, and proprietary formulation details have been strictly anonymized while preserving exact verification statistics and engineering parameter ratios.

### 4.1 Multi-Objective Performance Optimization Targets

Pilot Program P aims to replace high-cost phenolic resins and inconsistent coconut-shell carbons with a continuous twin-screw chemically crosslinked coal-tar pitch route yielding a *soft/hard-carbon hybrid* porous carbon scaffold. Table 2 summarizes the coupled target performance envelope extracted and verified from the program's technical dossier. The optimization challenge is readily apparent: the carbon scaffold must simultaneously deliver $V_{\mathrm{pore}} \in [0.9, 1.2]\ \mathrm{cm^3/g}$, $f_{\mathrm{micro}} \in [89\%, 95\%]$, $d_p \in [1.7, 1.9)\ \mathrm{nm}$, and $\sigma_p > 200\ \mathrm{MPa}$ while meeting full-cell electrochemical targets and sustaining $\le 5\%$ batch-to-batch fluctuation over 72 h continuous pilot campaigns.

**Table 2.** Verified multi-objective performance and scale-up target envelope for pitch-based porous carbon scaffolds in Pilot Program P (anonymized program baseline).

| Performance Dimension | Key Indicator | Target Window / Threshold | Dominant Process Coupling & Trade-Off |
|---|---|---|---|
| **Pore Architecture** | Total pore volume ($V_{\mathrm{pore}}$) | $0.9\text{--}1.2\ \mathrm{cm^3/g}$ ($>0.9$) | Requires 3D crosslinked skeleton + controlled activation; trades off against $\sigma_p$ |
| **Pore Architecture** | Micropore fraction ($f_{\mathrm{micro}}$) | $89\%\text{--}95\%$ ($>88\%$) | Drops if under-crosslinked (soft-carbon collapse) or over-activated (mesopore widening) |
| **Pore Architecture** | Average pore diameter ($d_p$) | $1.7\text{--}1.9\ \mathrm{nm}$ ($<1.9\ \mathrm{nm}$) | Upper bound critical for nanoscale Si confinement and SEI suppression |
| **Mechanical Integrity** | Single-particle strength ($\sigma_p$) | $>200\ \mathrm{MPa}$ | Decays exponentially with internal porosity $\phi$ (Ryshkewitch scaling); degrades with exogenous QI |
| **Si/C Anode Performance** | Initial Coulombic efficiency ($\mathrm{ICE}$) | $\ge 93.5\%$ | Sensitive to pore-mouth confinement, surface oxygen residues, and defect ratio ($I_D/I_G$) |
| **Si/C Anode Performance** | 0.1C discharge capacity ($Q_{\mathrm{Si/C}}$) | $1800\text{--}2200\ \mathrm{mAh/g}$ ($\ge 1800$) | Scales with confined Si loading inside accessible micropore volume |
| **Full-Cell Durability** | Pouch-cell cycle retention | $\ge 80\%$ after 1400 cycles | Governed by mechanical fracture resistance and stable SEI |
| **Continuous Pilot Scale-Up** | Continuous capacity & consistency | $\ge 1000\ \mathrm{t/a}$ (72 h run); batch CV $\le 5\%$ | Highly sensitive to feedstock variation, crosslinker stoichiometry, and twin-screw RTD |

### 4.2 Layer-1 Empirical Artifact: Provenance-Bound Knowledge Substrate

The program's master technical dossier comprised a **303-page heterogeneous PDF** encompassing 12 primary technical sections and 19 flat appendices, of which 123 pages lacked extractable native text (scanned documents, tables, and 23 landscape-oriented engineering attachments). A hybrid multi-channel ingestion pipeline executed native extraction across all 303 pages and vision-OCR across 141 selected scan/low-confidence pages (0 failures), selecting 171 native-dominant pages, 130 OCR-dominant pages, and 2 near-blank pages, while flagging 53 low-confidence hybrid pages into an explicit human review queue and isolating 223 automatically parsed tables as `candidate_unverified` rather than silently promoting unverified OCR tables into truth (Fig. 2a).

Crucially, 219 core engineering, process-window, indicator, and risk facts were extracted into schema-validated JSONL records (`0` schema errors) and subjected to 100% page-crop visual verification (`visually_verified = 219/219`), each anchored to its physical page and bounding box per Eq. (1). All records were indexed into a deterministic SQLite database (10,866 chunks) exposed via a Model Context Protocol (MCP) tool interface with strict two-tier access control: automated privacy scanning across 631 general-layer files detected `0` sensitive-pattern leaks, and permission auditing across 1,824 restricted-layer files recorded `0` violations. Evaluated against a 64-question domain benchmark spanning process windows, material/battery metrics, capacity, risks, and specification conflicts, the L1 substrate achieved **64/64 (100.0%) Claim Recall@10**, **64/64 (100.0%) Page Recall@10**, and **64/64 (100.0%) Joint Recall**, passing all 13 deterministic acceptance gates (`status: pass_with_review_queue`).

![Empirical grounding from pilot-scale porous carbon project](figures/fig2_empirical_grounding_reconciliation.png)  
**Fig. 2.** Empirical grounding from Pilot Program P: (a) Layer-1 hybrid extraction, visual verification, review-queue isolation, and 64-query retrieval benchmark profile across the 303-page engineering dossier; (b) Layer-2 relative discrepancy magnitudes across five audited cross-document engineering conflicts (C1–C5), highlighting the nonlinear kinetic amplification (+27.0%) of a seemingly modest +8.0% crosslinker ratio shift relative to the 5% industrial batch-consistency ceiling.

### 4.3 Layer-2 Empirical Artifact: Pre-Commissioning Cross-Document Conflict Audit

Deploying AI-assisted cross-document reconciliation across five heterogeneous engineering documents—an anonymized Feasibility Study Part I (`Doc-FS1`), Feasibility Study Part II (`Doc-FS2`), Alternate-Scope Feasibility Draft (`Doc-FS0`), Twin-Screw Extruder Technical Specification (`Doc-EQ`), and Technical Briefing (`Doc-TB`)—uncovered **five concrete, previously unreconciled engineering conflicts (C1–C5)** prior to pilot commissioning (Table 3, Fig. 2b).

**Table 3.** Five real pre-commissioning cross-document engineering conflicts uncovered by Layer-2 AI reconciliation in Pilot Program P (anonymized document anchors).

| Conflict ID | Engineering Parameter | Competing Document Values | Relative Spread | Direct Physical / Optimization Consequence |
|---|---|---|---|---|
| **C1** | Twin-screw max rotational speed ($N_{\max}$) | `Doc-FS1`: $200\ \mathrm{rpm}$ (160 kW motor) vs. `Doc-EQ`: $400\ \mathrm{rpm}$ (power unspecified) | **+100.0%** ($2.0\times$) | Alters minimum residence-time boundary $\tau_{\min}$ and viscous shear-heating window inside the crosslinking zone |
| **C2** | Total precursor feed rate ($Q$) | `Doc-FS1` process narrative: $185\ \mathrm{kg/h}$ vs. `Doc-FS1` annualized mass table (7,200 h): $137.5\ \mathrm{kg/h}$ vs. `Doc-EQ`: $>150\ \mathrm{kg/h}$ | **+34.5%** | Directly shifts extruder fill degree and mean residence time $\tau \propto 1/Q$ by $-25.7\%$ |
| **C3** | Crosslinker mass fraction ($w_{\mathrm{XL}}$) | `Doc-EQ` lower-bound ratio: $30.0\%$ vs. `Doc-FS1` mass table: $30.3\%$ vs. `Doc-FS1` hourly feed: $32.4\%$ (plus ambiguous $25\%$ reference in `Doc-TB`) | **+8.0%** (2.4 wt% gap) | Under COPNA reaction order $\alpha=3.102$, amplifies nonlinearly to **+26.96%** crosslinker-term rate shift (+20.79% net isothermal) |
| **C4** | Precursor / process yield basis | `Doc-FS1` target metric: $\ge 60\%$ vs. `Doc-FS1` mass table output/input: $970/990 = 98\%$ | **+63.3%** | Conflates post-carbonization carbon yield with wet precursor mass retention; corrupts mass-balance and cost surrogates |
| **C5** | Unit-scope CAPEX & revenue baseline | `Doc-FS0` (precursor + carbonization): +11.9% CAPEX / +18.5% revenue vs. `Doc-FS2` (precursor only) | **+11.9%** | Scope mismatch; cannot be merged without decomposing unit-level asset boundaries |

In addition to numeric conflicts, L2 auditing exposed two critical **qualitative performance-limiting blind spots** in feedstock and crosslinker qualification:
1. **Exogenous QI Adulteration in Blended Pitch Feedstocks:** Conventional industrial procurement often specifies coal-tar pitch solely by softening point (SP $70\text{--}80\ ^\circ\mathrm{C}$ or $110\ ^\circ\mathrm{C}$ class) and bulk QI. AI synthesis of feedstock sourcing anomalies identified two deceptive blending modes: (i) bimodal SP blending (high-SP + low-SP fractions yielding apparent target SP with abnormal molecular-weight distributions), and (ii) solid-adulterated pitches (low-SP pitch doped with spent graphite/anode fines, pushing QI $>20\%$). Unlike native reactive aromatic resins, exogenous solid QI does not participate in electrophilic crosslinking and acts as stress-concentrating flaws that severely degrade porous carbon single-particle strength $\sigma_p$ and microporosity.
2. **Modular Screw-Zone Ambiguity and Hazardous-Waste Compliance:** Neither `Doc-FS1` nor `Doc-EQ` explicitly mapped the four physical reaction stages (preheating/protonation $\le 120\text{--}140\ ^\circ\mathrm{C}$, controlled crosslinking at $220\text{--}230\ ^\circ\mathrm{C}$, multi-stage vacuum devolatilization, and high-viscosity conveying) onto exact barrel-length $L/D$ zones, while regulatory cross-checking flagged that cross-provincial point-to-point exemption prerequisites for aromatic by-product crosslinkers were not yet satisfied—a non-technical gate capable of invalidating the entire formulation baseline.

### 4.4 Layer-3 Empirical Artifact: Declarative Workflow Compilation

To translate these heterogeneous findings into an actionable R&D roadmap without introducing manual transcription drift, a Layer-3 declarative workflow artifact was authored as a single-source-of-truth JSON specification coupling feedstock diagnostics, crosslinker compliance/qualification, twin-screw modular zone verification, and structure–property feedback loops. A deterministic compiler rendered the JSON specification into a standalone interactive engineering roadmap subject to 9 deterministic geometric and readability checks (0 errors, 0 warnings) and automated multi-viewport visual verification across four desktop resolutions ($1440\times 900$ to $2048\times 1320$, minimum projected font size $7.9\ \mathrm{px} \ge 6.0\ \mathrm{px}$ threshold, zero overflow). Rather than acting as a static slide, this declarative artifact provides a machine-auditable control plane into which future active-learning DoE nodes can be directly bound.

---

## 5. Quantitative Analysis: Epistemic-to-Performance Propagation and Optimization Possibility Space

While Section 4 established that L1–L2 AI artifacts uncover concrete specification conflicts in real pilot dossiers, an essential scientific question remains (RQ2 and RQ3): **do these document-level epistemic discrepancies meaningfully impair pitch-based porous carbon performance optimization, and how much tangible gain do provenance- and physics-grounded AI artifacts unlock?**

To answer these questions rigorously without making unsubstantiated wet-lab claims, we construct a **reproducible, mechanistically motivated parametric surrogate model** calibrated to literature scaling laws (COPNA reaction kinetics, starved-feed twin-screw RTD scaling, and Ryshkewitch–Duckworth porous-solid mechanics) and Pilot Program P's verified target envelope. All equations, parameters, Monte Carlo seeds, and optimization loops are deterministic and openly reproducible via the accompanying Python script (`run_porous_carbon_opt_sim.py`).

### 5.1 Coupled Physics-Informed Porous Carbon Surrogate Model

#### 5.1.1 Nonlinear Crosslinking Kinetics and Twin-Screw Damköhler Scaling

Drawing on reported COPNA-type pitch crosslinking kinetics where the reaction rate exhibits high-order dependence on crosslinker concentration ($\alpha = 3.102$) and aromatic pitch concentration ($\beta = 1.428$) [18], the isothermal reaction rate relative to nominal crosslinker mass fraction $w_{\mathrm{XL},0} = 0.30$ is expressed as:

$$\frac{r(w_{\mathrm{XL}})}{r(w_{\mathrm{XL},0})} = \left(\frac{w_{\mathrm{XL}}}{w_{\mathrm{XL},0}}\right)^{3.102} \left(\frac{1 - w_{\mathrm{XL}}}{1 - w_{\mathrm{XL},0}}\right)^{1.428} \tag{2}$$

In a starved-feed co-rotating twin-screw reactive extruder, mean residence time scales inversely with mass throughput $Q$ and sublinearly with screw speed $N$ as $\tau \propto Q^{-1} N^{-\gamma}$ (with typical starved-feed exponent $\gamma = 0.40$ [22]). Defining the dimensionless crosslinking Damköhler number $Da = k_{\mathrm{eff}}(T, w_{\mathrm{XL}})\,\tau(Q, N)$ referenced to nominal pilot conditions ($w_{\mathrm{XL},0} = 0.30$, $N_0 = 260\ \mathrm{rpm}$, $Q_0 = 150\ \mathrm{kg/h}$, $T_0 = 225\ ^\circ\mathrm{C}$, $Da_{\mathrm{ref}} = 1.05$, $E_a = 65\ \mathrm{kJ/mol}$), the effective crosslink conversion modulated by non-reactive exogenous solid QI fraction ($\mathrm{QI}_{\mathrm{exog}}$) is modeled as:

$$\chi = \left(1 - e^{-Da}\right)\cdot \mathrm{clip}\!\left(1 - \eta_{\mathrm{QI}}\,\mathrm{QI}_{\mathrm{exog}},\ 0.55,\ 1.0\right), \quad \eta_{\mathrm{QI}} = 1.35 \tag{3}$$

Here, $\chi \in (0, 1)$ governs the **soft/hard-carbon hybrid microstructure**: the optimal hybrid corridor ($\chi \in [0.55, 0.75]$, centered near $\chi_{\mathrm{opt}} = 0.65$) balances non-graphitizable 3D crosslinked hard-carbon pore support with compliant, conductive soft-carbon domains. Values below $\chi = 0.55$ enter a *soft-carbon collapse regime* prone to mesophase coalescence and micropore loss during carbonization, whereas values above $\chi = 0.75$ approach *over-gelation and screw-channel plugging* accompanied by skeletal embrittlement.

#### 5.1.2 Microstructure-to-Performance Mapping and Strength–Porosity Trade-Off

Let $\xi_{\mathrm{act}} \in [0, 1]$ denote normalized activation severity and $T_{\mathrm{carb}} \in [600, 1000]\ ^\circ\mathrm{C}$ denote carbonization final temperature. Defining the hybrid structural retention factor $H(\chi) = \exp\!\left[-\left((\chi - 0.65)/0.23\right)^2\right]$, total pore volume $V_{\mathrm{pore}}$ ($\mathrm{cm^3/g}$), average pore diameter $d_p$ ($\mathrm{nm}$), and micropore fraction $f_{\mathrm{micro}}$ ($\%$) capture the coupled competing effects of skeleton stabilization, thermal shrinkage, and pore widening:

$$V_{\mathrm{pore}} = (0.48 + 0.74\,\xi_{\mathrm{act}})\,(0.55 + 0.50\,H(\chi))\,\left[1 - 0.14\left(\frac{T_{\mathrm{carb}} - 750}{250}\right)\right] \tag{4}$$

$$d_p = 1.28 + 0.78\,\xi_{\mathrm{act}}^{1.35} + 0.26\,(1 - H(\chi)) - 0.08\left(\frac{T_{\mathrm{carb}} - 800}{200}\right) \tag{5}$$

$$f_{\mathrm{micro}} = 94.2 - 16.5\max(\xi_{\mathrm{act}} - 0.62, 0)^{1.6} - 22.0(\chi - 0.64)^2 - 14.0\,\mathrm{QI}_{\mathrm{exog}} + 1.8\left(\frac{T_{\mathrm{carb}} - 800}{200}\right) \tag{6}$$

Single-particle compressive strength $\sigma_p$ ($\mathrm{MPa}$) obeys the Ryshkewitch–Duckworth exponential porosity law [8], with internal porosity fraction $\phi = \rho_s V_{\mathrm{pore}} / (1 + \rho_s V_{\mathrm{pore}})$ ($\rho_s = 1.95\ \mathrm{g/cm^3}$):

$$\sigma_p = \sigma_{\mathrm{skel}}(\chi, \mathrm{QI}_{\mathrm{exog}})\,\exp(-b\,\phi), \quad \sigma_{\mathrm{skel}} = 1320\left(0.62 + 0.42\,e^{-\left(\frac{\chi - 0.66}{0.22}\right)^2}\right)(1 - 1.25\,\mathrm{QI}_{\mathrm{exog}}) \tag{7}$$

with $b = 2.68$. Finally, Si/C composite initial Coulombic efficiency ($\mathrm{ICE}$, $\%$) and 0.1C discharge capacity ($Q_{\mathrm{Si/C}}$, $\mathrm{mAh/g}$) are coupled to micropore confinement ($d_p \le 1.9\ \mathrm{nm}$), accessible pore volume, and exogenous QI defects. A candidate operating point is classified as **target-box feasible** if and only if all five material/electrochemical constraints in Table 2 are simultaneously satisfied ($V_{\mathrm{pore}} \in [0.90, 1.20]\ \mathrm{cm^3/g}$, $f_{\mathrm{micro}} \ge 88\%$, $d_p < 1.90\ \mathrm{nm}$, $\sigma_p > 200\ \mathrm{MPa}$, $\mathrm{ICE} \ge 93.5\%$).

### 5.2 Deterministic and Monte Carlo Epistemic-to-Performance Propagation

Evaluating Eq. (2) directly across the audited crosslinker conflict C3 ($w_{\mathrm{XL}} = 30.0\%$ vs. $32.4\%$) confirms severe nonlinear amplification:
- The crosslinker concentration factor alone shifts by $(0.324/0.300)^{3.102} = 1.2696$ (**+26.96%**);
- Incorporating simultaneous aromatic pitch dilution $(0.676/0.700)^{1.428} = 0.9514$ yields a net isothermal reaction-rate jump of **+20.79%** ($1.2079\times$).
- Compounded with the audited twin-screw speed conflict C1 ($400$ vs. $200\ \mathrm{rpm}$, $\tau$ factor $0.7579$) and throughput conflict C2 ($185$ vs. $137.5\ \mathrm{kg/h}$, $\tau$ factor $0.7432$), the dimensionless crosslinking Damköhler number $Da$ spans **`0.7166` to `1.5367`—a `2.144×` factor**—solely across the unreconciled engineering specification box (Fig. 3a).

To quantify the downstream impact on porous carbon quality and pilot batch consistency, we ran a $N = 10{,}000$ Monte Carlo propagation study (fixed seed `2026`) comparing three operational regimes (Table 4, Fig. 3b–c):
1. **Unreconciled Baseline:** Samples $w_{\mathrm{XL}} \in [30.0, 32.4]\%$, $N \in [200, 400]\ \mathrm{rpm}$, and $Q \in [137.5, 185.0]\ \mathrm{kg/h}$ reflecting the real pre-audit ambiguity, together with unscreened exogenous QI variability.
2. **L1+L2 Provenance-Reconciled Regime:** Enforces canonical reconciled specifications ($w_{\mathrm{XL}} = 30.2 \pm 0.45\%$, $N = 260 \pm 10\ \mathrm{rpm}$, $Q = 150 \pm 4.5\ \mathrm{kg/h}$) and feedstock QI screening ($\mathrm{QI}_{\mathrm{exog}} \approx 2.5 \pm 0.8\%$).
3. **L3/L4 Physics-Guided Feedforward Compensated Regime:** Applies an analytical feedforward control artifact adjusting twin-screw speed $N_{\mathrm{cmd}} = 260\,[r_{\mathrm{rel}}(w_{\mathrm{XL}})\,(150/Q)]^{1/\gamma}$ (bounded within safe PLC limits $[160, 380]\ \mathrm{rpm}$) to stabilize $Da$ against real-time metering and throughput disturbances.

![Epistemic-to-performance propagation in pitch-based porous carbon](figures/fig3_epistemic_to_performance_propagation.png)  
**Fig. 3.** Nonlinear epistemic-to-performance propagation in pitch-based porous carbon optimization ($N=10{,}000$ Monte Carlo runs): (a) dimensionless crosslink degree $\chi$ operating contour showing how the audited unreconciled specification box (red dashed) spans from soft-carbon collapse toward gelation risk, whereas the L2 reconciled window (green) locks onto the hybrid core; (b) fundamental $V_{\mathrm{pore}}$–$\sigma_p$ Ryshkewitch Pareto trade-off comparing under-crosslinked, optimal soft/hard-carbon hybrid, and over-crosslinked/QI-contaminated trajectories against the target performance box; (c) batch-to-batch CV (%) versus the 5% industrial pilot consistency ceiling, demonstrating CV reduction and target-box yield recovery from 78.46% to 99.48% (L2) and 100.0% (L3/L4).

**Table 4.** Monte Carlo ($N=10{,}000$) performance consistency and feasibility comparison across unreconciled, L1+L2 reconciled, and L3/L4 physics-compensated regimes.

| Indicator | Unreconciled Baseline (Mean $\pm$ SD / CV) | L1+L2 Reconciled (Mean $\pm$ SD / CV) | L3/L4 Feedforward Compensated (Mean $\pm$ SD / CV) | Pilot Target / Limit |
|---|---|---|---|---|
| Damköhler Number ($Da$) | $1.040 \pm 0.137$ (**13.19%**) | $1.068 \pm 0.053$ (**4.98%**) | $1.050 \pm 0.005$ (**0.45%**) | Process stability driver |
| Crosslink Degree ($\chi$) | $0.622 \pm 0.049$ (**7.88%**) | $0.634 \pm 0.019$ (**3.02%**) | $0.628 \pm 0.007$ (**1.14%**) | $\le 5\%$ CV ceiling |
| Total Pore Volume ($V_{\mathrm{pore}}$, $\mathrm{cm^3/g}$) | $0.929 \pm 0.041$ (**4.40%**) | $0.949 \pm 0.018$ (**1.88%**) | $0.950 \pm 0.010$ (**1.10%**) | $0.90\text{--}1.20$; CV $\le 5\%$ |
| Single-Particle Strength ($\sigma_p$, $\mathrm{MPa}$) | $230.0 \pm 8.3$ (**3.62%**) | $231.5 \pm 3.9$ (**1.67%**) | $231.3 \pm 3.2$ (**1.39%**) | $>200\ \mathrm{MPa}$; CV $\le 5\%$ |
| Micropore Fraction ($f_{\mathrm{micro}}$, $\%$) | $93.93 \pm 0.34$ (0.36%) | $94.00 \pm 0.16$ (0.17%) | $94.01 \pm 0.14$ (0.15%) | $>88\%$ |
| Mean Pore Diameter ($d_p$, $\mathrm{nm}$) | $1.705 \pm 0.037$ (2.17%) | $1.693 \pm 0.019$ (1.13%) | $1.693 \pm 0.012$ (0.68%) | $<1.90\ \mathrm{nm}$ |
| Predicted Si/C Capacity ($Q_{\mathrm{Si/C}}$, $\mathrm{mAh/g}$) | $1951.9 \pm 42.2$ (2.16%) | $1971.7 \pm 17.6$ (0.89%) | $1972.7 \pm 11.4$ (0.58%) | $\ge 1800\ \mathrm{mAh/g}$ |
| Soft-Carbon Collapse Risk ($\chi < 0.55$) | **7.03%** | **0.00%** | **0.00%** | $0\%$ desired |
| **Target-Box Feasible Yield** | **78.46%** | **99.48%** | **100.00%** | Maximize ($\to 100\%$) |

The quantitative insight is unambiguous: **even before hardware wear or ambient thermal drift enters the pilot line, unreconciled specification ambiguity alone drives crosslink-degree batch CV to 7.88% (violating the 5% industrial limit), induces a 7.03% soft-carbon collapse risk, and rejects 21.54% of simulated batches outside the multi-objective target box**. Merely resolving document conflicts via L1+L2 AI artifacts cuts $\chi$ CV by 61.7% (to 3.02%), halves $V_{\mathrm{pore}}$ CV (4.40% $\to$ 1.88%) and $\sigma_p$ CV (3.62% $\to$ 1.67%), eliminates collapse/gelation excursions, and lifts target-box yield by +21.02 percentage points to **99.48%**. Layer 3/4 physics-guided feedforward compensation further compresses $Da$ CV to 0.45% and $V_{\mathrm{pore}}$ CV to 1.10%, providing substantial operating headroom for real-world continuous 72 h runs.

### 5.3 Multi-Objective Optimization Benchmark: Quantifying L3 Artifact Value

To evaluate the near-term possibility space of Layer-3 active optimization artifacts (RQ3), we benchmarked three experimental-campaign regimes across the 4-dimensional porous carbon design space $(w_{\mathrm{XL}} \in [24, 36]\ \mathrm{wt\%},\ N \in [180, 400]\ \mathrm{rpm},\ \xi_{\mathrm{act}} \in [0.25, 0.90],\ T_{\mathrm{carb}} \in [650, 980]\ ^\circ\mathrm{C})$ over 40 sequential evaluations averaged across 20 independent random seeds (6 initial trials + 34 adaptive trials; Table 5, Fig. 4):
1. **Unreconciled Random/Grid DoE (with Specification Drift):** Standard space-filling screening contaminated by unresolved crosslinker/throughput/QI specification drift.
2. **Reconciled Black-Box GP-BO:** Standard Gaussian Process Bayesian optimization (Expected Improvement acquisition) running on reconciled L2 bounds without physical priors.
3. **Provenance + Physics-Constrained BO Artifact (L1–L3):** Combines L2 reconciled bounds with an analytical physics-feasibility prior encoding the soft/hard-carbon hybrid $Da$ corridor and moderate-activation micropore window to bias both initialization and Expected Improvement acquisition.

![Multi-objective optimization benchmark for porous carbon artifacts](figures/fig4_mobo_artifact_possibility_benchmark.png)  
**Fig. 4.** Simulated multi-objective performance optimization benchmark across 20 random seeds ($\pm 1$ SD shaded bands) over 40 sequential evaluations: (a) best composite porous carbon performance utility trajectory; (b) cumulative count of trials landing simultaneously inside the five-constraint target performance box ($V_{\mathrm{pore}} \in [0.9, 1.2]\ \mathrm{cm^3/g}$, $f_{\mathrm{micro}} \ge 88\%$, $d_p < 1.9\ \mathrm{nm}$, $\sigma_p > 200\ \mathrm{MPa}$, $\mathrm{ICE} \ge 93.5\%$).

**Table 5.** Multi-objective optimization benchmark across 20 independent seeds (40 experimental evaluations per seed).

| Optimization Regime | Best Utility @ Iter 15 | Final Best Utility @ Iter 40 (Mean $\pm$ SD) | Cumulative Target-Box Feasible Hits / 40 (Mean $\pm$ SD) | Target-Box Feasible Hit Rate (%) | Gain vs. Unreconciled DoE |
|---|---|---|---|---|---|
| Unreconciled Random/Grid DoE (Spec Drift) | $0.7509$ | $0.7663 \pm 0.0205$ | $6.6 \pm 2.48$ | **16.5%** | $1.00\times$ (Baseline) |
| Reconciled Black-Box GP-BO (No Physics Prior) | $0.7962$ | $0.8116 \pm 0.0043$ | $21.6 \pm 2.03$ | **54.0%** | $3.27\times$ |
| **Provenance + Physics-Constrained BO (L1–L3)** | **$0.7979$** | **$0.8136 \pm 0.0046$** | **$26.0 \pm 2.10$** | **65.0%** | **$3.94\times$** |

Two critical engineering-informatics findings emerge from Fig. 4 and Table 5:
- **Reconciliation dominates ceiling performance:** Removing specification drift via L1+L2 artifacts lifts final composite utility from $0.7663$ to $>0.811$ and reduces run-to-run variance by nearly $5\times$ (SD $0.0205 \to 0.0043$), proving that no downstream optimization algorithm can compensate for unverified upstream engineering specifications.
- **Physics priors dramatically improve pilot sample efficiency:** Although unconstrained black-box GP-BO eventually approaches a similar peak utility ($0.8116$ vs. $0.8136$) after ~20 iterations, **the provenance + physics-constrained L3 artifact delivers 26.0 feasible target-box trials out of 40 (65.0% hit rate), compared with 21.6 (54.0%, +20.4% relative gain) for black-box GP-BO and 6.6 (16.5%, $3.94\times$ gain) for unreconciled DoE**, with the widest advantage occurring in the costly first 10 pilot trials (Fig. 4a–b). Because each pilot-scale pitch crosslinking, carbonization, activation, CVD-Si deposition, and pouch-cell cycle campaign costs weeks of laboratory/pilot throughput, avoiding infeasible trials in the first 10–15 iterations represents decisive industrial value.

---

## 6. Discussion: Possibility Boundaries, Governance Implications, and Limitations

### 6.1 Demarcating the Possibility Space of AI-Assisted Porous Carbon Artifacts

Synthesizing our empirical evidence (Section 4) and quantitative propagation/optimization results (Section 5) enables a rigorous demarcation of what AI-assisted artifacts can—and cannot—reliably accomplish in pitch-based porous carbon performance optimization:

1. **Immediately Deployable & High-ROI Artifacts (L1–L2):** Provenance-bound knowledge substrates with visual bounding-box audits and non-silent cross-document conflict registers require *zero* new wet-lab experiments yet yield immediate, high-leverage reductions in epistemic error. In Pilot Program P, catching five pre-commissioning discrepancies—particularly the $2\times$ screw-speed conflict, $+34.5\%$ throughput gap, and $+26.96\%$ nonlinear crosslinker-rate amplification—prevents systematic misinterpretation of early porous carbon characterization batches.
2. **Near-Term Realizable Artifacts with Physics Grounding (L3):** Declarative workflow graphs compiled under deterministic verification gates are already deployable, while physics-constrained MOBO DoE cards represent the highest-value next-stage artifact once initial kilogram-to-pilot characterization datasets ($N_2$ adsorption-desorption isotherms, Raman $I_D/I_G$, single-particle nanoindentation/compression, and Si/C half-cell ICE) begin populating the L1 ledger. Crucially, L3 artifacts should *not* rely on naive bulk pitch softening point alone; they must ingest molecular-level feedstock descriptors (e.g., $^1\mathrm{H}$-NMR aromaticity index, GPC molecular-weight distribution, and ash/elemental discrimination of native vs. exogenous QI) to generalize across variable coal-tar pitch supplies.
3. **Epistemically Bounded & Human-Gated Artifacts (L4):** While Monte Carlo analysis confirms that physics-guided feedforward RTD compensation can theoretically compress batch CV well below the 5% ceiling ($1.10\%$ in $V_{\mathrm{pore}}$, $1.39\%$ in $\sigma_p$), **fully autonomous closed-loop actuation on continuous pitch-crosslinking extruders remains strictly bounded by three hard barriers**:
   - *Unmodeled multiphase non-stationarity:* Acidic devolatilization foaming, localized gel adhesion on kneading blocks, and screw wear create non-stationary regimes absent from training distributions;
   - *Measurement latency:* Direct verification of final porous carbon targets (BET micropore volume, single-particle strength, and 1400-cycle pouch-cell retention) lags twin-screw extrusion by days to months, requiring hierarchical intermediate soft-sensors (melt torque, inline FTIR/NIR crosslink index, char yield) rather than naive end-to-end closed-loop control;
   - *Non-delegable safety and regulatory accountability:* High-temperature corrosive off-gas sealing, over-torque protection, and hazardous-waste transport compliance must remain enforced by hardwired PLC interlocks and licensed engineering sign-off (Gate G4).

### 6.2 Generalizability Beyond Pitch-Based Porous Carbon

Although grounded in coal-tar pitch porous carbon, the proposed four-layer artifact framework and Epistemic Provenance Contract generalize naturally to other multi-stage, specification-intensive process industries—including hard-carbon sodium-ion anodes, cathode precursor co-precipitation, reactive polymer compounding, and specialty ceramic sintering—wherever nonlinear reaction/sintering kinetics couple tightly to continuous equipment RTD and multi-objective microstructure trade-offs. The overarching informatics principle is invariant: **epistemic hygiene (L1–L2) is not an administrative prelude to AI optimization; it is a physical determinant of achievable material consistency**.

### 6.3 Methodological Limitations

Several limitations of this study must be stated transparently to calibrate reader expectations and guide future research:
1. **Parametric Surrogate vs. Pilot Wet-Lab Validation:** The numerical propagation and MOBO benchmarks in Section 5 employ a mechanistically motivated parametric surrogate grounded in literature COPNA kinetic exponents, twin-screw RTD scaling, and Ryshkewitch strength physics rather than closed-loop wet-lab experimental trials from the commissioned pilot line. Absolute property values (e.g., exact strength prefactors or capacity intercepts) will require empirical recalibration as pilot-scale characterization data become available; however, the *structural conclusions*—nonlinear amplification of crosslinker-ratio ambiguity under reaction order $\alpha > 3$, sensitivity of $Da$ to unreconciled RPM/throughput limits, and sample-efficiency gains from physics-constrained priors—are governed by fundamental scaling laws rather than fitted curve details.
2. **Single-Program Empirical Grounding:** The L1–L2 empirical statistics (303-page dossier, 64-query benchmark, 5 engineering conflicts) derive from a single industrial pilot program. Cross-program benchmarking across multiple carbon-material and chemical-engineering pilot lines is needed to establish broader statistical distributions of specification-conflict prevalence and review-queue effort.
3. **Human-Factor Cost of Visual Verification:** Achieving 100% visual verification across 219 structured claims and triaging 53 low-confidence OCR pages requires structured domain-engineer review time. Quantifying the exact cost-benefit break-even between human verification effort and prevented pilot-batch scrappage remains an important direction for future socio-technical engineering-informatics studies.

---

## 7. Conclusion

This study examined the theoretical foundations, empirical realities, and quantitative possibility space of AI-assisted research and production artifacts for pitch-based porous carbon performance optimization. Moving beyond generic, model-centric rhetoric, we formalized a **Four-Layer AI Artifact Architecture** governed by an **Epistemic Provenance Contract**, a **Non-Silent Conflict Preservation axiom**, and an **Artifact Trust Ladder** (Gates G1–G4).

Empirical deployment on an anonymized 1,000 t/a-class continuous twin-screw porous carbon pilot program verified that Layer-1 provenance substrates can deliver 100% Recall@10 across heterogeneous scanned dossiers with zero privacy leaks, while Layer-2 cross-document reconciliation exposes severe pre-commissioning conflicts—including a $2\times$ screw-speed ceiling discrepancy, a $+34.5\%$ throughput gap, and a 2.4 wt% crosslinker-ratio discrepancy—before feedstock enters the reactor. Coupled kinetic–RTD–Ryshkewitch numerical analysis demonstrated that these unreconciled document conflicts propagate nonlinearly into a $+26.96\%$ crosslinker-term reaction-rate shift, a $2.144\times$ Damköhler number span, a $7.88\%$ crosslink-degree batch CV (breaching the 5% industrial pilot limit), and a drop in multi-objective target-box yield to $78.46\%$. Resolving conflicts via L1+L2 artifacts restores simulated target-box yield to $99.48\%$ ($\chi$ CV $3.02\%$), while Layer-3 provenance- and physics-constrained Bayesian optimization increases feasible target-box hit rates to $65.0\%$ ($3.94\times$ above unreconciled DoE and $+20.4\%$ above unconstrained black-box GP-BO).

Collectively, these findings demonstrate that the true frontier of AI-assisted materials performance optimization lies not in unconstrained autonomous agents, but in **verifiable, physics-grounded engineering artifacts** that enforce epistemic rigor upstream, accelerate Pareto-feasible discovery midstream, and respect hard physical and human-governance boundaries downstream.

---

## CRediT Authorship Contribution Statement

**Zizai Zhang:** Conceptualization, Methodology, Formal analysis, Software, Investigation, Validation, Visualization, Writing – original draft, Writing – review & editing.

## Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Data and Code Availability

All anonymized simulation scripts, deterministic parameter configurations, and reproducible benchmark summary tables supporting the quantitative analyses in Section 5 are available in the accompanying research repository (`scripts/run_porous_carbon_opt_sim.py` and `results/simulation_summary.json`). Raw proprietary engineering documents from the anonymized industrial pilot program cannot be publicly shared due to commercial confidentiality and intellectual-property restrictions; anonymized schema definitions and aggregated verification statistics are fully reported within the manuscript.

---

## References

[1] H. Wu, Y. Cui, Designing nanostructured Si anodes for high energy lithium ion batteries, *Nano Today* 7 (5) (2012) 414–429. https://doi.org/10.1016/j.nantod.2012.08.004

[2] M. Ashuri, Q. He, L.L. Shaw, Silicon as a potential anode material for Li-ion batteries: where size, geometry and structure matter, *Nanoscale* 8 (1) (2016) 74–103. https://doi.org/10.1039/C5NR05116A

[3] M. Inagaki, F. Kang, M. Toyoda, H. Konno, *Advanced Materials Science and Engineering of Carbon*, Butterworth-Heinemann, Oxford, 2014.

[4] X. Dou, I. Hasa, D. Saurel, C. Vaalma, L. Wu, D. Buchholz, D. Bresser, S. Komaba, S. Passerini, Hard carbons for sodium-ion batteries: Structure, analysis, sustainability, and electrochemistry, *Materials Today* 23 (2019) 87–104. https://doi.org/10.1016/j.mattod.2018.12.040

[5] S. Otani, A. Oya, Progress of pitch-based carbon fiber in Japan, *ACS Symposium Series* 303 (1986) 323–334. (and S. Otani et al., Condensed polynuclear aromatic (COPNA) resins synthesized from pyrene/phenanthrene and benzenedimethanol, *Chemistry Letters* / *Carbon*, 1986–1987).

[6] Y. Li, Y.-S. Hu, H. Li, L. Chen, X. Huang, A superior low-cost amorphous carbon anode made from pitch and lignin for sodium-ion batteries, *Journal of Materials Chemistry A* 4 (1) (2016) 96–104. https://doi.org/10.1039/C5TA08601A

[7] L. Xie, C. Tang, Z. Bi, M. Song, Y. Fan, C. Yan, X. Li, F. Su, Q. Zhang, C. Chen, Hard carbon anodes for next-generation Li-ion batteries: Review and perspective, *Advanced Energy Materials* 11 (38) (2021) 2101650. https://doi.org/10.1002/aenm.202101650

[8] E. Ryshkewitch, Compression strength of porous sintered alumina and zirconia, *Journal of the American Ceramic Society* 36 (2) (1953) 65–68. https://doi.org/10.1111/j.1151-2916.1953.tb12837.x

[9] L.J. Gibson, M.F. Ashby, *Cellular Solids: Structure and Properties*, 2nd ed., Cambridge University Press, Cambridge, 1997.

[10] D.A. Boiko, R. MacKnight, B. Kline, G. Gomes, Autonomous chemical research with large language models, *Nature* 624 (7992) (2023) 570–578. https://doi.org/10.1038/s41586-023-06792-0

[11] A.M. Bran, S. Cox, O. Schilter, C. Baldassari, A.D. White, P. Schwaller, Augmenting large language models with chemistry tools, *Nature Machine Intelligence* 6 (5) (2024) 525–535. https://doi.org/10.1038/s42256-024-00832-8

[12] Q. Zhu, J. Luo, Generative transformers for design concept generation, *Journal of Computing and Information Science in Engineering* 23 (4) (2023) 041003. https://doi.org/10.1115/1.4056220

[13] X. Liao, C. Chen, Z. Wang, Y. Liu, T. Wang, L. Cheng, Large language model assisted fine-grained knowledge graph construction for robotic fault diagnosis, *Advanced Engineering Informatics* 65 (2025) 103134. https://doi.org/10.1016/j.aei.2025.103134

[14] B.J. Shields, J. Stevens, J. Li, M. Parasram, F. Damani, J.I.M. Alvarado, J.M. Janey, R.P. Adams, A.G. Doyle, Bayesian reaction optimization as a tool for chemical synthesis, *Nature* 590 (7844) (2021) 89–96. https://doi.org/10.1038/s41586-021-03213-y

[15] F. Häse, L.M. Roch, C. Kreisbeck, A. Aspuru-Guzik, Phoenics: A Bayesian optimizer for chemistry, *ACS Central Science* 4 (9) (2018) 1134–1145. https://doi.org/10.1021/acscentsci.8b00307

[16] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel, S. Riedel, D. Kiela, Retrieval-augmented generation for knowledge-intensive NLP tasks, *Advances in Neural Information Processing Systems (NeurIPS)* 33 (2020) 9459–9474.

[17] S. Otani, Synthesis and properties of condensed polynuclear aromatic (COPNA) resins, *Tanso* 1986–1987 (foundational series on thermally stable pitch-derived crosslinked resins; see also S. Otani, A. Oya, *ACS Symposium Series* 303 (1986) 323–334).

[18] Y. Zhang, L. Cui, H. Shen, J.-P. Shen, H. Ma, J. Xu, F. Cao, Synthesis kinetics of B-COPNA resin monitored by the transformation of functional groups using in-situ FTIR spectroscopy, *Petroleum Science* 22 (10) (2025) 4282–4291. https://doi.org/10.1016/j.petsci.2025.06.003

[19] H. Pu, J.-K. Li, T. Zhang, Y. Yang, Y. Liu, L. Cui, J. Lei, J. Li, F. Cao, T. Zhai, H. Xia, COPNA resin-derived hard carbon: enhanced low-voltage plateau behavior from three-dimensional structured precursors, *Journal of Materials Chemistry A* 14 (4) (2026) 2450–2459. https://doi.org/10.1039/D5TA08712K

[20] J.L. White, *Twin Screw Extrusion: Technology and Principles*, Hanser Publishers, Munich, 1990.

[21] M. Xanthos (Ed.), *Reactive Extrusion: Principles and Practice*, Hanser Publishers, Munich, 1992.

[22] C. Rauwendaal, *Polymer Extrusion*, 5th ed., Hanser Publishers, Munich, 2014 (residence time distribution and starved-feed scaling relations in co-rotating twin-screw extruders).

[23] M. Zhou, A. Gallegos, K. Liu, S. Dai, J. Wu, Insights from machine learning of carbon electrodes for electric double layer capacitors, *Carbon* 157 (2020) 147–152. https://doi.org/10.1016/j.carbon.2019.08.090

[24] K.T. Butler, D.W. Davies, H. Cartwright, O. Isayev, A. Walsh, Machine learning for molecular and materials science, *Nature* 559 (7715) (2018) 547–555. https://doi.org/10.1038/s41586-018-0337-2

[25] A.E. Gongora, B. Xu, W. Perry, C. Okoye, P. Riley, K.G. Reyes, E.F. Morgan, K.A. Brown, A Bayesian experimental autonomous researcher for mechanical design, *Science Advances* 6 (15) (2020) eaaz1708. https://doi.org/10.1126/sciadv.aaz1708

[26] Z. Yao, Y. Lum, A. Johnston, L.M. Mejia-Mendoza, X. Zhou, Y. Wen, A. Aspuru-Guzik, E.H. Sargent, Z.W. Seh, Machine learning for a sustainable energy future, *Nature Reviews Materials* 8 (3) (2023) 202–215. https://doi.org/10.1038/s41578-022-00490-5

[27] V. Venkatasubramanian, The promise of artificial intelligence in chemical engineering: Is it here, finally?, *AIChE Journal* 65 (2) (2019) 466–478. https://doi.org/10.1002/aic.16489

[28] K.M. Jablonka, P. Schwaller, A. Ortega-Guerrero, B. Smit, Leveraging large language models for predictive chemistry, *Nature Machine Intelligence* 6 (2) (2024) 161–169. https://doi.org/10.1038/s42256-023-00788-1

[29] A.M. Schweidtmann, E. Esche, A. Fischer, M. Kloft, J.-U. Repke, S. Sager, A. Mitsos, Machine learning in chemical engineering: A perspective, *Chemie Ingenieur Technik* 93 (12) (2021) 2029–2043. https://doi.org/10.1002/cite.202100083

[30] Z. Ji, N. Lee, R. Frieske, T. Yu, D. Su, Y. Xu, E. Ishii, Y.J. Bang, A. Madotto, P. Fung, Survey of hallucination in natural language generation, *ACM Computing Surveys* 55 (12) (2023) 1–38. https://doi.org/10.1145/3571730

[31] R. Ren, J. Ma, J. Luo, Large language model for patent concept generation, *Advanced Engineering Informatics* 65 (2025) 103301. https://doi.org/10.1016/j.aei.2025.103301
