#!/usr/bin/env python3

import unittest
from script import list_ids


class TestListIds(unittest.TestCase):
    def test_reads_testinput_ids(self):
        self.assertEqual(len(list_ids("./testinput.txt")), 21)

    def test_reads_input_ids(self):
        self.assertEqual(len(list_ids("./input.txt")), 1988)

    def test_raises_filenotfound(self):
        with self.assertRaises(FileNotFoundError):
            list_ids("what??")
