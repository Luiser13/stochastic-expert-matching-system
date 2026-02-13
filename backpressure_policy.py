from matching_policy import MatchingPolicy
from system_model import SystemModel
from cell_partition import CellPartition

class BackpressurePolicy(MatchingPolicy):
    
    def __init__(self, epsilon: float, system_model: SystemModel):
        super().__init__() # I think this is not necessary but I keep it anyways since its harmless
        self.epsilon = epsilon
        self.system_model = system_model # Store reference to system model
        self.cell_partition = CellPartition(epsilon)

    def chooseTask(self, expert, task_pool):
        pass