from experiment_config import ExperimentConfig
import statistics
import random
from scipy import stats
from multiprocessing import Pool, cpu_count

class Experiment:
    def __init__(self, config: ExperimentConfig):
        pass
    
    def _run_single_replication(self, rep_id) -> float:
        # Stub for now, returns dummy data
        pass
    
    def run_replications(self, n_replications, n_processes=None):
        # Fixed mode - run exactly N
        pass

    def run_adaptive(self, min_reps=30, max_reps=200, target_sig_figs=3, n_processes=None):
        # Adaptive mode - keep going until precision achieved
        pass
    
    def get_confidence_interval(self, confidence=0.95):
        # Calculate mean and CI using t-distribution
        pass
    
    def has_sufficient_precision(self, target_sig_figs=3):
        # Check if relative error is small enough
        pass