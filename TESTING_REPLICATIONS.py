from experiment_config import ExperimentConfig
from experiment import Experiment

if __name__ == '__main__':
    config = ExperimentConfig(
        lambda_val=0.75,
        delta=0.3,
        #policy_type="backpressure",
        policy_type="random",
        warmup_period=100,
        sim_length=1000
    )

    exp = Experiment(config)
    exp.run_replications(5, n_processes=1)

    mean, ci, n = exp.get_confidence_interval()
    print(f"Mean: {mean:.4f} ± {ci:.4f} (n={n}) in policy {config.policy_type})")