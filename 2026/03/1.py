# inFile = './2026/03/testinput196.txt'
inFile = './input.txt'

    
f = open(inFile, 'r')
rows = [list(inputValues) for inputValues in [line.strip() for line in f.readlines()]]
# print(rows)

def allTreesInRow(thisRow: list):
  return [i for i, x in enumerate(thisRow) if x == '#']

squares = 0
for  idx, row in enumerate(rows):
  trees = allTreesInRow(row)
  for tlIdx, tree in enumerate(trees):
    # (tlIdx, tree) would be the top left tree of the square
    #  print(tlIdx, ",",tree)

    # Find the potential Top Right tree
    for trIdx, trTree in enumerate(trees[tlIdx+1:]):
      sideLength = trTree - tree
      # check for bottom left corner
      if idx + sideLength < len(rows):
        if rows[idx + sideLength][tree] == '#':
          #check for bottom right corner
          if rows[idx + sideLength][trTree] == '#':
            #found a square
            squares+=1

print("Part 1 : ",squares)

# Now find all offset squares
# idx is the current row index
for  idx, row in enumerate(rows):
  trees = allTreesInRow(row)
  # tIdx is the row index of the top corner
  # tree is the column index of the top corner
  for tIdx, tree in enumerate(trees):
    # The top corner can never be in the first column or last column
    if tree == 0 or tree == len(row)-1:
      continue
    # Check the lower rows for a left corner to the left of the top corner
    for subRowIdx, subRow in enumerate(rows):
      # Don't look at rows above us
      if subRowIdx <= idx:
        continue
      # Don't look at rows so far down that we don't have enough space on the right
      if subRowIdx - idx + tree > len(row)-1:
        continue

      subRowTrees = allTreesInRow(subRow)
      for subRowTree in subRowTrees:
        # Don't look at Left points that are directly under the Top point - these are already accounted for in Part 1
        # and don't look at points to the right of the Top point - we're only looking for the left point at first
        if subRowTree < tree:
          # sqVert is the vertical side of the triangle between the Top and Left points on the square
          # sqHoriz
          sqVert = subRowIdx - idx
          sqHoriz = tree - subRowTree
          
          # Make sure that all points would be in the grid
          if     (subRowIdx + sqHoriz <= len(rows)-1 and
                subRowTree + sqVert <= len(rows)-1 and 
                idx + sqHoriz <= len(rows)-1 and
                tree + sqVert <= len(rows)-1):
          # Check for Right point

            if rows[idx + sqHoriz][tree + sqVert] != '#':
              continue
            # Check for lower point
            if rows [subRowIdx + sqHoriz][subRowTree + sqVert] == '#':
              # Found a square! Yayy!
              squares += 1
              # print("Square: Top: {},{} Left: {},{} Right: {},{} Lower: {},{} ".format(idx,tree,subRowIdx,subRowTree,
                              #  (idx + sqHoriz),(tree + sqVert), (subRowIdx + sqHoriz),(subRowTree + sqVert)) )

print("Part 2 : ",squares)
