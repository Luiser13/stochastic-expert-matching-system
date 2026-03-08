import unittest
import sys
sys.path.append('..')

from backpressure_policy import BackpressurePolicy
from system_model import SystemModel
from task import Task

class MockExpert:
    def __init__(self, expert_id):
        self.id = expert_id
        self.type = expert_id

class TestBackpressurePolicy(unittest.TestCase):
    
    def setUp(self):
        self.system = SystemModel(a=0.5, delta=0.1)
        self.epsilon = 0.25
        self.policy = BackpressurePolicy(self.epsilon, self.system)
        self.expert1 = MockExpert(1)
        self.expert2 = MockExpert(2)
    
    def test_initialization(self):
        self.assertEqual(self.policy.cell_partition.epsilon, 0.25)
        self.assertIsNotNone(self.policy.system_model)
        self.assertIsNotNone(self.policy.cell_partition)
    
    def test_single_task_returns_that_task(self):
        task = Task(true_type=1, arrival_time=0.0)
        
        chosen = self.policy.chooseTask(self.expert1, [task])
        self.assertEqual(chosen, task)
    
    def test_returns_task_from_pool(self):
        tasks = [
            Task(true_type=1, arrival_time=0.0),
            Task(true_type=2, arrival_time=1.0),
            Task(true_type=1, arrival_time=2.0),
        ]
        
        for _ in range(10):
            chosen = self.policy.chooseTask(self.expert1, tasks)
            self.assertIn(chosen, tasks)
    
    def test_prefers_high_occupancy_cells(self):
        # Create multiple tasks in the same cell
        tasks_in_crowded_cell = [
            Task(true_type=1, arrival_time=i) for i in range(5)
        ]
        
        # Create one task in a different cell
        task_alone = Task(true_type=2, arrival_time=10.0)
        task_alone.mixed_type = (0.1, 0.9)
        
        task_pool = tasks_in_crowded_cell + [task_alone]
        
        # Backpressure formula: w = N_current - psi * N_next
        # Higher N_current means higher backpressure
        chosen = self.policy.chooseTask(self.expert1, task_pool)
        self.assertIn(chosen, tasks_in_crowded_cell)
    
    def test_different_experts_may_choose_differently(self):
        task1 = Task(true_type=1, arrival_time=0.0)
        task1.mixed_type = (0.5, 0.5)
        
        task2 = Task(true_type=2, arrival_time=1.0)
        task2.mixed_type = (0.8, 0.2)
        
        task_pool = [task1, task2]
        
        # Different experts have different success probabilities
        choice1 = self.policy.chooseTask(self.expert1, task_pool)
        choice2 = self.policy.chooseTask(self.expert2, task_pool)
        
        self.assertIn(choice1, task_pool)
        self.assertIn(choice2, task_pool)
    
    def test_backpressure_calculation_sanity(self):
        task = Task(true_type=1, arrival_time=0.0)
        
        chosen = self.policy.chooseTask(self.expert1, [task])
        self.assertEqual(chosen, task)
    
    def test_handles_tasks_with_varied_beliefs(self):
        task1 = Task(true_type=1, arrival_time=0.0)
        task1.mixed_type = (0.9, 0.1)

        task2 = Task(true_type=2, arrival_time=1.0)
        task2.mixed_type = (0.1, 0.9)

        task3 = Task(true_type=1, arrival_time=2.0)
        task3.mixed_type = (0.5, 0.5)

        task_pool = [task1, task2, task3]

        chosen = self.policy.chooseTask(self.expert1, task_pool)
        self.assertIn(chosen, task_pool)

    def test_match_returns_expert_and_task(self):
        # match() should return a (expert, task) pair, both from their respective pools
        tasks = [Task(true_type=1, arrival_time=0.0)]
        available_experts = [self.expert1]
        expert, task = self.policy.match(available_experts, tasks)
        self.assertIn(expert, available_experts)
        self.assertIn(task, tasks)


if __name__ == '__main__':
    unittest.main()