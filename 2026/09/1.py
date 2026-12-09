
inFile = './2026/09/testinput.txt'
inFile = './2026/09/input.txt'

grid = []


def getNeighboursCoords(x:int, y:int):
  returnValue = []
  if x != 0:
    returnValue.append([x-1,y])
  else:
    returnValue.append(['',''])
  if y != len(grid):
    returnValue.append([x,y+1])
  else:
    returnValue.append(['',''])
  if x != len(grid):
    returnValue.append([x+1,y])
  else:
    returnValue.append(['',''])
  if y != 0:
    returnValue.append([x,y-1])
  else:
    returnValue.append(['',''])

  return returnValue

def getNeighbourValues(x:int, y:int):
  returnValue = []
  for xN, yN in getNeighboursCoords(x,y):
    if xN != '':
      returnValue.append(grid[xN][yN])
    else:
      returnValue.append(' ')
  return returnValue

def checkPoint(x:int, y:int):
  if grid[x][y] != '.':
    return grid[x][y]
  up,right,down,left = getNeighbourValues(x,y)
  print("Up: {}, Right: {}, Down: {}, Left: {}".format(up,right,down,left))

  # Dead end?
  if [up,right,down,left].count('#') > 2:
    return '#'

  if [up,right,down,left].count('#') == 2:
    if up == '#' and right == '#':
      return '7'
    if up == '#' and down == '#':
      return '-'
    if up == '#' and left == '#':
      return 'F'
    if right == '#' and down == '#':
      return 'J'
    if right == '#' and left == '#':
      return '|'
    if down == '#' and left == '#':
      return 'L'
    
  
f = open(inFile, 'r')
grid = [ list(row) for row in  [ line.strip() for line in f.readlines()]]

## REMEMBER - grid[ROW][COLUMN]
print(grid[1][1])
print(grid[3][1])
print(grid[0][0])

# Fill in the corners
if grid[0][0] == '.':
    grid[0][0] = 'F'
if grid[0][len(grid)-1] == '.':
  grid[0][len(grid)-1] = '7'
if grid[len(grid)-1][len(grid)-1] == '.':
  grid[len(grid)-1][len(grid)-1] = 'J'
if grid[len(grid)-1][0] == '.':
  grid[len(grid)-1][0] = 'L'


# print(getNeighbourValues(0,5))
checkPoint(0,0)
checkPoint(4,6)
