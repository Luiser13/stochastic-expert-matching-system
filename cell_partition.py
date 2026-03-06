from cell import Cell
import math

# Partitions the belief space [0,1]^2 into a grid of cells of width epsilon
# Used by the backpressure policy to count tasks per cell
class CellPartition():
    def __init__(self, epsilon: float):
        self.epsilon = epsilon

        # Compute the amount of cells in each dimension
        # Upper bound
        max_index = math.ceil(1/epsilon)

        # Define the list to store the cells
        self.all_cells = []
        # Generate the cells
        for i in range(max_index):
            for j in range(max_index):
                cell = Cell(i,j)
                self.all_cells.append(cell)

    # Map a belief value zc1 to the corresponding Cell in the partition
    def cell_of(self, zc1):
        zc2 = 1 - zc1

        max_index = math.ceil(1/self.epsilon)

        # int() is the same as floor for +ive nums
        # We make sure to avoid roundiung to 1 and therefore reaching index 40, so cap at max_index - 1
        i = min(math.floor(zc1 / self.epsilon), max_index - 1)
        j = min(math.floor(zc2 / self.epsilon), max_index - 1)

        return Cell(i,j)

    def all_the_cells(self):
        return self.all_cells