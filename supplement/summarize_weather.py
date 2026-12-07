"""Summarize the accompanying forecast MSE values; uses only Python's standard library."""

import csv
import math
from pathlib import Path
from statistics import mean, stdev

METHODS = ("Clean", "FGSM", "BIM", "MI-FGSM", "PGD", "Fre-CW", "TSFAdv", "TCA", "MI-SDPA")
SEEDS = {2026, 2027, 2028}


def main():
    path = Path(__file__).with_name("weather_dlinear_h48.csv")
    results = {method: {} for method in METHODS}
    with path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            method = row["method"]
            seed = int(row["seed"])
            if method not in results or seed not in SEEDS or seed in results[method]:
                raise ValueError(f"Unexpected method or seed, or duplicate row: {method}, {seed}")
            if int(row["n_test_windows"]) != 1614:
                raise ValueError(f"Unexpected number of test windows: {method}, {seed}")
            measured_map = float(row["measured_map"])
            matched = measured_map == 0 if method == "Clean" else abs(measured_map - 0.05) <= 1e-5
            mse = float(row["mse_original"])
            if not matched or not math.isfinite(mse) or mse < 0:
                raise ValueError(f"Invalid MAP or MSE: {method}, {seed}")
            results[method][seed] = (measured_map, mse)
    print("method,mean_map,mean_mse_original,sample_sd_mse_original")
    for method, rows in results.items():
        if set(rows) != SEEDS:
            raise ValueError(f"Incomplete seed coverage: {method}")
        maps, mses = zip(*rows.values())
        print(f"{method},{mean(maps):.8f},{mean(mses):.6f},{stdev(mses):.6f}")


if __name__ == "__main__":
    main()
