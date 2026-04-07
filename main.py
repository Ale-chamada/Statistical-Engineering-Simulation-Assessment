#the entry point to run the project.
import json
from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes


def run_stats():
    with open("data/sample_salaries.json") as f:
        data = json.load(f)

    engine = StatEngine(data)

    print("=== STATISTICAL ANALYSIS ===")
    print("Mean:", engine.get_mean())
    print("Median:", engine.get_median())
    print("Mode:", engine.get_mode())
    print("Sample Variance:", engine.get_variance(True))
    print("Population Variance:", engine.get_variance(False))
    print("Standard Deviation:", engine.get_standard_deviation())
    print("Outliers:", engine.get_outliers())


def run_simulation():
    print("\n=== MONTE CARLO SIMULATION ===")

    for days in [100, 1000, 10000]:
        prob, crashes = simulate_crashes(days)
        print(f"\nDays: {days}")
        print(f"Crashes: {crashes}")
        print(f"Simulated Probability: {prob:.5f}")


if __name__ == "__main__":
    run_stats()
    run_simulation()