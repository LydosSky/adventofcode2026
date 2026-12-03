#!/usr/bin/env python3

import unittest
from script import list_programs


class TestReadRobotPrograms(unittest.TestCase):
    def test_read_testinputs(self):
        self.assertEqual(len(list_programs("./testinput.txt")), 4)

    def test_read_inpute(self):
        self.assertEqual(len(list_programs("./input.txt")), 1)

    def test_filenotfound_error(self):
        with self.assertRaises(FileNotFoundError):
            list_programs("what???")
