"""
Unit 5 Assignment 2: Formal test cases for linear and binary search.
Run with:  python -m unittest test_search.py -v
"""

import unittest
from unit5_searching_analysis import linear_search, binary_search


class TestLinearSearch(unittest.TestCase):

    def test_found_middle(self):
        self.assertEqual(linear_search([55, 67, 72, 81, 90, 95], 81), 3)

    def test_found_first(self):
        self.assertEqual(linear_search([10, 20, 30, 40, 50], 10), 0)

    def test_found_last(self):
        self.assertEqual(linear_search([10, 20, 30, 40, 50], 50), 4)

    def test_not_found(self):
        self.assertEqual(linear_search([10, 20, 30, 40, 50], 35), -1)

    def test_empty_list(self):
        self.assertEqual(linear_search([], 5), -1)

    def test_single_element_found(self):
        self.assertEqual(linear_search([42], 42), 0)

    def test_single_element_not_found(self):
        self.assertEqual(linear_search([42], 7), -1)


class TestBinarySearch(unittest.TestCase):

    def setUp(self):
        self.data = list(range(0, 2048, 2))  # 1,024 sorted elements

    def test_found_middle(self):
        self.assertEqual(binary_search([55, 67, 72, 81, 90, 95], 81), 3)

    def test_found_first(self):
        self.assertEqual(binary_search([10, 20, 30, 40, 50], 10), 0)

    def test_found_last(self):
        self.assertEqual(binary_search([10, 20, 30, 40, 50], 50), 4)

    def test_not_found(self):
        self.assertEqual(binary_search([10, 20, 30, 40, 50], 35), -1)

    def test_empty_list(self):
        self.assertEqual(binary_search([], 5), -1)

    def test_single_element_found(self):
        self.assertEqual(binary_search([42], 42), 0)

    def test_single_element_not_found(self):
        self.assertEqual(binary_search([42], 7), -1)

    def test_large_dataset(self):
        self.assertEqual(binary_search(self.data, 2044), 1022)
        self.assertEqual(binary_search(self.data, 0), 0)
        self.assertEqual(binary_search(self.data, 1), -1)


if __name__ == "__main__":
    unittest.main()