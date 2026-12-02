#!/usr/bin/env python3

import unittest
from script import list_ids, create_histogram


class TestListIds(unittest.TestCase):
    def test_reads_testinput_ids(self):
        self.assertEqual(len(list_ids("./testinput.txt")), 21)

    def test_reads_input_ids(self):
        self.assertEqual(len(list_ids("./input.txt")), 1988)

    def test_raises_filenotfound(self):
        with self.assertRaises(FileNotFoundError):
            list_ids("what??")


class TestCreateHistogramOfIds(unittest.TestCase):
    def setUp(self):
        self.ids = list_ids("./testinput.txt")

    def test_histogram_of_empty_list(self):
        self.assertEqual(create_histogram([]), {})

    def test_histogram_of_ids(self):
        histogram = create_histogram(
            [
                1,
                2,
                2,
                3,
                3,
                3,
                1,
                1,
                1,
                1,
            ]
        )
        self.assertEqual(len(histogram.keys()), 3)

    def test_histogram_of_ids_from_file(self):
        histogram = create_histogram(self.ids)
        self.assertEqual(sum(histogram.values()), len(self.ids))
