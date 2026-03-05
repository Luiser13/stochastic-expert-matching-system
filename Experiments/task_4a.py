"""
Task 4a: Warmup Period and Simulation Length Determination

For a = 1/2, the Random algorithm, lambda_val = 0.85, and delta = 0.1, conduct an experiment
to choose a suitable simulation length and warm-up period. This corresponds to
the most loaded system we ask you to simulate.

Method:
    - Welch's method with moving average smoothing to determine warmup period
    - Simulation length convergence analysis across multiple checkpoints
    
Outputs:
    - welch_plot.png: Smoothed Welch average with steady-state band and warmup cutoff
    - sim_length_convergence.png: Mean sojourn time vs simulation length with error bars
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import numpy as np
import matplotlib.pyplot as plt
from experiment_config import ExperimentConfig
from simulator import run_simulation


if __name__ == '__main__':

    # Welch's method parameters
    config = ExperimentConfig(
        lambda_val=0.85,
        delta=0.1,
        policy_type="random",
        warmup_period=0,
        sim_length=50000
    )

    n_reps = 10 # Did 5 for testing but running 10 for final results
    all_sojourns = []
    all_times = []

    print("Running Welch's Method Analyssi")
    for rep in range(n_reps):
        rng = np.random.default_rng(rep)
        results = run_simulation(config, rng)
        all_times.append([t for t, s in results])
        all_sojourns.append([s for t, s in results])
        print(f"  Rep {rep}: {len(results)} tasks")

    # Truncate to shortest replication so we can average across reps
    min_len = min(len(s) for s in all_sojourns)
    truncated = np.array([s[:min_len] for s in all_sojourns])
    avg_times = np.array([t[:min_len] for t in all_times]).mean(axis=0)

    # Welch's average across replications at each task index
    welch_avg = truncated.mean(axis=0)

    # Make moving average smoother so convergence is easier to see
    window = 500
    smoothed = np.convolve(welch_avg, np.ones(window)/window, mode='valid') 
    smoothed_times = avg_times[window-1:] # Align times with smoothed series

    # Estimate steady-state mean from last 20% of smoothed series
    tail_start = int(len(smoothed) * 0.8)
    steady_state_mean = smoothed[tail_start:].mean()

    # Find where smoothed series first enters and stays within 5% of steady state
    band_low = steady_state_mean * 0.95
    band_high = steady_state_mean * 1.05

    # Find warmup index (first index where smoothed stays in band)
    warmup_index = 0
    for i in range(len(smoothed)):
        if np.all((smoothed[i:] >= band_low) & (smoothed[i:] <= band_high)):
            warmup_index = i
            break

    warmup_task_index = warmup_index + window - 1
    warmup_time = avg_times[warmup_task_index]
    recommended_warmup = int(np.ceil(warmup_time / 100) * 100)

    print(f"\nWelch's Method Results:")
    print(f"Estimated steady-state mean: {steady_state_mean:.4f}")
    print(f"Tasks per rep (minimum): {min_len}")
    print(f"Smoothing window: {window}")
    print(f"Steady-state band: [{band_low:.4f}, {band_high:.4f}]")
    print(f"Warmup task index: {warmup_task_index}")
    print(f"Warmup time: {warmup_time:.1f}")
    print(f"Recommended warmup_period: {recommended_warmup}")

    # Plot
    plt.figure(figsize=(10, 5))
    plt.plot(smoothed_times, smoothed, linewidth=0.8, label='Smoothed Welch average')
    plt.axhline(steady_state_mean, color='green', linestyle='--', label=f'Steady-state mean: {steady_state_mean:.2f}')
    plt.axhline(band_low, color='green', linestyle=':', alpha=0.5)
    plt.axhline(band_high, color='green', linestyle=':', alpha=0.5)
    plt.axvline(warmup_time, color='red', linestyle='--', label=f'Warmup cutoff: {warmup_time:.0f}')
    plt.xlabel('Simulation time')
    plt.ylabel('Mean sojourn time')
    plt.title("Welch's Method — Warmup Determination (λ=0.85, δ=0.1)")
    plt.legend()
    plt.tight_layout()
    plt.savefig('experiments/welch_plot.png', dpi=150)
    plt.show()

    # Simulation length convergence analysis
    print("\nRunning Simulation Length Convergence Analysis")
    checkpoints = [2000, 5000, 10000, 20000, 30000, 50000]

    config.warmup_period = recommended_warmup # From above
    average_means = []
    std_means = []

    for T in checkpoints:
        means = []
        for rep in range(n_reps):
            rng = np.random.default_rng(rep)
            config.sim_length = T
            results = run_simulation(config, rng)
            sojourns = [s for x, s in results]
            if sojourns:
                means.append(np.mean(sojourns))
        average_means.append(np.mean(means))
        std_means.append(np.std(means))
        print(f"  T={T}: mean={average_means[-1]:.4f} ± {std_means[-1]:.4f}")

    # Plot
    plt.figure(figsize=(10, 5))
    plt.errorbar(checkpoints, average_means, yerr=std_means, marker='o', capsize=5)
    plt.xlabel('Simulation length (T)')
    plt.ylabel('Mean sojourn time')
    plt.title('Simulation Length Convergence (λ=0.85, δ=0.1)')
    plt.tight_layout()
    plt.savefig('experiments/sim_length_convergence.png', dpi=150)
    plt.show()

    print("Chosen parameters: \n")
    print(f"  Warmup period: {recommended_warmup}")
    print(f"  Simulation length: {checkpoints[-1]} (based on convergence analysis)")