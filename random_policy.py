from matching_policy import MatchingPolicy
import random

class RandomPolicy(MatchingPolicy):
    
    # Task is chosen at random uniformly, since random.choice chooses with p = 1/n
    def chooseTask(self, task_pool):
        return random.choice(task_pool)