import unittest
from maze import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )
        num_cols = 7
        num_rows = 0
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )
    
    def test_maze_break_entrance_and_exit(self):
        num_cols = 2
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )
        #m1._Maze__break_entrance_and_exit()
        #self.assertEqual(
        #    m1._Maze__cells[0][0].has_left_wall,
        #    True
        #)
        self.assertEqual(
            m1._Maze__cells[0][0].has_top_wall,
            False
        )
        #self.assertEqual(
        #    m1._Maze__cells[0][0].has_bottom_wall,
        #    True
        #)
        self.assertEqual(
            m1._Maze__cells[-1][-1].has_bottom_wall,
            False
        )
        num_cols = 7
        num_rows = 0
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )
        #m1._Maze__break_entrance_and_exit()

    def test_maze_reset_cells_visited(self):
        num_cols = 2
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )
        #m1._Maze__break_entrance_and_exit()
        #self.assertEqual(
        #    m1._Maze__cells[0][0].has_left_wall,
        #    True
        #)
        self.assertEqual(
            m1._Maze__cells[0][0].has_top_wall,
            False
        )
        #self.assertEqual(
        #    m1._Maze__cells[0][0].has_bottom_wall,
        #    True
        #)
        self.assertEqual(
            m1._Maze__cells[-1][-1].has_bottom_wall,
            False
        )
        #m1._Maze__break_walls_r()
        self.assertEqual(
            m1._Maze__cells[-1][1].visited,
            False
        )
        self.assertEqual(
            m1._Maze__cells[1][-1].visited,
            False
        )
        num_cols = 7
        num_rows = 0
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )
        #m1._Maze__break_entrance_and_exit()

if __name__ == "__main__":
    unittest.main()