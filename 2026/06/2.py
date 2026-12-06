from collections import defaultdict
import re
import math

# inFile = './2026/06/testinput.txt'
inFile = './06/input.txt'

lights = defaultdict(set)

    
f = open(inFile, 'r')
rows = [inputValues for inputValues in [line.strip() for line in f.readlines()]]
# print(rows)

for row in rows:
  wires = [int(x) for x in (re.split('-|,',row)   )]
  for wire in wires[1:]:
    lights[wires[0]].add(wire)
    lights[wire].add(wires[0])
# print(lights)

# Size of grid
gridLength = int(math.sqrt(len(lights)))
print("Grid Length: {}".format(gridLength))

# Find the corenrs:
corners = []
for light in lights:
  if len(lights[light]) == 2:
    corners.append(light)
# print(corners)

quadrants = []

for corner in corners:
  grid = []
  grid.append([corner])
  for light in lights:
    if corner in lights[light]:
      grid[0].append(light)
      break

  row = 0
  # Fill the first row
  while len(grid[row]) < gridLength/2 :
    for light in lights:
      if light not in grid[row] and  grid[row][-1] in lights[light] and len(lights[light])==3:
        grid[row].append(light)
        break
  row += 1

  while len(grid) < gridLength/2 :
    # fill the first column
    for light in lights:
      if row == 1:
        if light != grid[row-1][0]  and  light not in grid[row-1] and grid[row-1][0] in lights[light] and len(lights[light])==3: 
          grid.append([light])
      if light != grid[row-1][0] and light != grid[row-2][0] and  light not in grid[row-1] and grid[row-1][0] in lights[light] and len(lights[light])==3: 
        grid.append([light])
    # print(grid)
    # Fill rest of row
    while len(grid[row]) < gridLength/2 :
      for light in lights:
        if light not in grid[row] and light not in grid[row-1] and  grid[row][-1] in lights[light] and grid[row-1][len(grid[row])] in lights[light]:
          grid[row].append(light)
          ## DEBUG
          if light in [1,2,3,4]:
            print("light: {}, {} {}".format(light,len(grid[row]),row))
          break
    row += 1
  quadrants.append(grid)

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.   

# for grid in quadrants:
#   print(grid[-6][-11])
  # print(grid[-2][-2])
  # print(grid[-1][-1])