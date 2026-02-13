import math

from cell_partition import CellPartition


def test_partition_creates_expected_number_of_cells():
    partition = CellPartition(0.25)
    assert len(partition.all_cells) == 16


def test_partition_cell_indices_within_grid():
    epsilon = 0.2
    partition = CellPartition(epsilon)
    max_index = math.ceil(1 / epsilon)

    for cell in partition.all_cells:
        assert 0 <= cell.i < max_index
        assert 0 <= cell.j < max_index


def test_cell_of_maps_distribution_to_expected_cell():
    partition = CellPartition(0.25)

    cell = partition.cell_of(0.2)

    assert cell.i == 0
    assert cell.j == 3
