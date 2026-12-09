#!/usr/bin/env python3
"""
Physics-informed sensitivity, uncertainty propagation, and multi-objective
optimization benchmark for AI-assisted pitch-based porous carbon performance
optimization.

Outputs:
  - results/simulation_summary.json
  - figures/fig1_artifact_architecture_trust_ladder.{png,pdf}
  - figures/fig2_empirical_grounding_reconciliation.{png,pdf}
  - figures/fig3_epistemic_to_performance_propagation.{png,pdf}
  - figures/fig4_mobo_artifact_possibility_benchmark.{png,pdf}
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from scipy.stats import norm

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "figures"
RES_DIR = ROOT / "results"
FIG_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR.mkdir(parents=True, exist_ok=True)

# Publication typography and colorblind-safe palette
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})

PALETTE = {
    "navy": "#1B365D",
    "teal": "#008080",
    "amber": "#D97706",
    "crimson": "#C0392B",
    "slate": "#475569",
    "light_bg": "#F8FAFC",
    "mint": "#10B981",
    "purple": "#6D28D9",
    "sky": "#0284C7",
}

# =============================================================================
# 1. Physics-Informed Parametric Surrogate for Pitch-Based Porous Carbon
# =============================================================================
# Literature-anchored kinetic exponents for COPNA-type pitch crosslinking:
ALPHA_XL = 3.102   # crosslinker concentration order
BETA_PITCH = 1.428 # aromatic pitch concentration order
GAMMA_RPM = 0.40   # twin-screw starved-feed RTD exponent on screw speed N

# Target performance box (Si/C anode porous carbon scaffold requirements)
TARGETS = {
    "V_pore_min": 0.90,      # cm3/g
    "V_pore_max": 1.20,      # cm3/g
    "f_micro_min": 88.0,     # %
    "d_pore_max": 1.90,      # nm
    "sigma_p_min": 200.0,    # MPa
    "ice_min": 93.5,         # %
    "batch_cv_max": 5.0,     # %
}


def kinetic_rate_ratio(w_xl: np.ndarray | float, w_xl0: float = 0.30) -> np.ndarray | float:
    """Isothermal COPNA crosslinking rate relative to nominal w_xl0 = 0.30."""
    w_xl = np.asarray(w_xl, dtype=float)
    xl_term = (w_xl / w_xl0) ** ALPHA_XL
    pitch_term = ((1.0 - w_xl) / (1.0 - w_xl0)) ** BETA_PITCH
    return xl_term * pitch_term


def damkohler_number(
    w_xl: np.ndarray | float,
    rpm: np.ndarray | float,
    throughput_kgh: np.ndarray | float,
    temp_c: np.ndarray | float = 225.0,
    da_ref: float = 1.05,
) -> np.ndarray | float:
    """
    Dimensionless crosslinking Damkohler number Da = k_eff(T, w_XL) * tau(Q, N).
    Reference condition: w_XL = 0.30, rpm = 260, Q = 150 kg/h, T = 225 C -> Da = 1.05
    giving nominal crosslink degree chi = 1 - exp(-1.05) = 0.650 (center of hybrid window).
    Arrhenius factor calibrated with typical Ea ~ 65 kJ/mol.
    """
    R_gas = 8.314e-3  # kJ/(mol K)
    Ea = 65.0
    T_K = np.asarray(temp_c, dtype=float) + 273.15
    T_ref = 225.0 + 273.15
    arrh = np.exp(-Ea / R_gas * (1.0 / T_K - 1.0 / T_ref))
    r_rel = kinetic_rate_ratio(w_xl, w_xl0=0.30)
    tau_rel = (150.0 / np.asarray(throughput_kgh, dtype=float)) * (
        260.0 / np.asarray(rpm, dtype=float)
    ) ** GAMMA_RPM
    return da_ref * arrh * r_rel * tau_rel


def porous_carbon_properties(
    w_xl: np.ndarray | float,
    rpm: np.ndarray | float,
    throughput_kgh: np.ndarray | float,
    act_severity: np.ndarray | float,
    qi_exog: np.ndarray | float = 0.02,
    t_carb_c: np.ndarray | float = 800.0,
) -> dict[str, np.ndarray]:
    """
    Mechanistically motivated parametric forward model mapping feedstock/process
    variables to pitch-based porous carbon performance indicators:
      - chi: effective crosslink degree (governs soft/hard-carbon phase balance)
      - V_pore: total pore volume [cm3/g]
      - f_micro: micropore fraction [%]
      - d_pore: average pore diameter [nm]
      - sigma_p: single-particle compressive strength [MPa] (Ryshkewitch scaling)
      - ice_pct: predicted Si/C composite initial Coulombic efficiency [%]
      - q_sic: predicted Si/C 0.1C discharge capacity [mAh/g]
    """
    w_xl = np.asarray(w_xl, dtype=float)
    rpm = np.asarray(rpm, dtype=float)
    throughput_kgh = np.asarray(throughput_kgh, dtype=float)
    act = np.asarray(act_severity, dtype=float)  # normalized [0, 1]
    qi = np.asarray(qi_exog, dtype=float)        # exogenous QI mass fraction [0, 0.25]
    t_carb = np.asarray(t_carb_c, dtype=float)   # carbonization T [600, 1000] C

    da = damkohler_number(w_xl, rpm, throughput_kgh)
    # Exogenous solid QI dilutes reactive aromatic sites and disrupts network continuity
    f_reactive = np.clip(1.0 - 1.35 * qi, 0.55, 1.0)
    chi = (1.0 - np.exp(-da)) * f_reactive

    # Soft/hard-carbon hybrid optimum centered near chi_opt = 0.65
    # Under-crosslinked (chi < 0.55): graphitic stacking collapses pores during carbonization
    # Over-crosslinked (chi > 0.78): dense over-gelated char resists uniform activation & embrittles
    hybrid_pore_factor = np.exp(-((chi - 0.65) / 0.23) ** 2)
    carb_shrink = 1.0 - 0.14 * ((t_carb - 750.0) / 250.0)

    # Pore volume [cm3/g]: grows with activation severity, gated by crosslinked 3D skeleton
    v_pore = (0.48 + 0.74 * act) * (0.55 + 0.50 * hybrid_pore_factor) * np.clip(carb_shrink, 0.82, 1.08)
    v_pore = np.clip(v_pore, 0.25, 1.55)

    # Mean pore diameter [nm]: increases with activation severity, widens if skeleton collapses
    d_pore = 1.28 + 0.78 * (act ** 1.35) + 0.26 * (1.0 - hybrid_pore_factor) - 0.08 * ((t_carb - 800.0) / 200.0)
    d_pore = np.clip(d_pore, 1.10, 2.80)

    # Micropore fraction [%]: peaks at moderate activation + optimal hybrid crosslink network
    f_micro = (
        94.2
        - 16.5 * np.maximum(act - 0.62, 0.0) ** 1.6
        - 22.0 * (chi - 0.64) ** 2
        - 14.0 * qi
        + 1.8 * ((t_carb - 800.0) / 200.0)
    )
    f_micro = np.clip(f_micro, 62.0, 96.5)

    # Ryshkewitch-Duckworth porous solid strength scaling: sigma_p = sigma_0(chi, qi) * exp(-b * phi)
    rho_s = 1.95  # skeletal carbon density g/cm3
    phi = (rho_s * v_pore) / (1.0 + rho_s * v_pore)  # total internal porosity fraction
    # Skeletal matrix strength peaks in soft/hard-carbon hybrid zone (toughened rigid network)
    sigma_skel = 1320.0 * (0.62 + 0.42 * np.exp(-((chi - 0.66) / 0.22) ** 2)) * (1.0 - 1.25 * qi)
    b_rysh = 2.68
    sigma_p = sigma_skel * np.exp(-b_rysh * phi)

    # Si/C composite electrochemical proxies
    # Higher pore volume supports higher confined Si loading, while d_pore > 1.9 nm & high defects penalize ICE
    confinement_pen = np.maximum(d_pore - 1.85, 0.0) * 5.2
    micro_bonus = 0.09 * (f_micro - 88.0)
    carb_cond_bonus = 1.1 * ((t_carb - 800.0) / 200.0)
    ice_pct = 94.3 - confinement_pen + micro_bonus + carb_cond_bonus - 8.5 * qi - 3.5 * (chi - 0.65) ** 2
    ice_pct = np.clip(ice_pct, 82.0, 96.5)

    # 0.1C discharge capacity [mAh/g]: scales with confined V_pore up to mechanical/confinement limit
    usable_v = np.minimum(v_pore, 1.18) * np.where(d_pore <= 1.95, 1.0, np.exp(-0.8 * (d_pore - 1.95)))
    q_sic = 1050.0 + 960.0 * usable_v * (f_micro / 92.0) * (1.0 - 0.4 * qi)

    feasible = (
        (v_pore >= TARGETS["V_pore_min"])
        & (v_pore <= TARGETS["V_pore_max"])
        & (f_micro >= TARGETS["f_micro_min"])
        & (d_pore < TARGETS["d_pore_max"])
        & (sigma_p > TARGETS["sigma_p_min"])
        & (ice_pct >= TARGETS["ice_min"])
    )

    return {
        "Da": da,
        "chi": chi,
        "V_pore": v_pore,
        "f_micro": f_micro,
        "d_pore": d_pore,
        "sigma_p": sigma_p,
        "ice_pct": ice_pct,
        "q_sic": q_sic,
        "feasible": feasible,
    }


# =============================================================================
# 2. Monte Carlo Uncertainty Propagation (Unreconciled vs Reconciled vs L3/L4)
# =============================================================================
def run_monte_carlo(n_samples: int = 10000, seed: int = 2026) -> dict:
    rng = np.random.default_rng(seed)
    act_nom = 0.63  # tuned activation severity inside feasible target box
    t_carb_nom = 820.0

    # Regime A: Unreconciled Specifications (reflecting real project document conflicts)
    # w_XL spans 0.300 - 0.324 (uniform epistemic ambiguity + small metering jitter)
    # rpm spans 200 - 400 (uniform epistemic ambiguity)
    # throughput spans 137.5 - 185.0 kg/h (uniform epistemic ambiguity)
    # unscreened feedstock exogenous QI up to 12%
    w_a = rng.uniform(0.300, 0.324, n_samples) + rng.normal(0, 0.003, n_samples)
    rpm_a = rng.uniform(200.0, 400.0, n_samples)
    q_a = rng.uniform(137.5, 185.0, n_samples)
    act_a = np.clip(rng.normal(act_nom, 0.035, n_samples), 0.2, 0.95)
    qi_a = np.clip(rng.beta(1.5, 14.0, n_samples) * 0.25, 0.005, 0.22)
    res_a = porous_carbon_properties(w_a, rpm_a, q_a, act_a, qi_a, rng.normal(t_carb_nom, 20.0, n_samples))

    # Regime B: L1+L2 Provenance-Reconciled Specifications (conflicts resolved, single canonical window)
    w_b = rng.normal(0.302, 0.0045, n_samples)
    rpm_b = rng.normal(260.0, 10.0, n_samples)
    q_b = rng.normal(150.0, 4.5, n_samples)
    act_b = np.clip(rng.normal(act_nom, 0.020, n_samples), 0.2, 0.95)
    qi_b = np.clip(rng.normal(0.025, 0.008, n_samples), 0.005, 0.06)
    res_b = porous_carbon_properties(w_b, rpm_b, q_b, act_b, qi_b, rng.normal(t_carb_nom, 12.0, n_samples))

    # Regime C: L3+L4 Physics-Guided Feedforward Compensation (adjusts RPM/act for measured feedstock QI & metering)
    w_c_meas = rng.normal(0.302, 0.0045, n_samples)
    qi_c_meas = np.clip(rng.normal(0.025, 0.008, n_samples), 0.005, 0.06)
    q_c = rng.normal(150.0, 3.0, n_samples)
    # Feedforward control law: adjust screw RPM to hold Da near 1.05 given measured w_XL and Q
    r_rel_c = kinetic_rate_ratio(w_c_meas, 0.30)
    # Da = 1.05 * r_rel * (150/Q) * (260/N)^0.40 = 1.05 => N = 260 * (r_rel * 150/Q)^(1/0.40)
    rpm_c_cmd = np.clip(260.0 * (r_rel_c * (150.0 / q_c)) ** (1.0 / GAMMA_RPM), 160.0, 380.0)
    rpm_c = rpm_c_cmd + rng.normal(0, 3.0, n_samples)
    act_c = np.clip(rng.normal(act_nom, 0.012, n_samples), 0.2, 0.95)
    res_c = porous_carbon_properties(w_c_meas, rpm_c, q_c, act_c, qi_c_meas, rng.normal(t_carb_nom, 8.0, n_samples))

    def summarize(res: dict) -> dict:
        out = {}
        for k in ["Da", "chi", "V_pore", "f_micro", "d_pore", "sigma_p", "ice_pct", "q_sic"]:
            arr = res[k]
            mean = float(np.mean(arr))
            std = float(np.std(arr))
            cv = float(100.0 * std / mean) if mean != 0 else 0.0
            out[k] = {"mean": round(mean, 4), "std": round(std, 4), "cv_pct": round(cv, 2)}
        out["feasible_rate_pct"] = round(float(100.0 * np.mean(res["feasible"])), 2)
        out["gelation_risk_pct"] = round(float(100.0 * np.mean(res["chi"] > 0.75)), 2)
        out["soft_collapse_pct"] = round(float(100.0 * np.mean(res["chi"] < 0.55)), 2)
        return out

    return {
        "unreconciled": {"raw": res_a, "stats": summarize(res_a)},
        "reconciled_L2": {"raw": res_b, "stats": summarize(res_b)},
        "compensated_L3L4": {"raw": res_c, "stats": summarize(res_c)},
    }


# =============================================================================
# 3. Multi-Objective Optimization Benchmark (Synthetic Surrogate Study)
# =============================================================================
def _gp_predict(X_train: np.ndarray, y_train: np.ndarray, X_test: np.ndarray, ls: float = 0.35, noise: float = 1e-3):
    """Lightweight RBF Gaussian Process regression."""
    d_tt = cdist(X_train, X_train, "sqeuclidean")
    K = np.exp(-0.5 * d_tt / (ls ** 2)) + noise * np.eye(len(X_train))
    d_st = cdist(X_test, X_train, "sqeuclidean")
    K_s = np.exp(-0.5 * d_st / (ls ** 2))
    L = np.linalg.cholesky(K + 1e-8 * np.eye(len(X_train)))
    alpha = np.linalg.solve(L.T, np.linalg.solve(L, y_train))
    mu = K_s @ alpha
    v = np.linalg.solve(L, K_s.T)
    var = np.maximum(1.0 - np.sum(v ** 2, axis=0), 1e-9)
    return mu, np.sqrt(var)


def eval_design_vector(x_norm: np.ndarray, qi_bias: float = 0.02, rng: np.random.Generator | None = None, spec_drift: bool = False) -> tuple[float, bool, dict]:
    """
    x_norm in [0, 1]^4:
      x[0]: w_XL in [0.24, 0.36]
      x[1]: rpm in [180, 400]
      x[2]: act_severity in [0.25, 0.90]
      x[3]: t_carb in [650, 980]
    """
    w_xl = 0.24 + 0.12 * x_norm[0]
    rpm = 180.0 + 220.0 * x_norm[1]
    act = 0.25 + 0.65 * x_norm[2]
    t_carb = 650.0 + 330.0 * x_norm[3]
    q_kgh = 150.0
    qi = qi_bias
    if spec_drift and rng is not None:
        # Unreconciled specification drift injects systematic & random offset
        w_xl += rng.uniform(-0.015, 0.024)
        q_kgh = rng.uniform(137.5, 185.0)
        qi = np.clip(rng.uniform(0.01, 0.12), 0.005, 0.20)
    elif rng is not None:
        w_xl += rng.normal(0, 0.002)
        q_kgh += rng.normal(0, 2.5)
        qi = np.clip(qi_bias + rng.normal(0, 0.004), 0.005, 0.05)

    p = porous_carbon_properties(w_xl, rpm, q_kgh, act, qi, t_carb)
    # Composite normalized performance utility (scalarized Pareto merit)
    # Rewards meeting all target thresholds and maximizing pore volume, strength, microporosity, ICE
    u_v = np.clip((float(p["V_pore"]) - 0.60) / (1.15 - 0.60), 0.0, 1.1)
    u_s = np.clip((float(p["sigma_p"]) - 120.0) / (280.0 - 120.0), 0.0, 1.1)
    u_m = np.clip((float(p["f_micro"]) - 80.0) / (95.0 - 80.0), 0.0, 1.1)
    u_i = np.clip((float(p["ice_pct"]) - 89.0) / (95.5 - 89.0), 0.0, 1.1)
    # Soft penalty if outside target box
    pen = 0.0
    if float(p["V_pore"]) < TARGETS["V_pore_min"]:
        pen += 1.2 * (TARGETS["V_pore_min"] - float(p["V_pore"]))
    if float(p["sigma_p"]) < TARGETS["sigma_p_min"]:
        pen += 0.006 * (TARGETS["sigma_p_min"] - float(p["sigma_p"]))
    if float(p["f_micro"]) < TARGETS["f_micro_min"]:
        pen += 0.04 * (TARGETS["f_micro_min"] - float(p["f_micro"]))
    if float(p["d_pore"]) >= TARGETS["d_pore_max"]:
        pen += 0.8 * (float(p["d_pore"]) - TARGETS["d_pore_max"])
    if float(p["ice_pct"]) < TARGETS["ice_min"]:
        pen += 0.12 * (TARGETS["ice_min"] - float(p["ice_pct"]))
    score = 0.30 * u_v + 0.30 * u_s + 0.20 * u_m + 0.20 * u_i - pen
    return float(score), bool(p["feasible"]), {k: float(v) for k, v in p.items()}


def run_mobo_benchmark(n_seeds: int = 20, n_iters: int = 40, n_init: int = 6) -> dict:
    """
    Compare 3 optimization strategies across n_seeds independent runs:
      1. Unreconciled Random/Grid DoE (with specification drift)
      2. Unconstrained Black-Box GP-BO (reconciled bounds, no physics constraint)
      3. Provenance-Reconciled Physics-Constrained BO Artifact (L1+L2+L3)
    """
    strategies = ["unreconciled_doe", "blackbox_bo", "physics_artifact_bo"]
    best_scores = {s: np.zeros((n_seeds, n_iters)) for s in strategies}
    cum_hits = {s: np.zeros((n_seeds, n_iters)) for s in strategies}

    for s_idx in range(n_seeds):
        rng_base = np.random.default_rng(1000 + s_idx)
        cand_pool = rng_base.uniform(0.0, 1.0, size=(600, 4))

        # Pre-compute physics prior mask for Strategy 3:
        # Soft/hard-carbon hybrid Da window chi in [0.52, 0.78] & d_pore prior < 2.05 nm
        w_pool = 0.24 + 0.12 * cand_pool[:, 0]
        rpm_pool = 180.0 + 220.0 * cand_pool[:, 1]
        act_pool = 0.25 + 0.65 * cand_pool[:, 2]
        da_pool = damkohler_number(w_pool, rpm_pool, 150.0)
        chi_pool = 1.0 - np.exp(-da_pool)
        phys_prior = np.exp(-((chi_pool - 0.65) / 0.16) ** 2) * np.exp(-((act_pool - 0.62) / 0.20) ** 2)

        for strat in strategies:
            rng = np.random.default_rng(2000 + s_idx * 10 + strategies.index(strat))
            X_obs = []
            y_obs = []
            hits = []

            for t in range(n_iters):
                if t < n_init or strat == "unreconciled_doe":
                    if strat == "physics_artifact_bo" and t < n_init:
                        # Physics-informed Latin-like init biased toward feasible Da corridor
                        probs = phys_prior / np.sum(phys_prior)
                        idx = rng.choice(len(cand_pool), p=probs)
                        x_next = cand_pool[idx]
                    else:
                        x_next = rng.uniform(0.0, 1.0, size=4)
                else:
                    X_arr = np.asarray(X_obs)
                    y_arr = np.asarray(y_obs)
                    y_std = np.std(y_arr) + 1e-6
                    y_norm = (y_arr - np.mean(y_arr)) / y_std
                    mu, sd = _gp_predict(X_arr, y_norm, cand_pool, ls=0.38, noise=1e-2)
                    y_best = np.max(y_norm)
                    z = (mu - y_best - 0.01) / (sd + 1e-9)
                    ei = (mu - y_best - 0.01) * norm.cdf(z) + sd * norm.pdf(z)
                    if strat == "physics_artifact_bo":
                        # Physics-constrained acquisition weights EI by analytical Da/porosity feasibility prior
                        ei = ei * (0.15 + 0.85 * phys_prior)
                    x_next = cand_pool[int(np.argmax(ei))]

                score, feas, _ = eval_design_vector(
                    x_next,
                    qi_bias=0.02,
                    rng=rng,
                    spec_drift=(strat == "unreconciled_doe"),
                )
                X_obs.append(x_next)
                y_obs.append(score)
                hits.append(1.0 if feas else 0.0)
                best_scores[strat][s_idx, t] = np.max(y_obs)
                cum_hits[strat][s_idx, t] = np.sum(hits)

    summary = {}
    for strat in strategies:
        summary[strat] = {
            "final_best_mean": round(float(np.mean(best_scores[strat][:, -1])), 4),
            "final_best_std": round(float(np.std(best_scores[strat][:, -1])), 4),
            "iter15_best_mean": round(float(np.mean(best_scores[strat][:, 14])), 4),
            "final_cum_hits_mean": round(float(np.mean(cum_hits[strat][:, -1])), 2),
            "final_cum_hits_std": round(float(np.std(cum_hits[strat][:, -1])), 2),
            "hit_rate_pct": round(float(100.0 * np.mean(cum_hits[strat][:, -1]) / n_iters), 1),
            "best_curve_mean": [round(float(v), 4) for v in np.mean(best_scores[strat], axis=0)],
            "best_curve_std": [round(float(v), 4) for v in np.std(best_scores[strat], axis=0)],
            "hits_curve_mean": [round(float(v), 2) for v in np.mean(cum_hits[strat], axis=0)],
            "hits_curve_std": [round(float(v), 2) for v in np.std(cum_hits[strat], axis=0)],
        }
    return summary


# =============================================================================
# 4. Figure Generators
# =============================================================================
def plot_fig1_architecture():
    fig, ax = plt.subplots(figsize=(13.2, 7.0))
    ax.set_xlim(0, 108)
    ax.set_ylim(0, 68)
    ax.axis("off")

    ax.text(
        54, 66.2,
        "Four-Layer AI-Assisted Artifact Architecture & Epistemic Trust Ladder\nfor Pitch-Based Porous Carbon Performance Optimization",
        ha="center", va="top", fontsize=11.8, fontweight="bold", color=PALETTE["navy"],
    )

    layers = [
        {
            "y": 3.5, "h": 11.8, "color": "#E0F2FE", "edge": PALETTE["navy"], "badge": "L1 · VERIFIED (EMPIRICAL)",
            "badge_bg": PALETTE["navy"],
            "title": "Layer 1: Provenance-Bound Material & Process Substrate",
            "artifacts": "Hybrid Native+OCR Corpus · Visually Verified Claims (bbox) · MCP/SQLite API · Two-Tier Redaction",
            "gate": "Gate G1: Schema, SHA-256, Bbox Visual Audit & Recall@10 = 100%",
            "opt": "Locks feedstock, pore &\ntarget performance baselines",
        },
        {
            "y": 17.3, "h": 11.8, "color": "#CCFBF1", "edge": PALETTE["teal"], "badge": "L2 · VERIFIED (EMPIRICAL + MODEL)",
            "badge_bg": PALETTE["teal"],
            "title": "Layer 2: Cross-Document Reconciliation & Physics-Sensitivity Artifacts",
            "artifacts": "Non-Silent Conflict Register · Kinetic/RTD Amplification Maps · Mass-Balance & Compliance Checks",
            "gate": "Gate G2: Kinetic Order (3.102) & Residence-Time Consistency Check",
            "opt": "Eliminates >20% epistemic\nreaction-rate drift",
        },
        {
            "y": 31.1, "h": 11.8, "color": "#FEF3C7", "edge": PALETTE["amber"], "badge": "L3 · PARTIAL / NEAR-TERM",
            "badge_bg": PALETTE["amber"],
            "title": "Layer 3: Declarative Optimization Workflows & Physics-Constrained MOBO",
            "artifacts": "Single-Source JSON Workflow Graph · Soft/Hard-Carbon Pareto Surrogates · Active-Learning DoE Cards",
            "gate": "Gate G3: Deterministic Layout/Rule Check + Ryshkewitch Feasibility",
            "opt": "Navigates V_pore vs.\n>200 MPa strength trade-off",
        },
        {
            "y": 44.9, "h": 11.8, "color": "#FEE2E2", "edge": PALETTE["crimson"], "badge": "L4 · BOUNDED / HUMAN-GATED",
            "badge_bg": PALETTE["crimson"],
            "title": "Layer 4: Closed-Loop Pilot Production Artifacts (Possibility Boundary)",
            "artifacts": "Feedforward Twin-Screw RTD Compensator · Batch Soft Sensors (<=5% CV) · Anomaly Advisories",
            "gate": "Gate G4: Hard PLC Safety Interlock + Mandatory Engineer Sign-Off",
            "opt": "Guards 72 h continuous\n1,000 t/a batch stability",
        },
    ]

    for idx, ly in enumerate(layers):
        rect = patches.FancyBboxPatch(
            (3.6, ly["y"]), 72.4, ly["h"],
            boxstyle="round,pad=0.35,rounding_size=1.1",
            linewidth=1.5, edgecolor=ly["edge"], facecolor=ly["color"],
        )
        ax.add_patch(rect)

        b_rect = patches.FancyBboxPatch(
            (5.0, ly["y"] + ly["h"] - 3.3), 23.0, 2.4,
            boxstyle="round,pad=0.15,rounding_size=0.55",
            linewidth=0, facecolor=ly["badge_bg"],
        )
        ax.add_patch(b_rect)
        ax.text(16.5, ly["y"] + ly["h"] - 2.1, ly["badge"], ha="center", va="center",
                fontsize=6.9, fontweight="bold", color="white")

        ax.text(28.8, ly["y"] + ly["h"] - 2.1, ly["title"], ha="left", va="center",
                fontsize=7.8, fontweight="bold", color="#0F172A")
        ax.text(5.2, ly["y"] + 5.5, f"Artifacts: {ly['artifacts']}", ha="left", va="center",
                fontsize=7.2, color="#1E293B")
        ax.text(5.2, ly["y"] + 2.2, ly["gate"], ha="left", va="center",
                fontsize=7.3, fontweight="bold", color=ly["edge"])

        r_rect = patches.FancyBboxPatch(
            (80.2, ly["y"] + 1.0), 25.8, ly["h"] - 2.0,
            boxstyle="round,pad=0.35,rounding_size=1.0",
            linewidth=1.3, edgecolor=ly["edge"], facecolor="white",
        )
        ax.add_patch(r_rect)
        ax.text(93.1, ly["y"] + ly["h"] - 2.9, "Optimization Impact", ha="center", va="center",
                fontsize=7.8, fontweight="bold", color=ly["edge"])
        ax.text(93.1, ly["y"] + 4.4, ly["opt"], ha="center", va="center",
                fontsize=7.8, color="#1E293B", linespacing=1.35)

        ax.annotate(
            "", xy=(79.8, ly["y"] + ly["h"] / 2), xytext=(76.3, ly["y"] + ly["h"] / 2),
            arrowprops=dict(arrowstyle="-|>", color=ly["edge"], lw=1.7),
        )
        if idx < len(layers) - 1:
            ax.annotate(
                "", xy=(39.5, layers[idx + 1]["y"] - 0.15), xytext=(39.5, ly["y"] + ly["h"] + 0.15),
                arrowprops=dict(arrowstyle="-|>", color=PALETTE["slate"], lw=1.6),
            )

    ax.annotate(
        "", xy=(1.8, 56.5), xytext=(1.8, 4.0),
        arrowprops=dict(arrowstyle="-|>", color=PALETTE["slate"], lw=2.0),
    )
    ax.text(0.8, 30.2, "Increasing Physical Coupling & Governance Strictness",
            ha="center", va="center", rotation=90, fontsize=8.3, fontweight="bold", color=PALETTE["slate"])

    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig1_artifact_architecture_trust_ladder.{ext}")
    plt.close(fig)


def plot_fig2_empirical_grounding():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), gridspec_kw={"width_ratios": [1.05, 1.15]})

    # Panel (a): 303-page extraction & verification funnel (exact audited project counts)
    stages = [
        "Total Dossier Pages\n(19 Appendices)",
        "Native Text Channel\n(Hybrid Selected)",
        "Vision-OCR Channel\n(141 Run / 130 Selected)",
        "Visually Verified\nClaims (Bbox)",
        "Flagged Human\nReview Queue",
        "Benchmark Queries\n(100% Recall@10)",
    ]
    counts = [303, 171, 130, 219, 53, 64]
    colors = [PALETTE["navy"], PALETTE["sky"], PALETTE["teal"], PALETTE["mint"], PALETTE["amber"], PALETTE["purple"]]
    y_pos = np.arange(len(stages))[::-1]
    bars = ax1.barh(y_pos, counts, color=colors, height=0.62, edgecolor="none", alpha=0.92)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(stages, fontsize=8.3)
    ax1.set_xlabel("Document / Artifact Count")
    ax1.set_title("(a) Layer-1 Knowledge Substrate Verification Profile")
    ax1.set_xlim(0, 355)
    ax1.grid(axis="x", linestyle="--", alpha=0.35)
    for bar, val in zip(bars, counts):
        extra = ""
        if val == 219:
            extra = " (0 schema err)"
        elif val == 64:
            extra = " (64/64 hits)"
        ax1.text(val + 5, bar.get_y() + bar.get_height() / 2, f"{val}{extra}",
                 va="center", ha="left", fontsize=8.0, fontweight="bold", color="#1E293B")

    # Panel (b): 5 real cross-document conflicts & nonlinear kinetic amplification
    conflicts = [
        "C1: Screw Max RPM\n(200 vs 400 rpm)",
        "C2: Feed Throughput\n(137.5 vs 185 kg/h)",
        "C3a: Crosslinker Ratio\n(30.0% vs 32.4%)",
        "C3b: Nonlinear Rate Shift\n((32.4/30.0)^3.102)",
        "C4: Yield Basis Gap\n(60% vs 98% apparent)",
        "C5: Scope CAPEX Delta\n(Unit A vs A+B)",
    ]
    rel_pct = [100.0, 34.5, 8.0, 27.0, 63.3, 11.9]
    bar_colors = [PALETTE["crimson"], PALETTE["crimson"], PALETTE["amber"], "#991B1B", PALETTE["slate"], PALETTE["sky"]]
    y2 = np.arange(len(conflicts))[::-1]
    bars2 = ax2.barh(y2, rel_pct, color=bar_colors, height=0.60, alpha=0.92)
    ax2.axvline(5.0, color=PALETTE["teal"], linestyle="--", lw=1.4, label="5% Batch-Consistency Ceiling")
    ax2.set_yticks(y2)
    ax2.set_yticklabels(conflicts, fontsize=8.2)
    ax2.set_xlabel("Relative Discrepancy / Propagated Shift (%)")
    ax2.set_title("(b) Layer-2 Audited Cross-Document Conflicts")
    ax2.set_xlim(0, 120)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)
    for bar, val in zip(bars2, rel_pct):
        ax2.text(val + 2.0, bar.get_y() + bar.get_height() / 2, f"+{val:.1f}%",
                 va="center", ha="left", fontsize=8.0, fontweight="bold", color="#1E293B")
    ax2.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.9)

    fig.tight_layout(w_pad=2.5)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig2_empirical_grounding_reconciliation.{ext}")
    plt.close(fig)


def plot_fig3_propagation(mc: dict):
    fig, axes = plt.subplots(1, 3, figsize=(13.6, 4.3))

    # Panel (a): Crosslinker ratio vs Screw RPM operating map of chi
    ax = axes[0]
    w_grid = np.linspace(0.26, 0.35, 160)
    rpm_grid = np.linspace(180, 420, 160)
    W, R = np.meshgrid(w_grid, rpm_grid)
    Da_map = damkohler_number(W, R, throughput_kgh=150.0)
    chi_map = (1.0 - np.exp(-Da_map)) * (1.0 - 1.35 * 0.02)

    cf = ax.contourf(W * 100, R, chi_map, levels=np.linspace(0.35, 0.90, 12), cmap="viridis", alpha=0.88)
    cs = ax.contour(W * 100, R, chi_map, levels=[0.55, 0.75], colors=["white", "#FCA5A5"], linewidths=1.8, linestyles=["--", "-"])
    ax.clabel(cs, fmt={0.55: r"$\chi=0.55$ (Collapse)", 0.75: r"$\chi=0.75$ (Gel Risk)"}, fontsize=7.5)

    # Unreconciled spec box: w_XL in [30.0, 32.4]%, RPM in [200, 400]
    box_unrec = patches.Rectangle((30.0, 200.0), 2.4, 200.0, linewidth=2.0, edgecolor=PALETTE["crimson"],
                                  facecolor="none", linestyle="--", label="Unreconciled Spec Box")
    ax.add_patch(box_unrec)
    # Reconciled spec box
    box_rec = patches.Rectangle((29.75, 248.0), 0.9, 24.0, linewidth=2.0, edgecolor="#FFFFFF",
                                facecolor="#10B981", alpha=0.45, label="L2 Reconciled Window")
    ax.add_patch(box_rec)

    cbar = fig.colorbar(cf, ax=ax, pad=0.02)
    cbar.set_label(r"Effective Crosslink Degree $\chi$", fontsize=8.2)
    ax.set_xlabel("Crosslinker Mass Fraction (wt%)")
    ax.set_ylabel("Twin-Screw Speed (rpm)")
    ax.set_title("(a) Crosslink Degree Map & Spec Ambiguity")
    ax.legend(loc="lower left", fontsize=7.4, frameon=True, facecolor="white", framealpha=0.88)

    # Panel (b): Fundamental Pore Volume vs Mechanical Strength Pareto Plane
    ax = axes[1]
    act_vals = np.linspace(0.25, 0.92, 80)
    for chi_lbl, w_val, col, ls in [
        (r"Under-crosslinked ($\chi\approx0.48$, soft)", 0.255, PALETTE["amber"], "--"),
        (r"Optimal Hybrid ($\chi\approx0.65$, soft/hard)", 0.302, PALETTE["teal"], "-"),
        (r"Over-crosslinked + QI ($\chi\approx0.78$, brittle)", 0.345, PALETTE["crimson"], ":"),
    ]:
        qi_use = 0.12 if "QI" in chi_lbl else 0.02
        props = porous_carbon_properties(w_val, 260.0, 150.0, act_vals, qi_exog=qi_use)
        ax.plot(props["V_pore"], props["sigma_p"], color=col, linestyle=ls, lw=2.2, label=chi_lbl)

    # Highlight Target Box: V_pore in [0.90, 1.20], sigma_p > 200 MPa
    tbox = patches.Rectangle((0.90, 200.0), 0.30, 140.0, facecolor=PALETTE["mint"], alpha=0.18,
                             edgecolor=PALETTE["mint"], lw=1.6, linestyle="-")
    ax.add_patch(tbox)
    ax.text(1.05, 318.0, "Target Box\n" + r"$V_p\in[0.9,1.2]$" + "\n" + r"$\sigma_p>200$ MPa",
            ha="center", va="top", fontsize=7.5, fontweight="bold", color="#065F46")

    # Overlay scatter sample of MC outcomes (subsampled for visual clarity)
    rng_vis = np.random.default_rng(7)
    idx_sub = rng_vis.choice(len(mc["unreconciled"]["raw"]["V_pore"]), 350, replace=False)
    ax.scatter(mc["unreconciled"]["raw"]["V_pore"][idx_sub], mc["unreconciled"]["raw"]["sigma_p"][idx_sub],
               s=8, alpha=0.25, color=PALETTE["crimson"], label="Unreconciled MC")
    ax.scatter(mc["compensated_L3L4"]["raw"]["V_pore"][idx_sub], mc["compensated_L3L4"]["raw"]["sigma_p"][idx_sub],
               s=8, alpha=0.35, color=PALETTE["navy"], label="L3/L4 Compensated MC")

    ax.set_xlim(0.55, 1.32)
    ax.set_ylim(100, 345)
    ax.set_xlabel(r"Total Pore Volume $V_{\mathrm{pore}}$ ($\mathrm{cm}^3/\mathrm{g}$)")
    ax.set_ylabel(r"Single-Particle Strength $\sigma_p$ (MPa)")
    ax.set_title(r"(b) $V_{\mathrm{pore}}$–$\sigma_p$ Trade-Off & Hybrid Window")
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.legend(loc="lower left", fontsize=7.0, frameon=True, facecolor="white", framealpha=0.9)

    # Panel (c): Batch CV (%) Comparison against 5% Consistency Ceiling
    ax = axes[2]
    metrics = [r"$V_{\mathrm{pore}}$", r"$\sigma_p$", r"$\chi$", "Feasible\nYield (%)"]
    unrec_vals = [
        mc["unreconciled"]["stats"]["V_pore"]["cv_pct"],
        mc["unreconciled"]["stats"]["sigma_p"]["cv_pct"],
        mc["unreconciled"]["stats"]["chi"]["cv_pct"],
        mc["unreconciled"]["stats"]["feasible_rate_pct"],
    ]
    rec_vals = [
        mc["reconciled_L2"]["stats"]["V_pore"]["cv_pct"],
        mc["reconciled_L2"]["stats"]["sigma_p"]["cv_pct"],
        mc["reconciled_L2"]["stats"]["chi"]["cv_pct"],
        mc["reconciled_L2"]["stats"]["feasible_rate_pct"],
    ]
    comp_vals = [
        mc["compensated_L3L4"]["stats"]["V_pore"]["cv_pct"],
        mc["compensated_L3L4"]["stats"]["sigma_p"]["cv_pct"],
        mc["compensated_L3L4"]["stats"]["chi"]["cv_pct"],
        mc["compensated_L3L4"]["stats"]["feasible_rate_pct"],
    ]

    # Plot only the 3 CV metrics on left axis and Feasible Yield on right axis
    x_cv = np.arange(3)
    w = 0.25
    b1 = ax.bar(x_cv - w, unrec_vals[:3], width=w, color=PALETTE["crimson"], alpha=0.9, label="Unreconciled")
    b2 = ax.bar(x_cv, rec_vals[:3], width=w, color=PALETTE["amber"], alpha=0.9, label="L1+L2 Reconciled")
    b3 = ax.bar(x_cv + w, comp_vals[:3], width=w, color=PALETTE["teal"], alpha=0.9, label="L3/L4 Compensated")
    ax.axhline(5.0, color=PALETTE["navy"], linestyle="--", lw=1.5, label="5% Batch CV Ceiling")

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.4, f"{h:.1f}%",
                    ha="center", va="bottom", fontsize=7.0, fontweight="bold")

    ax.set_xticks(x_cv)
    ax.set_xticklabels([r"Pore Vol. $V_p$", r"Strength $\sigma_p$", r"Crosslink $\chi$"])
    ax.set_ylabel("Batch-to-Batch CV (%)")
    ax.set_ylim(0, max(unrec_vals[:3]) * 1.48)
    ax.set_title("(c) Batch Variance vs. 5% Pilot Limit")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(loc="upper left", ncol=2, fontsize=6.8, frameon=True, facecolor="white", framealpha=0.95)

    # Inset text box placed cleanly above the first two bars without overlapping any bar label
    ax.text(
        0.04, 0.77,
        f"Target-Box Yield:\n• Unreconciled: {unrec_vals[3]:.1f}%\n• L1+L2 Reconciled: {rec_vals[3]:.1f}%\n• L3/L4 Compensated: {comp_vals[3]:.1f}%",
        transform=ax.transAxes, fontsize=7.0, va="top", ha="left",
        bbox=dict(boxstyle="round,pad=0.32", facecolor="#F8FAFC", edgecolor=PALETTE["slate"], alpha=0.95),
    )

    fig.tight_layout(w_pad=2.0)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig3_epistemic_to_performance_propagation.{ext}")
    plt.close(fig)


def plot_fig4_mobo(mobo: dict):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.2))
    iters = np.arange(1, len(mobo["unreconciled_doe"]["best_curve_mean"]) + 1)

    styles = [
        ("unreconciled_doe", "Unreconciled Random/Grid DoE (Spec Drift)", PALETTE["crimson"], "--"),
        ("blackbox_bo", "Reconciled Black-Box GP-BO (No Physics Prior)", PALETTE["amber"], "-."),
        ("physics_artifact_bo", "Provenance + Physics-Constrained BO Artifact (L1–L3)", PALETTE["teal"], "-"),
    ]

    for key, label, col, ls in styles:
        m = np.asarray(mobo[key]["best_curve_mean"])
        s = np.asarray(mobo[key]["best_curve_std"])
        ax1.plot(iters, m, color=col, linestyle=ls, lw=2.2, label=label)
        ax1.fill_between(iters, m - s, m + s, color=col, alpha=0.14)

        hm = np.asarray(mobo[key]["hits_curve_mean"])
        hs = np.asarray(mobo[key]["hits_curve_std"])
        ax2.plot(iters, hm, color=col, linestyle=ls, lw=2.2, label=label)
        ax2.fill_between(iters, np.maximum(hm - hs, 0), hm + hs, color=col, alpha=0.14)

    ax1.set_xlabel("Experimental Evaluation Iteration")
    ax1.set_ylabel("Best Composite Performance Utility")
    ax1.set_title("(a) Multi-Objective Porous Carbon Utility Trajectory")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.92)

    ax2.set_xlabel("Experimental Evaluation Iteration")
    ax2.set_ylabel("Cumulative Target-Box Feasible Trials")
    ax2.set_title("(b) Sample Efficiency Inside Target Performance Box")
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.92)

    fig.tight_layout(w_pad=2.4)
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig4_mobo_artifact_possibility_benchmark.{ext}")
    plt.close(fig)


def main():
    # Compute exact deterministic kinetic shift metrics
    xl_only_ratio = (0.324 / 0.300) ** ALPHA_XL
    net_rate_ratio = float(kinetic_rate_ratio(0.324, 0.300))
    rpm_rtd_factor = (400.0 / 200.0) ** (-GAMMA_RPM)
    q_rtd_factor = 137.5 / 185.0
    da_min = float(damkohler_number(0.300, 400.0, 185.0))
    da_max = float(damkohler_number(0.324, 200.0, 137.5))
    da_span_ratio = da_max / da_min

    mc = run_monte_carlo(n_samples=10000, seed=2026)
    mobo = run_mobo_benchmark(n_seeds=20, n_iters=40, n_init=6)

    plot_fig1_architecture()
    plot_fig2_empirical_grounding()
    plot_fig3_propagation(mc)
    plot_fig4_mobo(mobo)

    summary = {
        "deterministic_propagation": {
            "xl_term_rate_ratio_324_vs_300": round(xl_only_ratio, 4),
            "xl_term_shift_pct": round((xl_only_ratio - 1.0) * 100.0, 2),
            "net_isothermal_rate_ratio_324_vs_300": round(net_rate_ratio, 4),
            "net_isothermal_shift_pct": round((net_rate_ratio - 1.0) * 100.0, 2),
            "rpm_rtd_factor_400_vs_200": round(rpm_rtd_factor, 4),
            "throughput_rtd_factor_185_vs_137_5": round(q_rtd_factor, 4),
            "Da_min_unreconciled": round(da_min, 4),
            "Da_max_unreconciled": round(da_max, 4),
            "Da_span_ratio_unreconciled": round(da_span_ratio, 3),
        },
        "monte_carlo_10000": {
            k: v["stats"] for k, v in mc.items()
        },
        "mobo_benchmark_20seeds_40iters": {
            k: {kk: vv for kk, vv in v.items() if not kk.endswith("_mean") or not isinstance(vv, list)}
            for k, v in mobo.items()
        },
    }

    with open(RES_DIR / "simulation_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
