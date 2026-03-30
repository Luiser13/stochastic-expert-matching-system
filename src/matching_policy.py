from abc import ABC, abstractmethod
import random

"""
This file defines the abstract class MatchingPolicy, which is the base class
for all matching policies. It defines the interface for matching an available expert
to a task in the pool.
"""

class MatchingPolicy(ABC):

    def __init__(self):
        super().__init__()
        pass

    # Matches an available expert to a task in the pool
    # Expert selection is always uniform random, task selection is policy-dependent
    def match(self, available_experts, task_pool):
        expert = self.chooseExpert(available_experts)
        task = self.chooseTask(expert, task_pool)
        return (expert, task)
    
    # Choose one expert unif random from available experts
    def chooseExpert(self, available_experts):
        return random.choice(available_experts)

    @abstractmethod
    # Choose one task from the task pool, delegated to subclasses
    def chooseTask(self, expert, task_pool):
        pass