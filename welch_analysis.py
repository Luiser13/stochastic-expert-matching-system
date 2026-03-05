import numpy as np
from experiment_config import ExperimentConfig
from simulator import run_simulation

if __name__ == '__main__':
    config = ExperimentConfig(
        lambda_val=0.85,
        delta=0.1,
        policy_type="random",
        warmup_period=0,
        sim_length=50000
    )

    n_reps = 5

    # Step 1: Run replications, store (departure_time, sojourn) pairs
    all_sojourns = []
    all_times = []
    for rep in range(n_reps):
        rng = np.random.default_rng(rep)
        results = run_simulation(config, rng)
        all_times.append([t for t, _ in results])
        all_sojourns.append([s for _, s in results])
        print(f"Rep {rep}: {len(results)} tasks completed")

    # Step 2: Truncate to shortest replication
    min_len = min(len(s) for s in all_sojourns)
    truncated = np.array([s[:min_len] for s in all_sojourns])
    truncated_times = np.array([t[:min_len] for t in all_times])

    # Step 3: Welch's average across replications
    welch_avg = truncated.mean(axis=0)
    avg_times = truncated_times.mean(axis=0)

    # Step 4: Moving average smoother
    window = min(500, min_len // 10)
    smoothed = np.convolve(welch_avg, np.ones(window)/window, mode='valid')

    # Step 5: Steady-state mean from last 20%
    tail_start = int(len(smoothed) * 0.8)
    steady_state_mean = smoothed[tail_start:].mean()

    # Step 6: Find where smoothed series stays within 5% of steady state
    band_low = steady_state_mean * 0.95
    band_high = steady_state_mean * 1.05

    warmup_index = 0
    for i in range(len(smoothed)):
        if np.all((smoothed[i:] >= band_low) & (smoothed[i:] <= band_high)):
            warmup_index = i
            break

    # Convert to simulation time
    warmup_task_index = warmup_index + window - 1
    warmup_time = avg_times[warmup_task_index]

    print(f"\n=== Welch's Method Results ===")
    print(f"Tasks per rep (min): {min_len}")
    print(f"Smoothing window: {window}")
    print(f"Steady-state mean: {steady_state_mean:.4f}")
    print(f"Band: [{band_low:.4f}, {band_high:.4f}]")
    print(f"Warmup task index: {warmup_task_index}")
    print(f"Warmup time: {warmup_time:.1f}")
    print(f"Recommended warmup_period: {int(np.ceil(warmup_time / 100) * 100)}")