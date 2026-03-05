import numpy as np
from experiment_config import ExperimentConfig
from simulator import run_simulation

# Quick single-replication test
config = ExperimentConfig(
    lambda_val=0.75,
    delta=0.3,
    policy_type="random",
    warmup_period=100,
    sim_length=1000
)

rng = np.random.default_rng(42)
sojourn_times = run_simulation(config, rng)

print(f"Tasks completed after warmup: {len(sojourn_times)}")
print(f"Mean sojourn time: {np.mean(sojourn_times):.4f}")
print(f"Min: {min(sojourn_times):.4f}, Max: {max(sojourn_times):.4f}")