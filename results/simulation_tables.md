# Exact Simulation Summary Tables

## Deterministic

- xl_term_rate_ratio_324_vs_300: 1.2696
- xl_term_shift_pct: 26.96
- net_isothermal_rate_ratio_324_vs_300: 1.2079
- net_isothermal_shift_pct: 20.79
- rpm_rtd_factor_400_vs_200: 0.7579
- throughput_rtd_factor_185_vs_137_5: 0.7432
- Da_min_unreconciled: 0.7166
- Da_max_unreconciled: 1.5367
- Da_span_ratio_unreconciled: 2.144

## Monte Carlo (N=10000)

### unreconciled
- Da: {'mean': 1.0397, 'std': 0.1372, 'cv_pct': 13.19}
- chi: {'mean': 0.6222, 'std': 0.0491, 'cv_pct': 7.88}
- V_pore: {'mean': 0.929, 'std': 0.0409, 'cv_pct': 4.4}
- f_micro: {'mean': 93.9311, 'std': 0.3352, 'cv_pct': 0.36}
- d_pore: {'mean': 1.7046, 'std': 0.037, 'cv_pct': 2.17}
- sigma_p: {'mean': 230.0156, 'std': 8.3163, 'cv_pct': 3.62}
- ice_pct: {'mean': 94.7272, 'std': 0.217, 'cv_pct': 0.23}
- q_sic: {'mean': 1951.8666, 'std': 42.1513, 'cv_pct': 2.16}
- feasible_rate_pct: 78.46
- gelation_risk_pct: 0.17
- soft_collapse_pct: 7.03
### reconciled_L2
- Da: {'mean': 1.0684, 'std': 0.0532, 'cv_pct': 4.98}
- chi: {'mean': 0.6339, 'std': 0.0191, 'cv_pct': 3.02}
- V_pore: {'mean': 0.9491, 'std': 0.0178, 'cv_pct': 1.88}
- f_micro: {'mean': 93.997, 'std': 0.1622, 'cv_pct': 0.17}
- d_pore: {'mean': 1.693, 'std': 0.0191, 'cv_pct': 1.13}
- sigma_p: {'mean': 231.522, 'std': 3.8621, 'cv_pct': 1.67}
- ice_pct: {'mean': 94.7369, 'std': 0.1094, 'cv_pct': 0.12}
- q_sic: {'mean': 1971.6673, 'std': 17.6142, 'cv_pct': 0.89}
- feasible_rate_pct: 99.48
- gelation_risk_pct: 0.0
- soft_collapse_pct: 0.0
### compensated_L3L4
- Da: {'mean': 1.0501, 'std': 0.0047, 'cv_pct': 0.45}
- chi: {'mean': 0.6281, 'std': 0.0071, 'cv_pct': 1.14}
- V_pore: {'mean': 0.9501, 'std': 0.0104, 'cv_pct': 1.1}
- f_micro: {'mean': 94.007, 'std': 0.1376, 'cv_pct': 0.15}
- d_pore: {'mean': 1.6927, 'std': 0.0115, 'cv_pct': 0.68}
- sigma_p: {'mean': 231.253, 'std': 3.2139, 'cv_pct': 1.39}
- ice_pct: {'mean': 94.7356, 'std': 0.0938, 'cv_pct': 0.1}
- q_sic: {'mean': 1972.6809, 'std': 11.4177, 'cv_pct': 0.58}
- feasible_rate_pct: 100.0
- gelation_risk_pct: 0.0
- soft_collapse_pct: 0.0

## MOBO (20 seeds, 40 iters)

### unreconciled_doe
- final_best_mean: 0.7663
- final_best_std: 0.0205
- iter15_best_mean: 0.7509
- final_cum_hits_mean: 6.6
- final_cum_hits_std: 2.48
- hit_rate_pct: 16.5
### blackbox_bo
- final_best_mean: 0.8116
- final_best_std: 0.0043
- iter15_best_mean: 0.7962
- final_cum_hits_mean: 21.6
- final_cum_hits_std: 2.03
- hit_rate_pct: 54.0
### physics_artifact_bo
- final_best_mean: 0.8136
- final_best_std: 0.0046
- iter15_best_mean: 0.7979
- final_cum_hits_mean: 26.0
- final_cum_hits_std: 2.1
- hit_rate_pct: 65.0