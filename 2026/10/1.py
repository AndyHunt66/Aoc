
inFile = './10/testinput.txt'
inFile = './10/input.txt'

def mapPath(map, x, y, lastValue):
  global shelter
  lastValue += 1
  if type(map[x][y]) == int: #we've already been here
    if map[x][y] > lastValue:
      map[x][y] = lastValue
    else:
      return # Don't follow cheaper paths we've already done
  if map[x][y] == '@':
    map[x][y] = 0
    lastValue = 0
  if map[x][y] == '#':
    return
  if map[x][y] == 'S':  #Found the shelter
    if shelter > lastValue or shelter == 0:
       shelter = lastValue
    else:
       return # Don't follow cheaper paths we've already done
  if map[x][y] == '.':
     map[x][y] = lastValue

  # Check the next cell
  if x > 0 :
      mapPath(map,x-1,y,lastValue)
  if x < len(map) - 1:
      mapPath(map,x+1,y,lastValue)
  if y > 0:
      mapPath(map,x,y-1,lastValue)
  if y < len(map[x]) - 1:
      mapPath(map,x,y+1,lastValue)
  return shelter

f = open(inFile, 'r')
input = [ list(row) for row in  [ line.strip() for line in f.readlines()]]
# ind = [i for i, val in enumerate(input) if val == []]
#maps = [input[:ind[0]], input[ind[0]+1:ind[1]],input[ind[1]+1:]]
# if run == 'prod':
#   maps = [input[:ind[0]], input[ind[0]+1:ind[1]],input[ind[1]+1:],
#           input[ind:ind[0]], input[ind[0]+1:ind[1]],input[ind[1]+1:]]
maps = []
breaks = [x for x, line in enumerate(input) if line == []]
for x in range(len(breaks)+1):
  if x == 0:
     maps.append(input[0:breaks[x]])
  else:
    if x == len(breaks):
      maps.append(input[breaks[x-1]+1:])
    else:
      maps.append(input[breaks[x-1]+1:breaks[x]])

mapSums = []
for map in maps:
  # Shelters are all on the 2nd row
  shelters = [x for x, tile in enumerate(map[1]) if tile == '@']
  print(shelters)
  shelterPaths = []
  for y in shelters:
    shelter = 0
    shelterPaths.append( mapPath(map,1,y,0))
    #  print(shelter)
  mapSum = sum(shelterPaths)
  print(mapSum)
  mapSums.append(mapSum)

answer = 1
for x in mapSums:
   answer = answer * x

print(answer)