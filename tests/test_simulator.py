import unittest
import sys
sys.path.append('..')

import numpy as np
from simulator import run_simulation
from experiment_config import ExperimentConfig

class TestSimulator(unittest.TestCase):

    def setUp(self):
        self.config_random = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=10.0, sim_length=100.0
        )
        self.config_backpressure = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="backpressure",
            warmup_period=10.0, sim_length=100.0
        )

    def test_returns_list(self):
        result = run_simulation(self.config_random, np.random.default_rng(0))
        self.assertIsInstance(result, list)

    def test_result_tuples_have_two_elements(self):
        # Each entry should be a (departure_time, sojourn_time) tuple
        result = run_simulation(self.config_random, np.random.default_rng(1))
        for item in result:
            self.assertEqual(len(item), 2)

    def test_sojourn_times_are_positive(self):
        result = run_simulation(self.config_random, np.random.default_rng(2))
        for _, sojourn in result:
            self.assertGreater(sojourn, 0.0)

    def test_departure_times_within_sim_length(self):
        result = run_simulation(self.config_random, np.random.default_rng(3))
        for departure_time, _ in result:
            self.assertLessEqual(departure_time, self.config_random.sim_length)

    def test_no_tasks_before_warmup_in_results(self):
        # All recorded tasks should have arrived after the warmup cutoff
        # We can't check arrival_time directly from the tuple, but departure_time >= warmup
        result = run_simulation(self.config_random, np.random.default_rng(4))
        for departure_time, _ in result:
            self.assertGreaterEqual(departure_time, self.config_random.warmup_period)

    def test_backpressure_policy_runs(self):
        result = run_simulation(self.config_backpressure, np.random.default_rng(5))
        self.assertIsInstance(result, list)

    def test_backpressure_sojourn_times_positive(self):
        result = run_simulation(self.config_backpressure, np.random.default_rng(6))
        for _, sojourn in result:
            self.assertGreater(sojourn, 0.0)

    def test_produces_results_with_standard_load(self):
        # With lambda=0.5 and sim_length=100, warmup=10, there should be results
        result = run_simulation(self.config_random, np.random.default_rng(7))
        self.assertGreater(len(result), 0)

    def test_results_reproducible_with_same_seed(self):
        # Same seed should give identical results
        r1 = run_simulation(self.config_random, np.random.default_rng(99))
        r2 = run_simulation(self.config_random, np.random.default_rng(99))
        self.assertEqual(r1, r2)

    def test_different_seeds_give_different_results(self):
        r1 = run_simulation(self.config_random, np.random.default_rng(0))
        r2 = run_simulation(self.config_random, np.random.default_rng(1))
        self.assertNotEqual(r1, r2)

    def test_zero_warmup_includes_early_tasks(self):
        # With warmup=0, tasks from the very start of the sim should be recorded
        config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=0.0, sim_length=100.0
        )
        result = run_simulation(config, np.random.default_rng(10))
        self.assertGreater(len(result), 0)


if __name__ == '__main__':
    unittest.main()
