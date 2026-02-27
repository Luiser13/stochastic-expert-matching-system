import unittest
import sys
sys.path.append('..')

from system_model import SystemModel

class TestSystemModel(unittest.TestCase):
    
    def setUp(self):
        self.system = SystemModel(a=0.5, delta=0.1)
    
    def test_p_success_expert1_task1(self):
        # Expert 1 on task type 1 should succeed with prob 1 - delta/2
        result = self.system.p_success(1, 1)
        expected = 1 - 0.1/2
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_p_success_expert1_task2(self):
        # Expert 1 on task type 2 should succeed with prob a
        result = self.system.p_success(1, 2)
        expected = 0.5
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_p_success_expert2_task1(self):
        # Expert 2 on task type 1 should succeed with prob 1 - delta/2
        result = self.system.p_success(2, 1)
        expected = 1 - 0.1/2
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_p_success_expert2_task2(self):
        # Expert 2 on task type 2 should succeed with prob delta
        result = self.system.p_success(2, 2)
        expected = 0.1
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_invalid_expert_type(self):
        with self.assertRaises(ValueError):
            self.system.p_success(3, 1)
    
    def test_invalid_task_type(self):
        with self.assertRaises(ValueError):
            self.system.p_success(1, 3)
    
    def test_psi_expert1_uniform_distribution(self):
        # For expert 1 with z=(0.5, 0.5):
        # psi = 0.5 * (1 - 0.95) + 0.5 * (1 - 0.5) = 0.275
        result = self.system.psi(1, 0.5)
        expected = 0.275
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_psi_expert2_uniform_distribution(self):
        # For expert 2 with z=(0.5, 0.5):
        # psi = 0.5 * (1 - 0.95) + 0.5 * (1 - 0.1) = 0.475
        result = self.system.psi(2, 0.5)
        expected = 0.475
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_psi_extreme_type1(self):
        # When z_c1 = 1.0 (definitely type 1):
        # psi = 1.0 * (1 - 0.95) + 0.0 * (1 - 0.5) = 0.05
        result = self.system.psi(1, 1.0)
        expected = 0.05
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_psi_extreme_type2(self):
        # When z_c1 = 0.0 (definitely type 2):
        # psi = 0.0 * (1 - 0.95) + 1.0 * (1 - 0.5) = 0.5
        result = self.system.psi(1, 0.0)
        expected = 0.5
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_phi_returns_valid_distribution(self):
        zc1_new, zc2_new = self.system.phi(1, 0.5)
        
        self.assertAlmostEqual(zc1_new + zc2_new, 1.0, places=10)
        self.assertGreaterEqual(zc1_new, 0.0)
        self.assertLessEqual(zc1_new, 1.0)
        self.assertGreaterEqual(zc2_new, 0.0)
        self.assertLessEqual(zc2_new, 1.0)
    
    def test_phi_expert2_strengthens_type2_belief(self):
        # Expert 2 is terrible at type 2 (success rate = delta = 0.1)
        # If expert 2 fails, it's likely the task was type 2
        zc1_new, zc2_new = self.system.phi(2, 0.5)
        
        self.assertGreater(zc2_new, 0.5)
        self.assertLess(zc1_new, 0.5)
    
    def test_phi_expert1_strengthens_type2_belief(self):
        # Expert 1 is great at type 1 (0.95) but adequate at type 2 (0.5)
        # If expert 1 fails, it's more likely the task was type 2
        zc1_new, zc2_new = self.system.phi(1, 0.5)
        
        self.assertGreater(zc2_new, 0.5)
        self.assertLess(zc1_new, 0.5)
    
    def test_phi_manual_calculation(self):
        # Manual calculation for expert 1, z=(0.5, 0.5):
        # psi = 0.275
        # z'_c1 = 0.5 * (1 - 0.95) / 0.275 = 0.025 / 0.275
        # z'_c2 = 0.5 * (1 - 0.5) / 0.275 = 0.25 / 0.275
        
        zc1_new, zc2_new = self.system.phi(1, 0.5)
        
        expected_zc1 = 0.025 / 0.275
        expected_zc2 = 0.25 / 0.275
        
        self.assertAlmostEqual(zc1_new, expected_zc1, places=10)
        self.assertAlmostEqual(zc2_new, expected_zc2, places=10)


if __name__ == '__main__':
    unittest.main()