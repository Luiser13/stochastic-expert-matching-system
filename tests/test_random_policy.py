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

    def test_match_returns_expert_and_task(self):
        # match() should return a (expert, task) pair
        tasks = [Task(true_type=1, arrival_time=0.0)]
        expert, task = self.policy.match([self.expert], tasks)
        self.assertEqual(expert, self.expert)
        self.assertIn(task, tasks)

    def test_match_expert_chosen_from_available(self):
        # The returned expert should come from the available list
        expert2 = MockExpert(2)
        tasks = [Task(true_type=1, arrival_time=0.0)]
        available = [self.expert, expert2]

        for _ in range(20):
            expert, _ = self.policy.match(available, tasks)
            self.assertIn(expert, available)

    def test_approximate_uniform_distribution(self):
        # Over many draws, all tasks should be selected roughly equally
        tasks = [Task(true_type=1, arrival_time=float(i)) for i in range(3)]
        counts = {id(t): 0 for t in tasks}

        n = 300
        for _ in range(n):
            chosen = self.policy.chooseTask(self.expert, tasks)
            counts[id(chosen)] += 1

        # Each task should be chosen roughly n/3 times - allow a wide tolerance
        for count in counts.values():
            self.assertGreater(count, 50)


if __name__ == '__main__':
    unittest.main()