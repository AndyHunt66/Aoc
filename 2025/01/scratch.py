currPos = 0
distance = -785
zeroes2 = 0

newPos = (currPos + distance) % 100
zeroes2 += abs(distance) // 100 

print(newPos, " ", zeroes2)