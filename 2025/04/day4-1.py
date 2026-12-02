inFile = '/Dump/data/source/AndyHunt66/Aoc/2025/04/testInput.txt'
# inFile = './input.txt'

f = open(inFile, 'r')
input = [list(lines.strip()) for lines in  f.readlines()]
whSize = 10
wh = []
# for line in input:
for line in input:
    for y in line:
        if y=='@':
            wh.append(1)
        else:
            wh.append(0)
        # innerLine = [int(x) for x in list(line.strip())]
    # inputs.append(innerLine)

adjs = [1,-1,whSize, -whSize, whSize+1, whSize-1, -whSize+1, -whSize-1]
total=0
for index in range(len(wh)):
    if wh[index]:
        surr = 0
        for adj in adjs:
            if 0<= (index + adj) and ((index + adj) < len(wh)) :
                if wh[index+adj]:
                    surr+=1
        if surr < 4:
            total+=1
        print(index, " ", surr<4)

# for index in range(wh):
#     surr = 0
#     if (index-1>0) and wh[index-1]:
#         surr+=1
#     if (index+1<len(wh)) and wh[index-1]:
#         surr+=1
    
# print(wh)

print(total)

