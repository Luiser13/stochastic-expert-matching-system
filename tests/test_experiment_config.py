import unittest
import sys
sys.path.append('..')

from experiment_config import ExperimentConfig
from random_policy import RandomPolicy
from backpressure_policy import BackpressurePolicy

class TestExperimentConfig(unittest.TestCase):

    def setUp(self):
        self.base_config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=10.0, sim_length=100.0
        )

    def test_stores_all_parameters(self):
        self.assertEqual(self.base_config.lambda_val, 0.5)
        self.assertEqual(self.base_config.delta, 0.1)
        self.assertEqual(self.base_config.policy_type, "random")
        self.assertEqual(self.base_config.warmup_period, 10.0)
        self.assertEqual(self.base_config.sim_length, 100.0)

    def test_random_policy_builds_correct_algorithm(self):
        self.assertIsInstance(self.base_config.algorithm, RandomPolicy)

    def test_backpressure_policy_builds_correct_algorithm(self):
        config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="backpressure",
            warmup_period=10.0, sim_length=100.0
        )
        self.assertIsInstance(config.algorithm, BackpressurePolicy)

    def test_invalid_policy_raises_error(self):
        with self.assertRaises(ValueError):
            ExperimentConfig(
                lambda_val=0.5, delta=0.1, policy_type="unknown",
                warmup_period=10.0, sim_length=100.0
            )

    def test_default_epsilon(self):
        # Default epsilon should be 1/40
        self.assertAlmostEqual(self.base_config.epsilon, 1/40)

    def test_default_a(self):
        self.assertEqual(self.base_config.a, 0.5)

    def test_default_expert_configuration(self):
        # Default is one expert of each type
        self.assertEqual(self.base_config.expert_configuration, [1, 2])

    def test_custom_epsilon(self):
        config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=10.0, sim_length=100.0, epsilon=0.1
        )
        self.assertAlmostEqual(config.epsilon, 0.1)

    def test_custom_a(self):
        config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=10.0, sim_length=100.0, a=0.3
        )
        self.assertEqual(config.a, 0.3)

    def test_custom_expert_configuration(self):
        config = ExperimentConfig(
            lambda_val=0.5, delta=0.1, policy_type="random",
            warmup_period=10.0, sim_length=100.0, expert_configuration=[1, 1, 2]
        )
        self.assertEqual(config.expert_configuration, [1, 1, 2])

    def test_repr_contains_key_info(self):
        r = repr(self.base_config)
        self.assertIn("random", r)
        self.assertIn("0.5", r)
        self.assertIn("0.1", r)


if __name__ == '__main__':
    unittest.main()
