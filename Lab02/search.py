# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 13:17:22 2025

@author: vnq25bju
"""

from tiles import State

pass

def dfs(start, end):
    stack = [(start, [])]
    visited = set()

    while stack:
        current, path = stack.pop()
        if current == end:
            return path
        visited.add(current)

        for move, neighbor in current.successors():
            if neighbor not in visited:
                stack.append((neighbor, path + [move]))


#teststate = [2,1, [[2, 1, 6], [4, 5, 8], [7, 0, 3]]]

def dfs_r(start, end, visited=None, path=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []

    if start == end:
        return path

    visited.add(start)

    for move, neighbor in start.successors():
        if neighbor not in visited:
            result = dfs_r(neighbor, end, visited, path + [move])
            if result is not None:
                return result


import heapq

def heuristic(state, goal):
    # Example: Manhattan distance
    return state.manhattan_distance(goal)

def astar(start, end):
    open_set = []
    heapq.heappush(open_set, (0, start, []))
    visited = set()

    while open_set:
        cost, current, path = heapq.heappop(open_set)
        if current == end:
            return path
        visited.add(current)

        for move, neighbor in current.successors():
            if neighbor not in visited:
                new_cost = cost + 1 + heuristic(neighbor, end)
                heapq.heappush(open_set, (new_cost, neighbor, path + [move]))
    return None





def dls(current, end, depth, path, visited):
    if depth == 0 and current == end:
        return path
    if depth > 0:
        visited.add(current)
        for move, neighbor in current.successors():
            if neighbor not in visited:
                result = dls(neighbor, end, depth - 1, path + [move], visited)
                if result is not None:
                    return result
    return None

def id_dfs(start, end):
    depth = 0
    while True:
        visited = set()
        result = dls(start, end, depth, [], visited)
        if result is not None:
            return result
        depth += 1

import time

def compare_algorithms(start, end):
    algorithms = {
        "DFS": dfs,
        "Recursive DFS": dfs_r,
        "A*": astar,
        "ID-DFS": id_dfs
    }

    results = {}

    for name, func in algorithms.items():
        start_time = time.perf_counter()
        try:
            path = func(start, end)
        except Exception as e:
            path = None
        end_time = time.perf_counter()

        results[name] = {
            "Found": path is not None,
            "Length": len(path) if path else 0,
            "Time": end_time - start_time
        }

    for algo, data in results.items():
        print(f"{algo}: Found={data['Found']}, Length={data['Length']}, Time={data['Time']:.4f}s")



import timeit
def test():
    """Simple test function"""
    L = [i for i in range(100)]
if __name__ == '__main__':
    print(timeit.timeit("test()", setup="from __main__ import test", number=10))
