"""Print descriptive paper results from the supplied aggregate CSVs (Python 3)."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

DATA = Path(__file__).resolve().parent / "results"
PROPOSED = "MI-SDPA"
BASELINES = ("FGSM", "BIM", "MI-FGSM", "PGD", "Fre-CW")


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def groups(rows, fields):
    result = defaultdict(list)
    for row in rows:
        result[tuple(row[field] for field in fields)].append(row)
    return result


def values(rows, field):
    return [float(row[field]) for row in rows]


def write_main_table(main):
    settings = ["dataset", "forecaster", "horizon"]
    clean = groups(read("clean.csv"), settings)
    first = 0
    higher_than_clean = 0
    print("Table 1: original-unit forecast MSE; sample SD across three seeds")
    print("Dataset, Forecaster, H, Clean, " + ", ".join(BASELINES + (PROPOSED,)))
    for key, rows in sorted(groups(main, settings).items()):
        methods = groups(rows, ["method"])
        scores = {name: values(methods[(name,)], "mse_original") for name in BASELINES + (PROPOSED,)}
        clean_mean = mean(values(clean[key], "mse_original"))
        first += mean(scores[PROPOSED]) > max(mean(scores[name]) for name in BASELINES)
        higher_than_clean += mean(scores[PROPOSED]) > clean_mean
        scale = 10000 if key[0] == "exchange_rate" else 1
        cells = [f"{mean(x)*scale:.2f} ({stdev(x)*scale:.2f})" for x in scores.values()]
        print(", ".join([*key, f"{scale*clean_mean:.2f}", *cells]))
    print(f"Higher than clean: {higher_than_clean}/12. Higher than all five baselines: {first}/12.")


def write_ablations():
    print("\nTable 2: mean paired percentage changes, reduced relative to full")
    for (name,), rows in groups(read("ablation.csv"), ["reduced_variant"]).items():
        def changes(reduced, full):
            return [100 * (float(row[reduced]) / float(row[full]) - 1) for row in rows]
        error = changes("reduced_mse", "full_mse")
        phase = changes("reduced_phase_deviation_rad", "full_phase_deviation_rad")
        wins = sum(float(row["full_mse"]) > float(row["reduced_mse"]) for row in rows)
        print(f"{name}: MSE {mean(error):+.2f}%, phase {mean(phase):+.2f}%, full MSE higher {wins}/{len(rows)}")


def write_dataset_ratios(main):
    print("\nFigure 2: per-dataset ratios relative to separately chosen baseline references")
    for (dataset,), rows in sorted(groups(main, ["dataset"]).items()):
        error, phase = {}, {}
        for (method,), records in groups(rows, ["method"]).items():
            error[method] = mean(float(r["mse_original"]) / float(r["reference_clean_mse"]) - 1 for r in records)
            phase[method] = mean(values(records, "mean_phase_deviation_rad"))
        error_reference = max(BASELINES, key=error.get)
        phase_reference = min(BASELINES, key=phase.get)
        print(f"{dataset}: error {error[PROPOSED]/error[error_reference]:.6f} vs {error_reference}; "
              f"phase {phase[PROPOSED]/phase[phase_reference]:.6f} vs {phase_reference}")


def write_sensitivity():
    print("\nFigure 3: three-seed mean original-unit MSE and eligible-bin phase deviation (radians)")
    for key, rows in sorted(groups(read("sensitivity.csv"), ["dataset", "forecaster", "horizon", "configuration"]).items()):
        print(*key, f"{mean(values(rows,'mse_original')):.9g}", f"{mean(values(rows,'mean_phase_deviation_rad')):.9g}")


def write_transfer():
    print("\nFigure 4: mean target MSE margin relative to strongest transferred baseline")
    wins = 0
    for key, rows in sorted(groups(read("transfer.csv"), ["dataset", "horizon", "source_model", "target_model"]).items()):
        means = {name: mean(values(group, "mse_original")) for (name,), group in groups(rows, ["method"]).items()}
        margin = 100 * (means[PROPOSED] / max(means[name] for name in BASELINES) - 1)
        wins += margin > 0
        print(*key, f"{margin:+.1f}%")
    print(f"Positive transfer margins: {wins}/24")


def write_support_control():
    path = DATA.parent / "supplement" / "weather_support_control.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    percentages = [
        100 * (float(row["dominant_MSE_original"]) / float(row["random_MSE_original"]) - 1)
        for row in rows
    ]
    higher = sum(effect > 0 for effect in percentages)
    print(f"Weather dominant vs random: {higher}/{len(rows)} positive; "
          f"mean paired original-unit MSE increase {mean(percentages):.6f}%")


def write_distortion():
    path = DATA.parent / "supplement" / "table1_distortion.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    print("method,n_runs,mean_window_peak,eligible_bin_mapd_rad,dominant_bin_mapd_rad")
    for (method,), group in sorted(groups(rows, ["method"]).items()):
        metrics = ["mean_window_peak", "eligible_bin_mapd_rad", "dominant_bin_mapd_rad"]
        means = [f"{mean(values(group, field)):.6f}" for field in metrics]
        print(",".join([method, str(len(group)), *means]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--support-control", action="store_true", help="Summarize the optional Weather comparison.")
    parser.add_argument("--distortion", action="store_true", help="Summarize Table 1 window peaks and MAPD.")
    args = parser.parse_args()
    if args.distortion:
        write_distortion()
        raise SystemExit(0)
    if args.support_control:
        write_support_control()
        raise SystemExit(0)
    main_results = read("main.csv")
    write_main_table(main_results)
    write_ablations()
    write_dataset_ratios(main_results)
    write_sensitivity()
    write_transfer()
