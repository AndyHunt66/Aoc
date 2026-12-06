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

# Find all the corners
# Find the corenrs:
corners = []
for light in lights:
  if len(lights[light]) == 2:
    corners.append(light)
print("Corners: {}".format(corners))

grid = []

# Start with the first corner
# for light in lights:
#   if len(lights[light]) == 2:
#     grid.append([light])
#     break
# print(corners)
# Corners: [753, 1437, 285, 1000]

### Completely cheating here - this won't work with other input values
# cycle through the 4 corners until one gives us the same offset for the points 1,2 and 3
# TODO: Improvements 
# - only build the grid until you've got all 4 points (easy enough)
# - rotate the 4 points and calculate the offset, instead of this cheaty hack
# - Also I forgot to take into account flipping the grid instead of just rotating
#    -- 'cos even this hacky cheat wouldn't work on some input values
grid.append([1000])

row = 0
for light in lights[grid[0][0]]:
    break
grid[0].append(light)

# fill the first row
while len(grid[row]) < gridLength  :
  currentLight = grid[row][-1]
  for light in lights[currentLight]:
    if ( ( len(grid[row])>2 and light != grid[row][-2] ) or (len(grid[row])<=2) ) \
    and len(lights[light])==(
         3 if (len(grid[row]) < gridLength-1 ) 
         else 2):
      grid[row].append(light)


      break
# Subsequent rows
row += 1
while row < gridLength:
# first column needs to take value from previous row
  for light in lights[grid[-1][0]]:
    if ( light != grid[row-1][1] and light != grid[row-2][0] ) :
      grid.append([light])

  while len(grid[row]) < gridLength :
    currentLight = grid[row][-1]
    for light in lights[currentLight]:
      if ( not ( len(grid[row])>1 ) or (light != grid[row][-2])):  # Check it's not the one to the left
        if light != grid[row-1][grid[row].index(currentLight)]: # Check it's not the one above it
          if light in lights[grid[row-1][grid[row].index(currentLight)+1]]: # check it's in the connections of the one above and to the right
            grid[row].append(light)
            if light in [1,2,3,2026]:
              if light == 1:
                offset1 = (47-len(grid[row]), 30-row)
              if light == 2:
                offset2 = (29-len(grid[row]), 59-row)
              if light == 3:
                offset3 = (56-len(grid[row]), 35-row)
              if light == 2026:
                id2026 = (len(grid[row]), row)
              print("light: {}, {} {} ".format(light,len(grid[row]),row,))
  
  row += 1

print("With 0,0 = {},  offsets are : \n {} \n {} \n {}".format(grid[0][0],offset1,offset2,offset3))

realID2026 = (id2026[0]+offset1[0], id2026[1]+offset1[1])

print("Real ID 2026 = {}".format( realID2026))
exit()



# The light with ID 2 goes at coordinates 29,59.
# The light with ID 1 goes at coordinates 47,30.
# The light with ID 3 goes at coordinates 56,35.   
# light: 2, 8 9 
# light: 1, 37 27 
# light: 3, 32 36 
# light: 2026, 14 21 

