"""
Task 4c: Backpressure Policy — Mean Sojourn Time Table

For a = 1/2, the Backpressure(ε = 1/40) algorithm, and parameters 
λ = 0.75, 0.77, ..., 0.85, δ = 0.1, 0.2, ..., 0.5, create a 6×5 table 
displaying the mean sojourn time of a task with confidence intervals as a 
function of (λ, δ).

Method:
    - Adaptive replication count to achieve at least 2 significant digits
    - 95% confidence intervals using t-distribution
    
Outputs:
    - 6×5 table with mean ± CI for each (λ, δ) combination
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import time
from experiment_config import ExperimentConfig
from experiment import Experiment

if __name__ == '__main__':
    lambdas = [0.75, 0.77, 0.79, 0.81, 0.83, 0.85]
    deltas = [0.1, 0.2, 0.3, 0.4, 0.5]

    warmup = 2500
    sim_length = 50000
    results = {}

    print("Running task 4c\n")

    start = time.time()

    for lam in lambdas:
        for delta in deltas:
            config = ExperimentConfig(
                lambda_val=lam,
                delta=delta,
                policy_type="backpressure",
                warmup_period=warmup,
                sim_length=sim_length
            )
            exp = Experiment(config)
            n_reps = exp.run_adaptive(min_reps=30, max_reps=500, target_sig_figs=3, n_processes=14)
            mean, ci, n = exp.get_confidence_interval()
            results[(lam, delta)] = (mean, ci, n)
            print(f"  λ={lam}, δ={delta}: {mean:.2f} ± {ci:.2f} ({n} reps)")

    elapsed = time.time() - start
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)

    # Print table
    print(f"\n\nBackpressure(ε=1/40) Policy — Mean Sojourn Time ± 95% CI")
    print(f"Total runtime: {minutes}m {seconds}s\n")
    
    # Header
    header = f"{'':>8}"
    for d in deltas:
        header += f"{'δ=' + str(d):>18}"
    print(header)
    print("=" * (8 + 18 * len(deltas)))

    for lam in lambdas:
        row = f"λ={lam:<6}"
        for delta in deltas:
            mean, ci, n = results[(lam, delta)]
            row += f"{mean:>8.2f} ± {ci:<6.2f}"
        print(row)