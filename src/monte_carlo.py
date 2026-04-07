#src contains the main logic of the project.
#contains probability simulation.
import random

def simulate_crashes(days: int, p_crash: float = 0.045):
    crashes = 0
    for _ in range(days):
        if random.random() < p_crash:
            crashes += 1
    probability = crashes / days
    return probability, crashes   

def run_simulation_report():
    test_days = [10, 100, 1000, 10000, 100000]
    print(f"{'Days':<10} | {'Simulated Prob':<15} | {'Deviation'}")
    print("-" * 45)
    for d in test_days:
        prob = simulate_crashes(d)
        dev = abs(prob - 0.045)
        print(f"{d:<10} | {prob:<15.5f} | {dev:.5f}")