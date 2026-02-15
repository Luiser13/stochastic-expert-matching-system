from matching_policy import MatchingPolicy
from system_model import SystemModel
from cell_partition import CellPartition

class BackpressurePolicy(MatchingPolicy):
    
    def __init__(self, epsilon: float, system_model: SystemModel):
        super().__init__() # I think this is not necessary but I keep it anyways since its harmless
        self.epsilon = epsilon
        self.system_model = system_model # Store reference to system model
        self.cell_partition = CellPartition(epsilon)


    # Choose the tast with the maximum backpressure
    def chooseTask(self, expert, task_pool):
        
        # Count the number of tasks in each cell
        # We store the count in a dictionary for O(1) access and avoid loading all empty cells of a 2D array
        cell_counts = {}

        # Loop over all cells and init the count to 0
        for cell in self.cell_partition.all_the_cells:
            cell_counts[(cell.i, cell.j)] = 0

        # Count hte number of tasks in each cell
        for task in task_pool:
            cell = self.cell_partition.cell_of(task.mixed_type[0])
            cell_counts[(cell.i, cell.j)] += 1

        # Compute the backpressure for each task
        # Start the backpressure as small as possible to compute upwards
        max_backpressure = float('-inf')
        chosen_tasks = []

        for task in task_pool:
            pass
        
        # If multiple tasks have the same backpressure, choose one at random

        pass