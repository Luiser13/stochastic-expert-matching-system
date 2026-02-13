from cell import Cell


def test_cell_stores_indices():
    c = Cell(2, 5)
    assert c.i == 2
    assert c.j == 5
