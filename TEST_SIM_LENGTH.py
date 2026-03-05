import numpy as np
from experiment_config import ExperimentConfig
from simulator import run_simulation

if __name__ == '__main__':
    config = ExperimentConfig(
        lambda_val=0.85,
        delta=0.1,
        policy_type="random",
        warmup_period=1000,
        sim_length=50000
    )

    n_reps = 5
    checkpoints = [2000, 5000, 10000, 20000, 30000, 50000, 75000, 100000]

    for T in checkpoints:
        means = []
        for rep in range(n_reps):
            rng = np.random.default_rng(rep)
            config.sim_length = T
            results = run_simulation(config, rng)
            sojourns = [s for x, s in results]
            if sojourns:
                means.append(np.mean(sojourns))
        avg = np.mean(means)
        std = np.std(means)
        print(f"T={T:>6}: mean={avg:.4f}, std across reps={std:.4f}, tasks~{len(sojourns)}")