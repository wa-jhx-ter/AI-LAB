# -*- coding: utf-8 -*-
"""
Created on Tue Oct  7 13:32:18 2025

@author: vnq25bju
"""

from state import State
import math

class Agent:
    def __init__(self, player):
        self.player = player
        self.opponent = 'O' if player == 'X' else 'X'

    def get_move(self, state):
        """Returns the best move using Minimax."""
        _, move = self.minimax(state, True)
        return move

    def minimax(self, state, maximizing):
        if state.is_terminal():
            return state.evaluate(self.player), None

        best_value = -math.inf if maximizing else math.inf
        best_move = None

        for move in state.get_valid_moves():
            new_state = state.clone()
            new_state.make_move(move[0], move[1], self.player if maximizing else self.opponent)
            value, _ = self.minimax(new_state, not maximizing)

            if maximizing:
                if value > best_value:
                    best_value = value
                    best_move = move
            else:
                if value < best_value:
                    best_value = value
                    best_move = move

        return best_value, best_move

    def ab_move(self, state):
        """Returns the best move using Alpha-Beta pruning."""
        _, move = self.alpha_beta(state, True, -math.inf, math.inf)
        return move

    def alpha_beta(self, state, maximizing, alpha, beta):
        if state.is_terminal():
            return state.evaluate(self.player), None

        best_value = -math.inf if maximizing else math.inf
        best_move = None

        for move in state.get_valid_moves():
            new_state = state.clone()
            new_state.make_move(move[0], move[1], self.player if maximizing else self.opponent)
            value, _ = self.alpha_beta(new_state, not maximizing, alpha, beta)

            if maximizing:
                if value > best_value:
                    best_value = value
                    best_move = move
                alpha = max(alpha, best_value)
            else:
                if value < best_value:
                    best_value = value
                    best_move = move
                beta = min(beta, best_value)

            if beta <= alpha:
                break

        return best_value, best_move