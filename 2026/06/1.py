from collections import defaultdict
import re
import math

# inFile = './2026/06/testinput.txt'
inFile = './2026/06/input.txt'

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

grid = []
# Take the first corner
corner = corners[0]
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
        break
  row += 1   
for gridline in grid:
    print(gridline)
print('xxxxxxxxxxxxxxxxx')

print(grid[-1][-1])
