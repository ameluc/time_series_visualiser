"""
 ===============================================================
 main.py
 ===============================================================

 This entrypoint file is to be used in development
 for testing purposes.

 Author : Améluc Ahognidjè <ameluc.ahognidje@protonmail.com>
 Date : 2026-02-19
 Version : 1.0.0
"""

from unittest import main
import time_series_visualiser

# Testing the functions by calling them here
time_series_visualiser.draw_line_plot()
time_series_visualiser.draw_bar_plot()
time_series_visualiser.draw_box_plot()

# Running unit tests automatically
main(module="test_module", exit=False)
