"""Compare the G1 walking trials in two CSV files. Python 3.9+, standard library."""

from csv import DictReader
from pathlib import Path
from statistics import mean, stdev
from math import isfinite

ROOT = Path(__file__).resolve().parent
DIRECTIONS = {0: "Headwind", 90: "From left", -90: "From right", 180: "Tailwind"}
CASES = [(case, angle) for case in ("steady", "gusts") for angle in DIRECTIONS]


def records(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        for row in DictReader(f):
            yield (row["condition"], int(row["wind_from_deg"])), row


def speed(value):
    x = float(value)
    if not isfinite(x) or x <= 0:
        raise ValueError("Expected a positive finite wind speed")
    return x


def compare():
    baseline = {}
    for key, row in records("baseline.csv"):
        if key in baseline or int(row["n"]) != 5:
            raise ValueError(f"Invalid baseline group {key}")
        baseline[key] = speed(row["mean_mps"]), float(row["sd_mps"])

    trials = {key: {} for key in CASES}
    for key, row in records("ppo_v7.csv"):
        seed = int(row["seed"])
        if seed in trials[key]:
            raise ValueError(f"Repeated seed {seed} for {key}")
        trials[key][seed] = speed(row["fall_speed_mps"])

    if set(baseline) != set(CASES):
        raise ValueError("Baseline groups do not match the eight wind conditions")
    for key, by_seed in trials.items():
        if set(by_seed) != set(range(5)):
            raise ValueError(f"Expected seeds 0 through 4 for {key}")
        b, b_sd = baseline[key]
        p = mean(by_seed.values())
        yield (*key, b, b_sd, p, stdev(by_seed.values()), p - b, 100 * (p - b) / b)


if __name__ == "__main__":
    print("Wind speed at fall (m/s)    Pretrained      PPO v7     Change")
    print("Condition  Direction        Mean ± SD      Mean ± SD    m/s     %")
    for case, angle, b, bs, p, ps, diff, pct in compare():
        print(f"{case:<10} {DIRECTIONS[angle]:<13} {b:4.1f} ± {bs:4.2f}   "
              f"{p:4.1f} ± {ps:4.2f}   {diff:+4.1f}  {pct:+5.1f}%")
