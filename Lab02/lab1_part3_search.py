# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 09:02:49 2025

@author: taoyang_wu
"""

graph_data={'A':['B','C'], 'B':['A','D','E'],
            'C':['A','F'], 'D':['B'],
            'E':['B','F'], 'F':['C','E']
            }


def dfs(graph,start):
  visited,stack=[],[start]
  while stack:
    vertex=stack.pop()
    if vertex not in visited:
      visited.append(vertex)
      #obtain remaining adjacent vertices
      adj=[u for u in graph[vertex].copy() if u not in visited]
      stack.extend(adj)
  return visited

#test
result=dfs(graph_data,'A')
print(result)



##A path
def dfs_path(graph,start,goal):
  stack=[(start,[start])]
  while stack:
    vertex,path=stack.pop()
    #obtain remaining adjacent vertices
    adj=[u for u in graph[vertex].copy() if u not in path]
    for v in adj:  #next vertex to explore
      if v==goal:
        return path+[v]
      else:
        stack.append((v,path+[v]))

#one path from one vertex to another
print( dfs_path(graph_data,'A','F') )




#All paths
def dfs_paths(graph,start,goal):
  stack=[(start,[start])]
  while stack:
    vertex,path=stack.pop()
    #obtain remaining adjacent vertices
    adj=[u for u in graph[vertex].copy() if u not in path]
    for v in adj:  #next vertex to explore
      if v==goal:
        yield path+[v]
      else:
        stack.append((v,path+[v]))

#possible paths from one vertex to another
print(list(dfs_paths(graph_data,'A','F')))