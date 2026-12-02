from collections import defaultdict

# inFile = './testInput.txt'
# inFile = './input.txt'
inFile = './StevesInput.txt'

f = open(inFile, 'r')
inputValues = [line.strip() for line in f.readlines()]

#Part 2
outFile = open("output.txt", "w", encoding="utf-8")
currPos = 50
zeroes2 = 0
for movement in inputValues:
    distance = int(movement[1:])
    if (movement[0] == "L"):
        distance = distance * (-1)

    newPos = distance + currPos

    if (newPos == 0):
        zeroes2 += 1
    if (newPos == 100):
        zeroes2 += 1
        newPos = 0
    elif (newPos > 99):
        newPos = ( currPos + distance) % 100
        zeroes2 += (currPos + distance) // 100
    elif (newPos < 0):
            newPos = (currPos + distance) % 100
            zeroes2 += abs(distance) // 100 
            if currPos != 0:
                 zeroes2 += 1
        
    currPos = newPos
    print(f"Moving {movement[0]} . turns {abs(distance)} CurrPos {currPos}  Zeroes: {zeroes2}")
    outFile.write(f"Moving {movement[0]} . turns {abs(distance)} CurrPos {currPos}  Zeroes: {zeroes2}\n")

print("Part 2: ", zeroes2)
outFile.close
