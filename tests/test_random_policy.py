# NOTE: This test will fail 100% since Simulator is not implemented yet

import unittest
import sys
sys.path.append('..')

from random_policy import RandomPolicy
from task import Task

class MockExpert:
    def __init__(self, expert_id):
        self.id = expert_id
        self.type = expert_id

class TestRandomPolicy(unittest.TestCase):
    
    def setUp(self):
        self.policy = RandomPolicy()
        self.expert = MockExpert(1)
    
    def test_returns_task_from_pool(self):
        tasks = [
            Task(true_type=1, arrival_time=0.0),
            Task(true_type=2, arrival_time=1.0),
            Task(true_type=1, arrival_time=2.0),
        ]
        
        for _ in range(10):
            chosen = self.policy.chooseTask(self.expert, tasks)
            self.assertIn(chosen, tasks)
    
    def test_single_task_returns_that_task(self):
        task = Task(true_type=1, arrival_time=0.0)
        
        for _ in range(5):
            chosen = self.policy.chooseTask(self.expert, [task])
            self.assertEqual(chosen, task)


if __name__ == '__main__':
    unittest.main()