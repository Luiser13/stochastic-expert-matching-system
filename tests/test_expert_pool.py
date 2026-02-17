import unittest
import sys
sys.path.append('..')

from expert_pool import ExpertPool
from expert import Expert

class TestExpertPool(unittest.TestCase):
    
    def setUp(self):
        self.pool = ExpertPool()
        self.expert1 = Expert(expert_id=1, expert_type=1)
        self.expert2 = Expert(expert_id=2, expert_type=2)
    
    def test_initialization(self):
        # Pool should init empty
        self.assertEqual(len(self.pool.experts), 0)
        self.assertEqual(len(self.pool.getAllExperts()), 0)
    
    def test_addExpert(self):
        # Should be able to add experts
        self.pool.addExpert(self.expert1)
        self.assertEqual(len(self.pool.experts), 1)
        
        self.pool.addExpert(self.expert2)
        self.assertEqual(len(self.pool.experts), 2)
    
    def test_getExpert_by_id(self):
        # Should retrieve expert by id
        self.pool.addExpert(self.expert1)
        self.pool.addExpert(self.expert2)
        
        retrieved1 = self.pool.getExpert(1)
        retrieved2 = self.pool.getExpert(2)
        
        self.assertEqual(retrieved1, self.expert1)
        self.assertEqual(retrieved2, self.expert2)
    
    def test_getExpert_not_found(self):
        # Should raise error if expert not found
        self.pool.addExpert(self.expert1)
        
        with self.assertRaises(ValueError):
            self.pool.getExpert(999)
    
    def test_idleExperts_all_idle(self):
        # All experts should be idle initially
        self.pool.addExpert(self.expert1)
        self.pool.addExpert(self.expert2)
        
        idle = self.pool.idleExperts()
        
        self.assertEqual(len(idle), 2)
        self.assertIn(self.expert1, idle)
        self.assertIn(self.expert2, idle)
    
    def test_idleExperts_one_busy(self):
        # Should only return idle experts
        self.pool.addExpert(self.expert1)
        self.pool.addExpert(self.expert2)
        
        from task import Task
        task = Task(true_type=1, arrival_time=0.0)
        self.expert1.startTask(task)
        
        idle = self.pool.idleExperts()
        
        self.assertEqual(len(idle), 1)
        self.assertNotIn(self.expert1, idle)
        self.assertIn(self.expert2, idle)
    
    def test_idleExperts_all_busy(self):
        # Should return empty list if all busy
        self.pool.addExpert(self.expert1)
        self.pool.addExpert(self.expert2)
        
        from task import Task
        task1 = Task(true_type=1, arrival_time=0.0)
        task2 = Task(true_type=2, arrival_time=1.0)
        
        self.expert1.startTask(task1)
        self.expert2.startTask(task2)
        
        idle = self.pool.idleExperts()
        
        self.assertEqual(len(idle), 0)
    
    def test_idleExperts_after_completion(self):
        # Expert should appear in idle list after completing task
        self.pool.addExpert(self.expert1)
        
        from task import Task
        task = Task(true_type=1, arrival_time=0.0)
        
        self.expert1.startTask(task)
        self.assertEqual(len(self.pool.idleExperts()), 0)
        
        self.expert1.completeTask()
        self.assertEqual(len(self.pool.idleExperts()), 1)
    
    def test_getAllExperts(self):
        # Should return all experts regardless of status
        self.pool.addExpert(self.expert1)
        self.pool.addExpert(self.expert2)
        
        from task import Task
        task = Task(true_type=1, arrival_time=0.0)
        self.expert1.startTask(task)
        
        all_experts = self.pool.getAllExperts()
        
        self.assertEqual(len(all_experts), 2)
        self.assertIn(self.expert1, all_experts)
        self.assertIn(self.expert2, all_experts)
    
    def test_multiple_experts_same_type(self):
        # Should handle multiple experts of same type
        expert1a = Expert(expert_id=1, expert_type=1)
        expert1b = Expert(expert_id=3, expert_type=1)
        
        self.pool.addExpert(expert1a)
        self.pool.addExpert(expert1b)
        
        self.assertEqual(len(self.pool.getAllExperts()), 2)


if __name__ == '__main__':
    unittest.main()