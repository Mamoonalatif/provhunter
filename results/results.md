# Plain attacks

SYNTHETIC logs, 10 seeds. Target false-alarm rate per benign node: 1%.

## Test period

| method | AUPRC | false alarm rate | recall | precision |
|---|---|---|---|---|
| baseline: rarity count | 0.843 ± 0.028 | 0.012 ± 0.005 | 1.000 ± 0.000 | 0.740 ± 0.082 |
| baseline: isolation forest | 0.311 ± 0.028 | 0.000 ± 0.000 | 0.189 ± 0.029 | 1.000 ± 0.000 |
| gnn | 0.748 ± 0.031 | 0.005 ± 0.002 | 0.703 ± 0.042 | 0.830 ± 0.065 |
| gnn x rarity (ProvHunter) | 0.785 ± 0.031 | 0.006 ± 0.003 | 0.757 ± 0.050 | 0.801 ± 0.080 |
| ablation: rarity without time decay | 0.785 ± 0.031 | 0.006 ± 0.003 | 0.757 ± 0.050 | 0.801 ± 0.080 |

## Drift period (new benign software)

| method | AUPRC | false alarm rate | recall | precision |
|---|---|---|---|---|
| baseline: rarity count | 0.061 ± 0.005 | 0.294 ± 0.020 | 1.000 ± 0.000 | 0.060 ± 0.005 |
| baseline: isolation forest | 0.244 ± 0.036 | 0.008 ± 0.009 | 0.187 ± 0.040 | 0.519 ± 0.337 |
| gnn | 0.137 ± 0.052 | 0.140 ± 0.010 | 0.700 ± 0.062 | 0.086 ± 0.008 |
| gnn x rarity (ProvHunter) | 0.138 ± 0.052 | 0.144 ± 0.014 | 0.752 ± 0.059 | 0.090 ± 0.008 |
| ablation: rarity without time decay | 0.138 ± 0.052 | 0.144 ± 0.014 | 0.752 ± 0.059 | 0.090 ± 0.008 |

## Attack subgraph: steiner (attacked host-days, test period)

| method | precision | recall | nodes returned |
|---|---|---|---|
| baseline: rarity count | 0.832 ± 0.041 | 1.000 ± 0.000 | 10.200 ± 0.513 |
| baseline: isolation forest | 1.000 ± 0.000 | 0.191 ± 0.029 | 1.587 ± 0.238 |
| gnn | 0.876 ± 0.050 | 0.905 ± 0.055 | 8.725 ± 0.707 |
| gnn x rarity (ProvHunter) | 0.848 ± 0.060 | 0.877 ± 0.049 | 8.762 ± 0.710 |
| ablation: rarity without time decay | 0.848 ± 0.060 | 0.877 ± 0.049 | 8.762 ± 0.710 |

## Attack subgraph: neighbourhood (attacked host-days, test period)

| method | precision | recall | nodes returned |
|---|---|---|---|
| baseline: rarity count | 0.724 ± 0.039 | 1.000 ± 0.000 | 11.875 ± 0.703 |
| baseline: isolation forest | 0.801 ± 0.039 | 0.712 ± 0.029 | 7.562 ± 0.498 |
| gnn | 0.758 ± 0.025 | 1.000 ± 0.000 | 11.162 ± 0.465 |
| gnn x rarity (ProvHunter) | 0.750 ± 0.030 | 1.000 ± 0.000 | 11.312 ± 0.543 |
| ablation: rarity without time decay | 0.750 ± 0.030 | 1.000 ± 0.000 | 11.312 ± 0.543 |

# Disguised payload

SYNTHETIC logs, 10 seeds. Target false-alarm rate per benign node: 1%.

## Test period

| method | AUPRC | false alarm rate | recall | precision |
|---|---|---|---|---|
| baseline: rarity count | 0.846 ± 0.024 | 0.012 ± 0.005 | 1.000 ± 0.000 | 0.740 ± 0.067 |
| baseline: isolation forest | 0.285 ± 0.027 | 0.000 ± 0.000 | 0.180 ± 0.037 | 1.000 ± 0.000 |
| gnn | 0.711 ± 0.022 | 0.004 ± 0.002 | 0.656 ± 0.059 | 0.828 ± 0.056 |
| gnn x rarity (ProvHunter) | 0.756 ± 0.030 | 0.006 ± 0.002 | 0.772 ± 0.052 | 0.813 ± 0.062 |
| ablation: rarity without time decay | 0.757 ± 0.030 | 0.006 ± 0.002 | 0.772 ± 0.052 | 0.813 ± 0.062 |

## Drift period (new benign software)

| method | AUPRC | false alarm rate | recall | precision |
|---|---|---|---|---|
| baseline: rarity count | 0.061 ± 0.005 | 0.293 ± 0.020 | 1.000 ± 0.000 | 0.060 ± 0.005 |
| baseline: isolation forest | 0.208 ± 0.050 | 0.008 ± 0.009 | 0.184 ± 0.044 | 0.525 ± 0.334 |
| gnn | 0.164 ± 0.069 | 0.140 ± 0.010 | 0.655 ± 0.062 | 0.081 ± 0.011 |
| gnn x rarity (ProvHunter) | 0.166 ± 0.069 | 0.143 ± 0.014 | 0.773 ± 0.071 | 0.092 ± 0.009 |
| ablation: rarity without time decay | 0.166 ± 0.069 | 0.143 ± 0.014 | 0.773 ± 0.071 | 0.092 ± 0.009 |

## Attack subgraph: steiner (attacked host-days, test period)

| method | precision | recall | nodes returned |
|---|---|---|---|
| baseline: rarity count | 0.837 ± 0.029 | 1.000 ± 0.000 | 10.075 ± 0.412 |
| baseline: isolation forest | 0.963 ± 0.080 | 0.181 ± 0.036 | 1.500 ± 0.306 |
| gnn | 0.878 ± 0.046 | 0.820 ± 0.063 | 7.912 ± 0.900 |
| gnn x rarity (ProvHunter) | 0.862 ± 0.040 | 0.903 ± 0.052 | 8.850 ± 0.682 |
| ablation: rarity without time decay | 0.862 ± 0.040 | 0.903 ± 0.052 | 8.850 ± 0.682 |

## Attack subgraph: neighbourhood (attacked host-days, test period)

| method | precision | recall | nodes returned |
|---|---|---|---|
| baseline: rarity count | 0.730 ± 0.016 | 1.000 ± 0.000 | 11.662 ± 0.411 |
| baseline: isolation forest | 0.783 ± 0.076 | 0.664 ± 0.105 | 6.950 ± 1.110 |
| gnn | 0.759 ± 0.015 | 0.973 ± 0.030 | 10.762 ± 0.469 |
| gnn x rarity (ProvHunter) | 0.751 ± 0.024 | 1.000 ± 0.000 | 11.213 ± 0.506 |
| ablation: rarity without time decay | 0.751 ± 0.024 | 1.000 ± 0.000 | 11.213 ± 0.506 |
