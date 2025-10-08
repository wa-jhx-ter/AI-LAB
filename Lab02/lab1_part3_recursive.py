# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 09:08:31 2025

@author: taoyang_wu
"""

graph_data={'A':['B','C'], 'B':['A','D','E'],
            'C':['A','F'], 'D':['B'],
            'E':['B','F'], 'F':['C','E']
            }


def dfsr(graph,start,visited=None):
  if visited==None:
    visited=[]
  if start not in visited:
    visited.append(start)
  #obtain remaining adjacent vertices
  adj=[u for u in graph[start].copy() if u not in visited]
  for v in adj:
    dfsr(graph,v,visited)
  return visited

#test
print(dfsr(graph_data,'A'))


def dfsr_path(graph,start,goal,path=None):
  if path == None:
    path=[start]
  if start == goal:
    return path
  #obtain remaining adjacent vertices
  adj=[u for u in graph[start].copy() if u not in path]
  #Aware the case when adj is empty: return None
  for v in adj:  #next vertex to explore
    solution=dfsr_path(graph,v,goal,path+[v])
    if solution!=None:
      return solution
#one path from one vertex to another
print(dfsr_path(graph_data,'A','F'))
  
#A reursive approach for all paths

def dfsr_paths(graph,start,goal,path=None):
  if path == None:
    path=[start]
  if start == goal:
    yield path
  #obtain remaining adjacent vertices
  adj=[u for u in graph[start].copy() if u not in path]
  #Yield from is used to get results from another generator
  for v in adj:  #next vertex to explore
    yield from dfsr_paths(graph,v,goal,path+[v])



#one path from one vertex to another
print(list(dfsr_paths(graph_data,'A','F')))


