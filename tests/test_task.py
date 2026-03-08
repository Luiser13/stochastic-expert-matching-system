import unittest
import sys
sys.path.append('..')

from task import Task
from system_model import SystemModel

class TestTask(unittest.TestCase):
    
    def setUp(self):
        self.system = SystemModel(a=0.5, delta=0.1)
    
    def test_task_initialization(self):
        task = Task(true_type=1, arrival_time=0.0)
        
        self.assertEqual(task.true_type, 1)
        self.assertEqual(task.arrival_time, 0.0)
        self.assertEqual(task.mixed_type, (0.5, 0.5))
        self.assertIsNone(task.departure_time)
    
    def test_task_initialization_type2(self):
        task = Task(true_type=2, arrival_time=5.0)
        
        self.assertEqual(task.true_type, 2)
        self.assertEqual(task.arrival_time, 5.0)
    
    def test_update_belief_changes_mixed_type(self):
        task = Task(true_type=1, arrival_time=0.0)
        initial_belief = task.mixed_type
        
        task.update_belief(expert_type=1, system_model=self.system)
        
        self.assertNotEqual(task.mixed_type, initial_belief)
    
    def test_update_belief_maintains_valid_distribution(self):
        task = Task(true_type=1, arrival_time=0.0)
        
        task.update_belief(expert_type=1, system_model=self.system)
        
        zc1, zc2 = task.mixed_type
        self.assertAlmostEqual(zc1 + zc2, 1.0, places=10)
        self.assertGreaterEqual(zc1, 0.0)
        self.assertLessEqual(zc1, 1.0)
        self.assertGreaterEqual(zc2, 0.0)
        self.assertLessEqual(zc2, 1.0)
    
    def test_multiple_belief_updates(self):
        task = Task(true_type=2, arrival_time=0.0)
        
        task.update_belief(expert_type=1, system_model=self.system)
        after_first = task.mixed_type
        
        task.update_belief(expert_type=2, system_model=self.system)
        after_second = task.mixed_type
        
        self.assertNotEqual(after_first, after_second)
        
        zc1, zc2 = task.mixed_type
        self.assertAlmostEqual(zc1 + zc2, 1.0, places=10)
    
    def test_belief_converges_toward_type2(self):
        # Expert 2 is terrible at type 2, so repeated failures should
        # increase confidence that the task is type 2
        task = Task(true_type=2, arrival_time=0.0)
        
        for _ in range(5):
            task.update_belief(expert_type=2, system_model=self.system)
        
        zc1, zc2 = task.mixed_type
        self.assertLess(zc1, 0.1)
        self.assertGreater(zc2, 0.9)
    
    def test_sojourn_time_without_departure(self):
        task = Task(true_type=1, arrival_time=5.0)
        
        with self.assertRaises(ValueError):
            task.sojourn_time()
    
    def test_sojourn_time_calculation(self):
        task = Task(true_type=1, arrival_time=2.0)
        task.departure_time = 7.0
        
        self.assertEqual(task.sojourn_time(), 5.0)
    
    def test_sojourn_time_zero(self):
        task = Task(true_type=1, arrival_time=10.0)
        task.departure_time = 10.0
        
        self.assertEqual(task.sojourn_time(), 0.0)
    
    def test_sojourn_time_float(self):
        task = Task(true_type=2, arrival_time=1.5)
        task.departure_time = 3.7
        
        self.assertAlmostEqual(task.sojourn_time(), 2.2, places=10)


if __name__ == '__main__':
    unittest.main()