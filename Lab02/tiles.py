# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 08:52:48 2025

@author: taoyang_wu
"""

class State:
  size = 3

  def __init__(self, position,grid):
    '''
    pram: position - tuple (i,j)
    pram: grid - list of lists (a matrix of designated size)
    '''

    assert(len(grid) == State.size)
    assert(len(grid[0]) == State.size)
    assert(position[0] >= 0 and position[0] < State.size)
    assert(position[1] >= 0 and position[1] < State.size)

    self.pos = position
    self.grid = grid

  def __str__(self):
    out=f'{self.pos}'
    out+=f'\n{self.grid}'
    return out

  def clone(self):
    '''
    return: a clone (deep copy) of the current state
    '''
    cPos=self.pos[0],self.pos[1]
    cGrid = [[self.grid[i][j] for j in range(State.size)]
             for i in range(State.size) ]
    return State(cPos,cGrid)

  def __eq__(self,other):
    '''
    pram: other - State
    return: True if the states are equal, False otherwise
    '''
    if (self.pos[0]!=other.pos[0] or self.pos[1]!=other.pos[1]):
      return False
    for i in range(State.size):
      for j in range(State.size):
        if self.grid[i][j] != other.grid[i][j]:
          return False
    return True

  def moveUp(self):
    i,j = self.pos
    if i >=1 :
      st = self.clone()
      st.grid[i][j],st.grid[i-1][j] = st.grid[i-1][j],st.grid[i][j]
      st.pos = (i-1,j)
      return st
    return None

  def moveDown(self):
    i,j = self.pos
    if i+1 < State.size :
      st = self.clone()
      st.grid[i][j],st.grid[i+1][j] = st.grid[i+1][j],st.grid[i][j]
      st.pos = (i+1,j)
      return st
    return None

  def moveRight(self):
    i,j = self.pos
    if j+1 < State.size :
      st = self.clone()
      st.grid[i][j],st.grid[i][j+1] = st.grid[i][j+1],st.grid[i][j]
      st.pos = (i,j+1)
      return st
    return None


  def moveLeft(self):
    i,j = self.pos
    if j >=1 :
      st = self.clone()
      st.grid[i][j],st.grid[i][j-1] = st.grid[i][j-1],st.grid[i][j]
      st.pos = (i,j-1)
      return st
    return None

  def moves(self):
    '''
    return: a generator of all possible next states
    '''
    i,j = self.pos
    if i+1 < self.size :
      yield self.moveDown()
    if i >=1 :
      yield self.moveUp()
    if j+1 < self.size :
      yield self.moveRight()
    if j >=1 :
      yield self.moveLeft()

  

    #Two utility functions for later use

  def tPos(self,tile):
    '''
    pram: tile - int
    return: tuple (i,j) for the position of the tile; None if not found
    '''
    for i in range(self.size):
      for j in range(self.size):
        if self.grid[i][j] == tile:
          return (i,j)
    return None

  def mDist(self,other):
    '''
    pram: other - State
    return: the Manhattan distance between the two states
    '''
    result=0
    for t in range(1,self.size**2):
      p1 = self.tPos(t)
      p2 = other.tPos(t)
      if p1 != None and p2 != None:
        result+=abs(p1[0]-p2[0])+abs(p1[1]-p2[1])
    return result


def tester():

    #test
    grid = [[2,1,6],[4,0,8],[7,5,3]]
    st=State((1,1),grid)
    
    for next_state in st.moves():
      print(next_state)
      print(next_state.mDist(st))
      
if __name__=='__main__':
    tester()