# inFile = './2026/02/testinput4.txt'
inFile = './input.txt'
from enum import IntEnum


class Colour(IntEnum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

class Part2SortColour(IntEnum):
    r = 0
    v = 1
    b = 2
    g = 3
    y = 4
    o = 5
    
def addColours(x,y):
     return ((5 - Colour[x].value + Colour[y].value  ) % 6 ) +1

f = open(inFile, 'r')
inputValues =  list(f.readline())

#     r o y g b v 
# r   6 1 2 3 4 5
# o   5 6 1 2 3 4
# y   4 5 6 1 2 3
# g   3 4 5 6 1 2
# b   2 3 4 5 6 1
# v   1 2 3 4 5 6

# r = 0
# o = 1
# y = 2
# g = 3
# b = 4
# v = 5

# C1 + C2 = ((5 - C1 + C2) mod 6 ) + 1
# r    o  =   ((5 - 0 + 1) mod 6 ) + 1 = 4+1 = 5

distance = 0
current = 'r'

# Part 1
for move in inputValues:
    distance += addColours(current, move)
    current = move
    # print(current, "  ", move, " ", distance)
print("Part 1 : ",distance)

#Part 2
inputValues = sorted(inputValues, key=lambda x:Part2SortColour[x])
# print(inputValues)
distance = 0
current = 'r'

for move in inputValues:
    distance += addColours(current, move)
    current = move
    # print(current, "  ", move, " ", distance)
print("Part 2 : ",distance)
