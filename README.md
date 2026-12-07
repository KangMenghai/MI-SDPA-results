# MI-SDPA forecast evaluation results

This archive contains aggregate measurements for Montréal Weather and Exchange Rate. Each forecasting model used a 96-step input to predict 48 or 96 steps. The experiment covered three models (DLinear, FreTS and PatchTST) and three training seeds.

On Montréal Weather with DLinear and a 48-step horizon, mean MSE over three seeds at target MAP 0.05 was 23.31 for TSFAdv under our evaluation protocol, 23.63 for our TCA adaptation, and 26.62 for MI-SDPA. Clean MSE was 23.20. [Per-seed measurements](supplement/weather_dlinear_h48.csv) · [Protocol and method differences](supplement/weather_comparison.md)

Run the following command with Python 3.8 or later. It reads the accompanying CSV files and prints the numerical results for Tables 1–2 and Figures 2–4. It uses the Python standard library and requires no network access.

```shell
python3 summarize.py
```

| File | Rows | Unit of observation |
| --- | ---: | --- |
| results/clean.csv | 36 | One clean evaluation per dataset, model, horizon and seed |
| results/main.csv | 216 | One direct evaluation per setting, seed and method |
| results/ablation.csv | 144 | A matched pair of full and reduced evaluations, with four comparisons per setting and seed |
| results/sensitivity.csv | 198 | One evaluation per setting, seed and tested parameter value |
| results/transfer.csv | 432 | One evaluation per dataset, horizon, ordered pair of distinct models, seed and method |

## Reading the tables

MSE is measured after reversing input-data scaling for the forecast targets. The CSV values are in original units. Table 1 multiplies Exchange Rate MSE by 10,000 for display. Each attack cell shows the mean and sample standard deviation across three seeds. Clean cells show their mean. At target MAP 0.05, MI-SDPA has higher mean MSE than each of the five original baselines in 10 of 12 settings.

MAP is measured in model-input coordinates and matched as a test-set average per setting and seed. The main results come directly from measured evaluations at the calibrated budgets. The ablation, sensitivity and transfer records use interpolation between neighbouring measured budgets. MAPD is in radians, averaged over eligible Fourier frequencies and variables within each input and then over test inputs.

Table 2 compares each reduced variant with its own corresponding full-method evaluation. Each percentage is calculated within a matched pair as `100 × (reduced / full − 1)` and then averaged over 36 pairs. The plain phase-gradient comparison retains the same selected frequencies. Its full-method reference comes from the paired control experiment. The other three comparisons use the full-method reference from the component ablations.

## Reading the figures

Figure 2 first computes the relative increase in MSE against the archived clean reference for each setting and seed. Each method's mean is calculated across the 18 setting–seed combinations per dataset. The MSE-increase ratio uses the largest baseline mean and the phase-deviation ratio uses the smallest baseline mean. The direct clean replay in clean.csv and the archived reference used in main.csv agree at the precision shown in Table 1.

Figure 3 reports three-seed means. For Exchange Rate, the configuration label gives the coupling weight in thousandths (for example, lambda0200 means 0.2). For Weather, topk10bins means a cap of ten selected bins. The script prints the underlying means in original units and radians.

Figure 4 compares methods within each direction after averaging across the three seeds. Each margin is relative to the largest mean MSE among the five transferred baselines for that direction. Twenty-two of 24 margins are positive. The original experiment used observed future values in retrospective evaluation, including transfer. Transfer generation used the source model without queries to the target.

This archive supports numerical reanalysis of previously computed results. The single-window illustration in Figure 1, the underlying measurements at individual time points and the model-training materials are outside its scope.

## Optional frequency-selection control

The supplement directory contains a pre-submission paired comparison on Weather of dominant frequencies with an equally large random selection. The supplemental README describes the 18 pairs and the coverage of Exchange Rate. Run `python3 summarize.py --support-control` to print just this comparison.


## Supplemental comparisons

The two added baselines cover Weather / DLinear / H48 and three seeds. The data sheet gives their evaluation references, implementation differences, measured MAP and original-unit MSE. [Weather comparison](supplement/weather_comparison.md)

The distortion table summarizes the window peaks and MAPD of the six original Table 1 methods across all 36 setting–seed pairs. [Table 1 distortion](supplement/table1_distortion.md)
