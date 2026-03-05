"""
Task 4b: Random Policy — Mean Sojourn Time Table

For a = 1/2, the Random algorithm, and parameters λ = 0.75, 0.77, ..., 0.85,
δ = 0.1, 0.2, ..., 0.5, create a 6×5 table displaying the mean sojourn time
of a task with confidence intervals as a function of (λ, δ).

Method:
    - Adaptive replication count to achieve at least 2 significant digits
    - 95% confidence intervals using t-distribution
    
Outputs:
    - Printed 6×5 table with mean ± CI for each (λ, δ) combination
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from experiment_config import ExperimentConfig
from experiment import Experiment

if __name__ == '__main__':
    lambdas = [0.75, 0.77, 0.79, 0.81, 0.83, 0.85]
    deltas = [0.1, 0.2, 0.3, 0.4, 0.5]

    warmup = 2500
    sim_length = 50000

    # Header
    print(f"{'λ \\ δ':>10}", end="")
    for d in deltas:
        print(f"{'δ=' + str(d):>20}", end="")
    print()
    print("-" * (10 + 20 * len(deltas)))

    for lam in lambdas:
        print(f"{'λ=' + str(lam):>10}", end="")
        for delta in deltas:
            config = ExperimentConfig(
                lambda_val=lam,
                delta=delta,
                policy_type="random",
                warmup_period=warmup,
                sim_length=sim_length
            )
            exp = Experiment(config)
            n_reps = exp.run_adaptive(min_reps=30, max_reps=200, target_sig_figs=2, n_processes=1)
            mean, ci, n = exp.get_confidence_interval()
            print(f"{mean:>10.2f} ± {ci:<5.2f} ({n:>3})", end="")
        print()