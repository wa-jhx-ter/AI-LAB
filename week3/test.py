# -*- coding: utf-8 -*-
"""
Created on Tue Oct  7 13:04:06 2025

@author: vnq25bju
"""

from state import State

#test
grid = [['X','O','X'],[' ',' ','X'],['O',' ',' ']]
st=State(grid)

st.get_valid_moves()

st.make_move(1, 1, 'X')

print(st.clone())

print(st.is_terminal())

print(st.get_winner())