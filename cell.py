# We store the cell objects in a separate file to avoid circular imports (Partitions and Policies)

class Cell():
    def __init__(self, i, j):
        self.i = i
        self.j = j