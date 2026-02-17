import unittest
import sys
sys.path.append('..')

from expert import Expert
from task import Task

class TestExpert(unittest.TestCase):
    
    def setUp(self):
        self.expert1 = Expert(expert_id=1, expert_type=1)
        self.expert2 = Expert(expert_id=2, expert_type=2)
    
    def test_initialization(self):
        # Expert should init with correct attributes
        self.assertEqual(self.expert1.expert_id, 1)
        self.assertEqual(self.expert1.type, 1)
        self.assertFalse(self.expert1.is_busy)
        self.assertIsNone(self.expert1.current_task)
    
    def test_invalid_expert_type(self):
        # Should raise error for invalid expert type
        with self.assertRaises(ValueError):
            Expert(expert_id=1, expert_type=3)
        
        with self.assertRaises(ValueError):
            Expert(expert_id=1, expert_type=0)
    
    def test_isBusy_initially_false(self):
        # New expert should not be busy
        self.assertFalse(self.expert1.isBusy())
    
    def test_startTask(self):
        # Starting a task should set expert to busy
        task = Task(true_type=1, arrival_time=0.0)
        
        self.expert1.startTask(task)
        
        self.assertTrue(self.expert1.isBusy())
        self.assertEqual(self.expert1.current_task, task)
        self.assertTrue(self.expert1.is_busy)
    
    def test_completeTask(self):
        # Completing a task should set expert to idle
        task = Task(true_type=1, arrival_time=0.0)
        
        self.expert1.startTask(task)
        completed = self.expert1.completeTask()
        
        self.assertFalse(self.expert1.isBusy())
        self.assertIsNone(self.expert1.current_task)
        self.assertEqual(completed, task)
    
    def test_completeTask_returns_correct_task(self):
        # Should return the task that was being worked on
        task1 = Task(true_type=1, arrival_time=0.0)
        task2 = Task(true_type=2, arrival_time=1.0)
        
        self.expert1.startTask(task1)
        completed1 = self.expert1.completeTask()
        
        self.expert1.startTask(task2)
        completed2 = self.expert1.completeTask()
        
        self.assertEqual(completed1, task1)
        self.assertEqual(completed2, task2)
    
    def test_multiple_start_complete_cycles(self):
        # Expert should handle multiple task cycles
        for i in range(3):
            task = Task(true_type=1, arrival_time=float(i))
            
            self.expert1.startTask(task)
            self.assertTrue(self.expert1.isBusy())
            
            completed = self.expert1.completeTask()
            self.assertFalse(self.expert1.isBusy())
            self.assertEqual(completed, task)
    
    def test_expert_type_matches_id_for_system_model(self):
        # Type should be accessible for system_model calls
        self.assertEqual(self.expert1.type, 1)
        self.assertEqual(self.expert2.type, 2)


if __name__ == '__main__':
    unittest.main()