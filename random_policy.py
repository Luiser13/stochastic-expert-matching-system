from matching_policy import MatchingPolicy
import random

class RandomPolicy(MatchingPolicy):

    def __init__(self):
        super().__init__()
    
    # Task is chosen at random uniformly, since random.choice chooses with p = 1/n
    def chooseTask(self, expert, task_pool):
        return random.choice(task_pool)