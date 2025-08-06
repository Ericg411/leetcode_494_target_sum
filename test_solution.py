import unittest
from solution import Solution

class TestFindTargetSumWays(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_case_1(self):
        nums = [1, 1, 1, 1, 1]
        target = 3
        expected = 5
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

    def test_case_2(self):
        nums = [1]
        target = 1
        expected = 1
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

    def test_case_3(self):
        nums = [1, 2, 3]
        target = 4
        expected = 1
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

    def test_case_4(self):
        nums = [0, 0, 0, 0, 0]
        target = 0
        expected = 32 
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

    def test_case_5(self):
        nums = [2, 2, 1]
        target = 1
        expected = 2
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

    def test_case_6(self):
        nums = []
        target = 0
        expected = 1  
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

    def test_case_7(self):
        nums = [1, 2, 3, 4, 5]
        target = 10
        expected = 0
        self.assertEqual(self.solution.findTargetSumWays(nums, target), expected)

if __name__ == '__main__':
    unittest.main()
