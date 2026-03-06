"""
Task 4e: Extra Experiment — Effect of Grid Resolution on Backpressure Performance

Investigation: How does the cell partition resolution ε affect the Backpressure
algorithm's ability to reduce mean sojourn time?

The Backpressure algorithm groups tasks into cells of size ε × ε based on their
mixed-type distribution. Finer grids (smaller ε) allow more precise discrimination
between tasks with different beliefs, potentially enabling better matching decisions. 
However, below a certain resolution, further refinement yields diminishing returns 
as most cells become empty and the backpressure signal degrades.

We test ε = 1/5, 1/10, 1/20, 1/40, 1/80, 1/160 at two operating points:
    - Heavy load: λ=0.85, δ=0.1 (where intelligent matching matters most)
    - Moderate load: λ=0.79, δ=0.3 (baseline comparison)

We also include the Random policy as a reference to show the gap that
backpressure closes and how that gap depends on resolution.

Method:
    - Adaptive replication count for 2+ significant digits
    - 95% confidence intervals using t-distribution

Outputs:
    - epsilon_analysis.png: Mean sojourn time vs ε for both load points + random baseline
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import time
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from experiment_config import ExperimentConfig
from experiment import Experiment

if __name__ == '__main__':
    epsilons = [1/5, 1/10, 1/20, 1/40, 1/80, 1/160]
    epsilon_labels = ['1/5', '1/10', '1/20', '1/40', '1/80', '1/160']

    scenarios = [
        {"lambda_val": 0.85, "delta": 0.1, "label": "Heavy load (λ=0.85, δ=0.1)"},
        {"lambda_val": 0.79, "delta": 0.3, "label": "Moderate load (λ=0.79, δ=0.3)"},
    ]

    warmup = 2500
    sim_length = 50000
    results = {}

    print("Running task 4e: Epsilon sensitivity analysis\n")
    start = time.time()

    # Run random baseline for each scenario
    for scenario in scenarios:
        lam = scenario["lambda_val"]
        delta = scenario["delta"]
        label = scenario["label"]

        config = ExperimentConfig(
            lambda_val=lam,
            delta=delta,
            policy_type="random",
            warmup_period=warmup,
            sim_length=sim_length
        )
        exp = Experiment(config)
        exp.run_adaptive(min_reps=30, max_reps=300, target_sig_figs=2, n_processes=14)
        mean, ci, n = exp.get_confidence_interval()
        results[("random", lam, delta)] = (mean, ci, n)
        print(f"  Random baseline — {label}: {mean:.2f} ± {ci:.2f} ({n} reps)")

    # Run backpressure for each epsilon and scenario
    for scenario in scenarios:
        lam = scenario["lambda_val"]
        delta = scenario["delta"]
        label = scenario["label"]

        for i, eps in enumerate(epsilons):
            config = ExperimentConfig(
                lambda_val=lam,
                delta=delta,
                policy_type="backpressure",
                epsilon=eps,
                warmup_period=warmup,
                sim_length=sim_length
            )
            exp = Experiment(config)
            exp.run_adaptive(min_reps=30, max_reps=300, target_sig_figs=2, n_processes=14)
            mean, ci, n = exp.get_confidence_interval()
            results[(eps, lam, delta)] = (mean, ci, n)
            print(f"  ε={epsilon_labels[i]:<5} — {label}: {mean:.2f} ± {ci:.2f} ({n} reps)")

    elapsed = time.time() - start
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)

    # Print results table
    print(f"\n\nEpsilon Sensitivity Analysis")
    print(f"Total runtime: {minutes}m {seconds}s\n")

    for scenario in scenarios:
        lam = scenario["lambda_val"]
        delta = scenario["delta"]
        label = scenario["label"]

        print(f"\n{label}")
        print("=" * 50)
        rand_mean, rand_ci, rand_n = results[("random", lam, delta)]
        print(f"  {'Random baseline':<16}: {rand_mean:>7.2f} ± {rand_ci:.2f}")
        print(f"  {'─' * 46}")
        for i, eps in enumerate(epsilons):
            mean, ci, n = results[(eps, lam, delta)]
            improvement = (1 - mean / rand_mean) * 100
            print(f"  ε = {epsilon_labels[i]:<5} ({int(1/eps)**2:>5} cells): {mean:>7.2f} ± {ci:.2f}  ({improvement:>+5.1f}%)")

    # Plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    for ax, scenario in zip([ax1, ax2], scenarios):
        lam = scenario["lambda_val"]
        delta = scenario["delta"]
        label = scenario["label"]

        means = [results[(eps, lam, delta)][0] for eps in epsilons]
        cis = [results[(eps, lam, delta)][1] for eps in epsilons]
        rand_mean = results[("random", lam, delta)][0]
        rand_ci = results[("random", lam, delta)][1]

        x = range(len(epsilons))
        ax.errorbar(x, means, yerr=cis, marker='o', capsize=5, label='Backpressure')
        ax.axhline(rand_mean, color='red', linestyle='--', label=f'Random: {rand_mean:.2f}')
        ax.fill_between([-0.5, len(epsilons)-0.5], rand_mean - rand_ci, rand_mean + rand_ci,
                        color='red', alpha=0.1)
        ax.set_xticks(x)
        ax.set_xticklabels(epsilon_labels)
        ax.set_xlabel('ε (grid resolution)')
        ax.set_ylabel('Mean sojourn time')
        ax.set_title(label)
        ax.legend()

    plt.tight_layout()
    plt.savefig('experiments/epsilon_analysis.png', dpi=150)
    plt.show()