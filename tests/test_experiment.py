import unittest
import sys
sys.path.append('..')

from experiment import Experiment
from experiment_config import ExperimentConfig

class TestExperiment(unittest.TestCase):

    def setUp(self):
        self.config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=5.0, sim_length=50.0
        )
        self.experiment = Experiment(self.config)

    def test_initialization(self):
        self.assertEqual(self.experiment.config, self.config)
        self.assertEqual(self.experiment.replication_means, [])

    def test_run_single_replication_returns_float(self):
        result = self.experiment.run_single_replication(rep_id=0)
        self.assertIsInstance(result, float)

    def test_run_single_replication_positive_mean(self):
        # Sojourn time should always be positive
        result = self.experiment.run_single_replication(rep_id=0)
        self.assertGreater(result, 0.0)

    def test_run_single_replication_reproducible(self):
        # Same rep_id should give the same result
        r1 = self.experiment.run_single_replication(rep_id=42)
        r2 = self.experiment.run_single_replication(rep_id=42)
        self.assertAlmostEqual(r1, r2, places=10)

    def test_run_single_replication_different_seeds(self):
        # Different rep_ids should give different results
        r1 = self.experiment.run_single_replication(rep_id=0)
        r2 = self.experiment.run_single_replication(rep_id=1)
        self.assertNotAlmostEqual(r1, r2, places=5)

    def test_run_replications_fills_means(self):
        self.experiment.run_replications(n_replications=5, n_processes=1)
        self.assertEqual(len(self.experiment.replication_means), 5)

    def test_run_replications_accumulates_across_calls(self):
        # Each call should append to the existing means, not overwrite
        self.experiment.run_replications(n_replications=3, n_processes=1)
        self.experiment.run_replications(n_replications=3, n_processes=1)
        self.assertEqual(len(self.experiment.replication_means), 6)

    def test_run_replications_uses_different_seeds_each_call(self):
        # Repeated calls should not repeat the same seeds
        self.experiment.run_replications(n_replications=3, n_processes=1)
        first_batch = list(self.experiment.replication_means)
        self.experiment.run_replications(n_replications=3, n_processes=1)
        second_batch = self.experiment.replication_means[3:]
        self.assertNotEqual(first_batch, second_batch)

    def test_get_confidence_interval_no_reps_raises(self):
        with self.assertRaises(AssertionError):
            self.experiment.get_confidence_interval()

    def test_get_confidence_interval_returns_triple(self):
        self.experiment.run_replications(n_replications=5, n_processes=1)
        mean, ci, n = self.experiment.get_confidence_interval()
        self.assertIsInstance(mean, float)
        self.assertIsInstance(ci, float)
        self.assertEqual(n, 5)

    def test_get_confidence_interval_positive_values(self):
        self.experiment.run_replications(n_replications=5, n_processes=1)
        mean, ci, n = self.experiment.get_confidence_interval()
        self.assertGreater(mean, 0.0)
        self.assertGreater(ci, 0.0)

    def test_get_confidence_interval_single_rep_infinite_ci(self):
        # With only one replication, CI half-width should be infinite
        self.experiment.run_replications(n_replications=1, n_processes=1)
        mean, ci, n = self.experiment.get_confidence_interval()
        self.assertEqual(ci, float('inf'))
        self.assertEqual(n, 1)

    def test_has_sufficient_precision_false_with_no_reps(self):
        self.assertFalse(self.experiment.has_sufficient_precision())

    def test_has_sufficient_precision_false_with_one_rep(self):
        self.experiment.run_replications(n_replications=1, n_processes=1)
        self.assertFalse(self.experiment.has_sufficient_precision())

    def test_has_sufficient_precision_returns_bool(self):
        self.experiment.run_replications(n_replications=5, n_processes=1)
        result = self.experiment.has_sufficient_precision()
        self.assertIsInstance(result, bool)


if __name__ == '__main__':
    unittest.main()
