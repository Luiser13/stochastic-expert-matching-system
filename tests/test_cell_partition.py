import unittest
import sys
import math
sys.path.append('..')

from cell_partition import CellPartition
from cell import Cell

class TestCellPartition(unittest.TestCase):
    
    def setUp(self):
        self.epsilon = 0.25
        self.partition = CellPartition(self.epsilon)
    
    def test_number_of_cells(self):
        # For epsilon=0.25: ceil(1/0.25) = 4, so 4x4 = 16 cells
        expected_per_dimension = math.ceil(1 / self.epsilon)
        expected_total = expected_per_dimension ** 2
        
        self.assertEqual(len(self.partition.all_cells), expected_total)
        self.assertEqual(len(self.partition.all_cells), 16)
    
    def test_cell_of_origin(self):
        # z_c1=0.0: floor(0.0 / 0.25) = 0
        cell = self.partition.cell_of(0.0)
        self.assertEqual(cell.i, 0)
    
    def test_cell_of_midpoint(self):
        # z_c1=0.5: floor(0.5 / 0.25) = 2
        # z_c2=0.5: floor(0.5 / 0.25) = 2
        cell = self.partition.cell_of(0.5)
        
        self.assertEqual(cell.i, 2)
        self.assertEqual(cell.j, 2)
    
    def test_cell_of_boundary_lower(self):
        # z_c1 = 0.25: floor(0.25 / 0.25) = 1
        cell = self.partition.cell_of(0.25)
        self.assertEqual(cell.i, 1)
    
    def test_cell_of_just_below_boundary(self):
        # z_c1 = 0.24999: floor(0.24999 / 0.25) = 0
        cell = self.partition.cell_of(0.24999)
        self.assertEqual(cell.i, 0)
    
    def test_cell_of_near_one(self):
        # z_c1 = 0.99: floor(0.99 / 0.25) = 3
        # z_c2 = 0.01: floor(0.01 / 0.25) = 0
        cell = self.partition.cell_of(0.99)
        
        self.assertEqual(cell.i, 3)
        self.assertEqual(cell.j, 0)
    
    def test_cell_of_edge_case_one(self):
        # Edge case: z_c1 = 1.0
        # floor(1.0 / 0.25) = 4, which may exceed max index
        cell = self.partition.cell_of(1.0)
    
    def test_different_epsilon(self):
        # epsilon = 0.1 creates a 10x10 grid
        partition_fine = CellPartition(0.1)
        
        expected_cells = math.ceil(1 / 0.1) ** 2
        self.assertEqual(len(partition_fine.all_cells), expected_cells)
        self.assertEqual(len(partition_fine.all_cells), 100)
    
    def test_cell_objects_have_correct_indices(self):
        max_index = math.ceil(1 / self.epsilon)
        
        for cell in self.partition.all_cells:
            self.assertGreaterEqual(cell.i, 0)
            self.assertLess(cell.i, max_index)
            self.assertGreaterEqual(cell.j, 0)
            self.assertLess(cell.j, max_index)
    
    def test_all_cells_unique(self):
        # Check that all (i,j) pairs are unique
        cell_coords = [(cell.i, cell.j) for cell in self.partition.all_cells]
        unique_coords = set(cell_coords)
        
        self.assertEqual(len(cell_coords), len(unique_coords))


if __name__ == '__main__':
    unittest.main()