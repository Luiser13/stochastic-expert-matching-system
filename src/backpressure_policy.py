from matching_policy import MatchingPolicy
from system_model import SystemModel
from cell_partition import CellPartition
import random

class BackpressurePolicy(MatchingPolicy):
    
    def __init__(self, epsilon: float, system_model: SystemModel):
        super().__init__() # I think this is not necessary but I keep it anyways since its harmless
        self.system_model = system_model # Store reference to system model
        self.cell_partition = CellPartition(epsilon)


    # Choose the tast with the maximum backpressure
    def chooseTask(self, expert, task_pool):
        
        # Count the number of tasks in each cell
        # We store the count in a dictionary for O(1) access and avoid loading all empty cells of a 2D array
        cell_counts = {}

        # # Loop over all cells and init the count to 0
        # for cell in self.cell_partition.all_cells:
        #     cell_counts[(cell.i, cell.j)] = 0

        # # Count hte number of tasks in each cell
        # for task in task_pool:
        #     cell = self.cell_partition.cell_of(task.mixed_type[0])
        #     cell_counts[(cell.i, cell.j)] += 1

        # Only count non-empty cells, we save 1600 iterations per chooseTask, faster
        for task in task_pool:
            cell = self.cell_partition.cell_of(task.mixed_type[0])
            key = (cell.i, cell.j)
            cell_counts[key] = cell_counts.get(key, 0) + 1

        
        # Start the backpressure as small as possible to compute upwards
        max_backpressure = float('-inf')
        chosen_tasks = []

        for task in task_pool:

            # Get the cell the task is in
            cell = self.cell_partition.cell_of(task.mixed_type[0])
            i1, j1 = cell.i, cell.j
            
            # Get the cell the task will be if expert fails with system model.phi
            new_mixed_type = self.system_model.phi(expert.type, task.mixed_type[0])
            failure_cell = self.cell_partition.cell_of(new_mixed_type[0])
            i2, j2 = failure_cell.i, failure_cell.j

            # Get psi (prob of failure) for the current task
            psi = self.system_model.psi(expert.type, task.mixed_type[0])

            # Compute the backpressure for the task
            # If the failure cell is not in the dictionary, we use get with default 0 to avoid key error
            backpressure = cell_counts[(i1, j1)] - psi*cell_counts.get((i2, j2), 0)

            # Keep track of the max backpressure
            if backpressure > max_backpressure:
                max_backpressure = backpressure
                chosen_tasks = [task]
            elif backpressure == max_backpressure:
                chosen_tasks.append(task)

        # If multiple tasks have the same backpressure, choose one at random
        return random.choice(chosen_tasks)