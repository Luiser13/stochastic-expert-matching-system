from experiment_config import ExperimentConfig
import statistics
import random
from scipy import stats
from multiprocessing import Pool, cpu_count

class Experiment:
    def __init__(self, config: ExperimentConfig):
        self.config = config
        self.replication_means = []
    
    def _run_single_replication(self, rep_id) -> float:
        # Stub for now, returns dummy data
        # For now, return dummy data for testing
        # Simulate sojourn times around 10-50 with some variance
        random.seed(rep_id)
        return random.uniform(10.0, 50.0)
    
    def run_replications(self, n_replications, n_processes=None):
        if n_processes is None:
            n_processes = cpu_count()
        
        with Pool(processes=n_processes) as pool:
            new_means = pool.map(self._run_single_replication, range(n_replications))

        self.replication_means.extend(new_means)

    def run_adaptive(self, min_reps=30, max_reps=200, target_sig_figs=3, n_processes=None):
        # Adaptive mode - keep going until precision achieved

        # Start with minimum replications
        self.run_replications(min_reps, n_processes)

        # Keep adding batches until precision achieved or max reached
        batch_size = 10
        while len(self.replication_means) < max_reps:
            if self.has_sufficient_precision(target_sig_figs):
                break
            
            # Run another batch
            remaining = max_reps - len(self.replication_means)
            next_batch = min(batch_size, remaining)
            self.run_replications(next_batch, n_processes)
        
        return len(self.replication_means)
    
    def get_confidence_interval(self, confidence=0.95):
        # Calculate mean and CI using t-distribution

        assert self.replication_means, "No replications have been run" # Empty string returns boolean value Fasle

        n = len(self.replication_means)
        mean = statistics.mean(self.replication_means)
        if n == 1:
            return mean, float('inf'), n  # Infinite CI if only one replication
        
        # Standard error for the mean
        std_err = stats.sem(self.replication_means)

        # t-value for conf level with n-1 dof
        t_value = stats.t.ppf((1 + confidence) / 2, df=n-1)

        ci_half_width = t_value * std_err

        return mean, ci_half_width, n
    
    def has_sufficient_precision(self, target_sig_figs=3):
        # Check if relative error is small enough
        
        if len(self.replication_means) < 2:
            return False
        
        mean, ci_half_width, n = self.get_confidence_interval()

        if mean == 0:
            return False
        
        relative_error = ci_half_width / abs(mean)

        threshold = 0.005 if target_sig_figs >= 3 else 0.05  # For 3 significant figures, relative error should be < 0.5%
        return relative_error < threshold
