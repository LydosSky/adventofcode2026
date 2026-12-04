#!/usr/bin/env python3

import unittest
from script import list_programs, calculate_distance, rearrange_program, total_distance


class TestReadRobotPrograms(unittest.TestCase):
    def test_read_testinputs(self):
        self.assertEqual(len(list_programs("./testinput.txt")), 4)

    def test_read_input(self):
        self.assertEqual(len(list_programs("./input.txt")), 1)

    def test_filenotfound_error(self):
        with self.assertRaises(FileNotFoundError):
            list_programs("what???")


class TestCalculateDistance(unittest.TestCase):
    def test_same_color_distance(self):
        self.assertEqual(calculate_distance("r", "r"), 6)
        self.assertEqual(calculate_distance("o", "o"), 6)
        self.assertEqual(calculate_distance("y", "y"), 6)
        self.assertEqual(calculate_distance("g", "g"), 6)
        self.assertEqual(calculate_distance("b", "b"), 6)
        self.assertEqual(calculate_distance("v", "v"), 6)

    def test_distances(self):
        self.assertEqual(calculate_distance("r", "o"), 1)
        self.assertEqual(calculate_distance("r", "y"), 2)
        self.assertEqual(calculate_distance("r", "g"), 3)
        self.assertEqual(calculate_distance("r", "b"), 4)
        self.assertEqual(calculate_distance("r", "v"), 5)

    def test_more_distances(self):
        self.assertEqual(calculate_distance("v", "r"), 1)
        self.assertEqual(calculate_distance("v", "o"), 2)
        self.assertEqual(calculate_distance("v", "y"), 3)
        self.assertEqual(calculate_distance("v", "g"), 4)
        self.assertEqual(calculate_distance("v", "b"), 5)


class TestTotalDistance(unittest.TestCase):
    def setUp(self):
        self.programs = list_programs("./testinput.txt")

    def test_testinputs(self):
        self.assertEqual(total_distance(self.programs), [16, 11, 30, 35])


class TestRearrangePrograms(unittest.TestCase):
    def test_rearrange_examples(self):
        self.assertEqual(rearrange_program("rybryb"), "rrbbyy")
        self.assertEqual(rearrange_program("vrvbvg"), "rvvvbg")
        self.assertEqual(rearrange_program("groovyyoyo"), "rvgyyyoooo")
        self.assertEqual(rearrange_program("roygbvroygbvroygbv"), "rrrvvvbbbgggyyyooo")


class TestRearrangedTotalDistance(unittest.TestCase):
    def setUp(self):
        self.programs = [
            rearrange_program(program)
            for program in list_programs("parttwoexamples.txt")
        ]

    def test_given_examples(self):
        print("hELLO")
        self.assertEqual(total_distance(self.programs, True), [32, 33, 55, 103])
