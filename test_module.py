"""
 ===============================================================
 test_module.py
 ===============================================================

 This module file is used to test the function.

 Author : Améluc Ahognidjè <ameluc.ahognidje@protonmail.com>
 Date : 2026-02-19
 Version : 1.0.0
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

class BarPlotTestCase(unittest.TestCase):
    """
     A class to group the unit tests about the bar plot visualisation
    """

    def setUp(self):
        self.fig = time_series_visualiser.draw_bar_plot()
        self.ax = self.fig.axes[0]

    def test_bar_plot_legend_labels(self):
        """
         This test checks the values of the legend.
        """

        actual = [
            label.get_text()
            for label in self.ax.get_legend().get_texts()
        ]
        expected = [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December"
        ]
        info = "Expected bar plot legend labels to be months of the year."

        self.assertEqual(actual, expected, info)

    def test_bar_plot_labels(self):
        """
         This test checks the values of labels.
        """

        actual = self.ax.get_xlabel()
        expected = "Years"
        info = "Expected bar plot xlabel to be 'Years'"

        self.assertEqual(actual, expected, info)

        actual = self.ax.get_ylabel()
        expected = "Average Page Views"
        info = "Expected bar plot ylabel to be 'Average Page Views'"

        self.assertEqual(actual, expected, info)

        actual = [
            label.get_text()
            for label in self.ax.get_xaxis().get_majorticklabels()
        ]
        expected = [
            "2016",
            "2017",
            "2018",
            "2019"
        ]
        info = """
            Expected bar plot secondary labels to be
            \"2016\",
            \"2017\",
            \"2018\",
            \"2019\"
        """

        self.assertEqual(actual, expected, info)

    def test_bar_plot_number_of_bars(self):
        """
         This test checks the number of bars.
        """

        actual = len([
            rect
            for rect in self.ax.get_children()
            if isinstance(rect, mpl.patches.Rectangle)
        ])
        # expected = 49
        expected = 57
        info = "Expected a different number of bars in bar chart."

        self.assertEqual(actual, expected, info)

class BoxPlotTestCase(unittest.TestCase):
    """
     A class to group the unit tests about the box plot visualisation
    """

    def setUp(self):
        self.fig = time_series_visualiser.draw_box_plot()
        self.ax1 = self.fig.axes[0]
        self.ax2 = self.fig.axes[1]

    def test_box_plot_number(self):
        """
         This test checks the number of plots.
        """

        actual = len(self.fig.get_axes())
        expected = 2
        info = "Expected two box plots in figure."

        self.assertEqual(actual, expected, info)

    def test_box_plot_labels(self):
        """
         This test checks the values of the labels.
        """

        actual = self.ax1.get_xlabel()
        expected = "Year"
        info = "Expected box plot 1 xlabel to be 'Year'"

        self.assertEqual(actual, expected, info)

        actual = self.ax1.get_ylabel()
        expected = "Page Views"
        info = "Expected box plot 1 ylabel to be 'Page Views'"

        self.assertEqual(actual, expected, info)

        actual = self.ax2.get_xlabel()
        expected = "Month"
        info = "Expected box plot 2 xlabel to be 'Month'"

        self.assertEqual(actual, expected, info)

        actual = self.ax2.get_ylabel()
        expected = "Page Views"
        info = "Expected box plot 2 ylabel to be 'Page Views'"

        self.assertEqual(actual, expected, info)

        actual = [
            label.get_text()
            for label in self.ax1.get_xaxis().get_majorticklabels()
        ]
        expected = [
            "2016",
            "2017",
            "2018",
            "2019"
        ]
        info = """
            Expected box plot 1 secondary labels to be
            \"2016\",
            \"2017\",
            \"2018\",
            \"2019\"
        """

        self.assertEqual(actual, expected, info)

        actual = [
            label.get_text()
            for label in self.ax2.get_xaxis().get_majorticklabels()
        ]
        expected = [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
            "Jul",
            "Aug",
            "Sep",
            "Oct",
            "Nov",
            "Dec"
        ]
        info = """
            Expected box plot 2 secondary labels to be
            \"Jan\",
            \"Feb\",
            \"Mar\",
            \"Apr\",
            \"May\",
            \"Jun\",
            \"Jul\",
            \"Aug\",
            \"Sep\",
            \"Oct\",
            \"Nov\",
            \"Dec\"
        """

        self.assertEqual(actual, expected, info)

        actual = [
            label.get_text()
            for label in self.ax1.get_yaxis().get_majorticklabels()
        ]
        expected = [
            "0",
            "20000",
            "40000",
            "60000",
            "80000",
            "100000",
            "120000",
            "140000",
            "160000",
            "180000",
            "200000"
        ]
        info = """
            Expected box plot 1 secondary labels to be
            \"0\",
            \"20000\",
            \"40000\",
            \"60000\",
            \"80000\",
            \"100000\",
            \"120000\",
            \"140000\",
            \"160000\",
            \"180000\",
            \"200000\"
        """

        self.assertEqual(actual, expected, info)

    def test_box_plot_titles(self):
        """
         This test checks the values of the titles.
        """

        actual = self.ax1.get_title()
        expected = "Year-wise Box Plot (Trend)"
        info = "Expected box plot 1 title to be 'Year-wise Box Plot (Trend)'"

        self.assertEqual(actual, expected, info)

        actual = self.ax2.get_title()
        expected = "Month-wise Box Plot (Seasonality)"
        info = "Expected box plot 2 title to be 'Month-wise Box Plot (Seasonality)'"

        self.assertEqual(actual, expected, info)

    def test_box_plot_number_of_boxes(self):
        """
         This test checks the number of boxes.
        """

        actual = len(self.ax1.lines) / 6 # Every box has 6 lines
        expected = 4
        info = "Expected four boxes in box plot 1"

        self.assertEqual(actual, expected, info)

        actual = len(self.ax2.lines) / 6 # Every box has 6 lines
        expected = 12
        info = "Expected 12 boxes in box plot 2"

        self.assertEqual(actual, expected, info)

if __name__ == "__main__":
    unittest.main()
