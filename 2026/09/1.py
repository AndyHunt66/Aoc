
inFile = './09/testinput.txt'
inFile = './09/input.txt'

grid = []


def getNeighboursCoords(x:int, y:int):
  returnValue = []
  if x != 0:
    returnValue.append([x-1,y])
  else:
    returnValue.append(['',''])
  if y != len(grid)-1:
    returnValue.append([x,y+1])
  else:
    returnValue.append(['',''])
  if x != len(grid)-1:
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

# Returns (M)ust, (C)an, (B)locked for each direction
def getConstraints(x:int,y:int):
  up,right,down,left = getNeighbourValues(x,y)
  constraints = []
  if up in ['F','|','7']:
    constraints.append('M')
  else:
    if up == '.':
      constraints.append('C')
    else:
      constraints.append('B')
  
  if right in ['-','J','7']:
    constraints.append('M')
  else:
    if right == '.':
      constraints.append('C')
    else:
      constraints.append('B')

  if down in ['|','L','J']:
    constraints.append('M')
  else:
    if down == '.':
      constraints.append('C')
    else:
      constraints.append('B')

  if left in ['-','F','L']:
    constraints.append('M')
  else:
    if left == '.':
      constraints.append('C')
    else:
      constraints.append('B')
  return constraints

def fillFromConstraints(x:int,y:int):
  if grid[x][y] != '.':
    return grid[x][y]

  consts = getConstraints(x,y)
  if consts.count('C') > 2:
    grid[x][y]='.'
    return '.'
  if consts.count('M') == 2:
    if [consts[0],consts[1]] == ['M','M']:
      grid[x][y]='L'
      return 'L'
    if [consts[0],consts[2]] == ['M','M']:
      grid[x][y]='|'
      return '|'
    if [consts[0],consts[3]] == ['M','M']:
      grid[x][y]='J'
      return 'J'
    
    if [consts[1],consts[2]] == ['M','M']:
      grid[x][y]='F'
      return 'F'
    if [consts[1],consts[3]] == ['M','M']:
      grid[x][y]='-'
      return '-'

    if [consts[2],consts[3]] == ['M','M']:
      grid[x][y]='7'
      return '7'

  if consts.count('B') > 1:
    if consts.count('B') == 2:
      if [consts[0],consts[1]] == ['B','B']:
        grid[x][y]='7'
        return '7'
      if [consts[0],consts[2]] == ['B','B']:
        grid[x][y]='-'
        return '-'
      if [consts[0],consts[3]] == ['B','B']:
        grid[x][y]='F'
        return 'F'
      if [consts[1],consts[2]] == ['B','B']:
        grid[x][y]='J'
        return 'J'
      if [consts[1],consts[3]] == ['B','B']:
        grid[x][y]='|'
        return '|'
      if [consts[2],consts[2]] == ['B','B']:
        grid[x][y]='L'
        return 'L'
    else:
      grid[x][y]='#'
      return '#'  # Dead end

  cans = consts.count('C')
  musts = consts.count('M')
  if musts + cans > 2:
    grid[x][y]='.'
    return '.'  # we already know M != 2
  ## I think this menas that musts+cans has to == 2
  if consts[0] in ['M','C'] and consts[1] in ['M','C']:
    grid[x][y]='L'
    return 'L'
  if consts[0] in ['M','C'] and consts[2] in ['M','C']:
    grid[x][y]='|'
    return '|'
  if consts[0] in ['M','C'] and consts[3] in ['M','C']:
    grid[x][y]='J'
    return 'J'
  if consts[1] in ['M','C'] and consts[2] in ['M','C']:
    grid[x][y]='F'
    return 'F'
  if consts[1] in ['M','C'] and consts[3] in ['M','C']:
    grid[x][y]='-'
    return '-'
  if consts[2] in ['M','C'] and consts[3] in ['M','C']:
    grid[x][y]='7'
    return '7'

  exit("Something went wrong")


costs = {'#':0, '.':0, '|': 2,'-': 3,'F': 5 ,'7': 7 ,'L': 11,'J': 13 }
        


f = open(inFile, 'r')
grid = [ list(row) for row in  [ line.strip() for line in f.readlines()]]

## REMEMBER - grid[ROW][COLUMN]
print(grid[1][1])
print(grid[3][1])
print(grid[0][0])
print(grid[0][5])

fillFromConstraints(1,1)
fillFromConstraints(3,1)
fillFromConstraints(0,0)
fillFromConstraints(0,5)
print(grid[1][1])
print(grid[3][1])
print(grid[0][0])
print(grid[0][5])


changes = 1
while changes > 0:
  changes = 0
  for rowIdx,row in enumerate(grid):
    for ptIdx,point in enumerate(row):
      if grid[rowIdx][ptIdx] == '.':
        if grid[rowIdx][ptIdx] != fillFromConstraints(rowIdx,ptIdx):
          changes += 1
  print("Changes: {}".format(changes))


for row in grid:
  print(''.join(row))

# Calculate cost
runningTotal=0
for xIdx, x in enumerate(grid):
  for yiDx, y in enumerate(x):
    factor = 1 + 1000*yiDx + xIdx
    runningTotal += factor*costs[grid[xIdx][yiDx]]
    print(runningTotal)