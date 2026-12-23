import unittest

from solver import solve


class SolverTest(unittest.TestCase):
    def test_solver_is_pending(self):
        with self.assertRaises(NotImplementedError):
            solve({})


if __name__ == "__main__":
    unittest.main()
