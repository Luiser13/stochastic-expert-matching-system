import unittest
import sys
sys.path.append('..')

from cell import Cell

class TestCell(unittest.TestCase):

    def test_initialization(self):
        cell = Cell(2, 3)
        self.assertEqual(cell.i, 2)
        self.assertEqual(cell.j, 3)

    def test_initialization_zero(self):
        cell = Cell(0, 0)
        self.assertEqual(cell.i, 0)
        self.assertEqual(cell.j, 0)

    def test_i_and_j_are_independent(self):
        # i and j can differ - they index separate dimensions
        cell = Cell(1, 5)
        self.assertNotEqual(cell.i, cell.j)

    def test_large_indices(self):
        cell = Cell(39, 39)
        self.assertEqual(cell.i, 39)
        self.assertEqual(cell.j, 39)


if __name__ == '__main__':
    unittest.main()
