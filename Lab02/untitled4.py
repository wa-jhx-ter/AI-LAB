# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 14:18:25 2025

@author: vnq25bju
"""


from tiles import State

# Define the start and goal configurations
start_grid = [[1, 2, 3], [4, 0, 6], [7, 5, 8]]  # 0 is the blank tile
goal_grid = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

# Create State instances
start_state = State(start_grid)
goal_state = State(goal_grid)

from search import compare_algorithms

