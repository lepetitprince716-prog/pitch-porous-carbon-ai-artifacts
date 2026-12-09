# AI-Assisted Performance Optimization for Pitch-Based Porous Carbon

**Author:** Zizai Zhang (Baowu Group) · ORCID: [0009-0001-7878-8892](https://orcid.org/0009-0001-7878-8892)

An open research plan, theoretical framework, and reproducible numerical benchmark studying **AI-assisted engineering artifacts** for optimizing pitch-based porous carbon scaffolds in silicon–carbon (Si/C) lithium-ion battery anodes.

![Graphical Abstract](figures/graphical_abstract.png)

## Overview

Optimizing pitch-based porous carbon for Si/C anodes requires balancing competing structural, mechanical, electrochemical, and pilot-scale manufacturing requirements:

- **Total pore volume ($V_{\mathrm{pore}}$):** $0.9\text{--}1.2\ \mathrm{cm^3/g}$
- **Microporosity ($f_{\mathrm{micro}}$):** $>88\%$ ($89\%\text{--}95\%$ target)
- **Mean pore diameter ($d_p$):** $<1.9\ \mathrm{nm}$ ($1.7\text{--}1.9\ \mathrm{nm}$ target)
- **Single-particle compressive strength ($\sigma_p$):** $>200\ \mathrm{MPa}$
- **Si/C anode performance:** $\mathrm{ICE} \ge 93.5\%$, $0.1\mathrm{C}$ discharge capacity $\ge 1800\ \mathrm{mAh/g}$, pouch-cell retention $\ge 80\%$ after 1400 cycles
- **Pilot-scale consistency:** $\le 5\%$ batch-to-batch variation across continuous twin-screw reactive extrusion campaigns

Rather than treating AI as an unconstrained black-box predictor, this repository formalizes a **four-layer artifact architecture** (provenance substrates, non-silent cross-document reconciliation, physics-constrained multi-objective Bayesian optimization, and bounded closed-loop advisories) and provides reproducible physics-informed sensitivity and optimization benchmarks.

## Key Quantitative Findings

| Study Component | Key Result |
|---|---|
| **L1 Provenance Substrate** | 303 heterogeneous pilot pages, 219 visually verified bbox claims, 100% Recall@10 (64 queries), 0 privacy leaks |
| **L2 Conflict Audit & Kinetic Propagation** | 5 pre-commissioning conflicts; +2.4 wt% crosslinker ambiguity $\to$ **+26.96%** crosslinker-term rate shift (+20.79% net isothermal) and **$2.144\times$** Damköhler span |
| **Monte Carlo Batch Consistency ($N=10{,}000$)** | Unreconciled crosslink CV = **7.88%** (breaching 5% limit, 78.46% target-box yield); L1+L2 reconciliation reduces CV to **3.02%** (99.48% yield); L3/L4 feedforward compensation reaches **1.10%** $V_{\mathrm{pore}}$ CV and **1.39%** $\sigma_p$ CV |
| **L3 Multi-Objective BO Benchmark (20 seeds × 40 iters)** | Provenance + physics-constrained BO achieves **65.0%** target-box feasible hit rate (**$3.94\times$** over drifted DoE, **+20.4%** over unconstrained black-box GP-BO) |

## Repository Structure

```text
.
├── README.md                              # Project overview and quickstart
├── RESEARCH_PLAN.md                       # Four-phase open research program & experimental protocol
├── manuscript_AEI.md                      # Full manuscript (Advanced Engineering Informatics format)
├── CITATION.cff                           # Machine-readable citation metadata
├── LICENSE                                # MIT License
├── pyproject.toml                         # Reproducible Python environment specification
├── latex/
│   ├── manuscript_AEI.tex                 # Elsevier elsarticle LaTeX source
│   ├── references.bib                     # Verified 31-entry BibTeX database
│   └── highlights.txt                     # Elsevier Highlights (<=85 chars each)
├── scripts/
│   ├── run_porous_carbon_opt_sim.py       # Reproducible MC propagation & MOBO benchmark + Figs 1-4
│   └── render_graphical_abstract.py       # Elsevier Graphical Abstract generator
├── results/
│   ├── simulation_summary.json            # Exact deterministic, Monte Carlo, and MOBO JSON outputs
│   └── simulation_tables.md               # Tabular summary of all simulation metrics
└── figures/
    ├── graphical_abstract.{png,pdf}
    ├── fig1_artifact_architecture_trust_ladder.{png,pdf}
    ├── fig2_empirical_grounding_reconciliation.{png,pdf}
    ├── fig3_epistemic_to_performance_propagation.{png,pdf}
    └── fig4_mobo_artifact_possibility_benchmark.{png,pdf}
```

## Quick Reproduction

Requires Python 3.10+ with `numpy`, `scipy`, and `matplotlib` (or [`uv`](https://github.com/astral-sh/uv)):

```bash
# Reproduce all numerical metrics (results/simulation_summary.json) and Figs. 1-4
uv run --with numpy --with scipy --with matplotlib python3 scripts/run_porous_carbon_opt_sim.py

# Regenerate the Graphical Abstract
uv run --with matplotlib python3 scripts/render_graphical_abstract.py
```

All stochastic simulations use fixed seeds (`seed=2026` for Monte Carlo; seeds `1000..1019` for the 20-run MOBO benchmark) to guarantee deterministic reproducibility.

## Confidentiality & Scope Statement

All industrial pilot-plant identifiers, commercial raw-material suppliers, funding figures, and proprietary chemical formulations have been strictly anonymized. The parametric kinetic–RTD–Ryshkewitch surrogate in `scripts/run_porous_carbon_opt_sim.py` is calibrated to published scaling laws and generic target windows for open methodological reproducibility.

## Citation

If you use this framework or benchmark code, please cite using `CITATION.cff` or:

```bibtex
@misc{zhang2026porouscarbon_ai_artifacts,
  author       = {Zhang, Zizai},
  title        = {From Provenance Substrates to Bounded Closed-Loop Artifacts: AI-Assisted Performance Optimization for Pitch-Based Porous Carbon},
  year         = {2026},
  organization = {Baowu Group},
  note         = {ORCID: 0009-0001-7878-8892}
}
```
