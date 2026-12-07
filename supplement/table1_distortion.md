# Distortion in Table 1

`table1_distortion.csv` covers the 216 direct Table 1 runs at target MAP 0.05. The two Weather H48 supplemental baselines are evaluated separately in `weather_dlinear_h48.csv`.

For each window, the peak is the largest absolute input change across all times and variables. Each row reports the arithmetic mean of these peaks over the test windows. Peaks are measured in model-input units.

The two MAPD columns measure absolute wrapped phase changes in radians. Within a run, the sum of phase changes is divided by the total number of included bin observations across windows and variables. The eligible-bin calculation includes unchanged bins. For the dominant-bin calculation, all methods are evaluated on the same dominant frequencies from the corresponding clean inputs. The final summary gives equal weight to each of the 36 setting–seed pairs per method.

| Method | Mean window peak | Eligible-bin MAPD | Dominant-bin MAPD |
| --- | ---: | ---: | ---: |
| FGSM | 0.050000 | 0.710284 | 0.175401 |
| BIM | 0.052680 | 0.698690 | 0.184092 |
| MI-FGSM | 0.052568 | 0.699968 | 0.181312 |
| PGD | 0.052852 | 0.698713 | 0.184166 |
| Fre-CW | 0.057471 | 0.697293 | 0.157290 |
| MI-SDPA | 0.400463 | 0.022312 | 0.259440 |

From the archive root, run `python3 summarize.py --distortion`.
