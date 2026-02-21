"""
 ===============================================================
 test_module.py
 ===============================================================

 This module file is used to test the function.

 Author : Améluc Ahognidjè <ameluc.ahognidje@protonmail.com>
 Date : 2026-02-19
 Version : 0.5.0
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

class LinePlotTestCase(unittest.TestCase):
    """
     A class to group the unit tests about the line plot visualisation
    """

    def setUp(self):
        self.fig = time_series_visualiser.draw_line_plot()
        self.ax = self.fig.axes[0]

    def test_line_plot_title(self):
        """
         This test checks the values of the title.
        """

        actual = self.ax.get_title()
        expected = "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
        info = f"Expected line plot title to be \"{expected}\""

        self.assertEqual(actual, expected, info)

    def test_line_plot_labels(self):
        """
         This test checks the values of the label.
        """

        actual = self.ax.get_xlabel()
        expected = "Date"
        info = "Expected line plot xlabel to be \"Date\""

        self.assertEqual(actual, expected, info)

        actual = self.ax.get_ylabel()
        expected = "Page Views"
        info = "Expected line plot ylabel to be \"Page Views\""

        self.assertEqual(actual, expected, info)

    def test_line_plot_data_quantity(self):
        """
         This test checks the number of data points.
        """

        actual = len(self.ax.lines[0].get_ydata())
        expected = 1238
        info = "Expected number of data points in line plot to be 1238."

        self.assertEqual(actual, expected, info)

if __name__ == "__main__":
    unittest.main()
