"""
 ===============================================================
 test_module.py
 ===============================================================

 This module file is used to test the function.

 Author : Améluc Ahognidjè <ameluc.ahognidje@protonmail.com>
 Date : 2026-02-19
 Version : 0.2.5
"""

import unittest
import time_series_visualiser
import matplotlib as mpl

class DataCleaningTestCase(unittest.TestCase):
    """
     A class to group the unit tests to check if data
     is cleaned correctly.
    """

    def test_data_cleaning(self):
        """
         This test checks the values of the heat map.
        """

        # actual = int(time_series_visualiser.df.count(numeric_only=True))
        actual = int(time_series_visualiser.df["value"].count())
        expected = 1238
        info = "Expected DataFrame count after cleaning to be 1238."

        self.assertEqual(actual, expected, info)

if __name__ == "__main__":
    unittest.main()
