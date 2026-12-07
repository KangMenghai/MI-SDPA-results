# Weather / DLinear / H48

The supplemental comparison covers one setting from Table 1. All methods were scored on the same 1,614 test windows per training seed, using a 96-step history, 17 variables and a 48-step horizon. The data split and scaler were shared across the three seeds. Each seed used its own DLinear checkpoint. Forecasts were scored against observed future values after reversing the scaling.

`weather_dlinear_h48.csv` gives the measured MAP and original-unit MSE for each of the three seeds. Each perturbed row is a directly measured point within 0.00001 of MAP 0.05. Clean has MAP zero. The original methods use the direct Table 1 evaluations. For each supplemental baseline the recorded evaluation closest to the target MAP was selected. The reported mean and sample SD give equal weight to the three seeds.

| Method | Mean MSE | Sample SD |
| --- | ---: | ---: |
| Clean | 23.196708 | 0.246486 |
| TSFAdv (local protocol) | 23.309177 | 0.232055 |
| TCA adaptation | 23.625572 | 0.209014 |
| MI-SDPA | 26.621032 | 0.334870 |

The CSV uses the short labels TSFAdv and TCA for this TSFAdv evaluation and our TCA adaptation.

- TSFAdv uses black-box access. Its local evaluation uses the clean forecast as the reference for generating inputs. Han et al. report DTW and SME under a query budget. Here the reported outcome is MSE at matched MAP. [Han et al., ICML 2026](https://proceedings.mlr.press/v306/han26d.html)
- TCA uses white-box access and observed future values, as does MI-SDPA in the reported benchmark. Algorithm 1 in Shen and Li checks the same candidate in both comparisons. The local adaptation applies its second check to the sequence accepted or substituted by the first. The paper evaluates different datasets and forecasting models. These rows document the local adaptation. [Shen and Li, ESWA 2025](https://doi.org/10.1016/j.eswa.2024.125950)

From the archive root, run `python3 supplement/summarize_weather.py` to print all nine methods.
