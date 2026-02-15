# We store the cell objects in a separate file to avoid circular imports (Partitions and Policies)
# This way we can just call .i and .j on cell objects
class Cell():
    def __init__(self, i, j):
        self.i = i
        self.j = j