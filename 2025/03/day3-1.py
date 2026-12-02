# inFile = './testInput.txt'
inFile = './input.txt'

f = open(inFile, 'r')
inputs = []
for line in  f.readlines():
    innerLine = [int(x) for x in list(line.strip())]
    inputs.append(innerLine)

total = 0
# print(inputs)
for line in inputs:
    max=0
    for index, x in enumerate(line):
        for y in range(index+1,len(line)):
            if (x*10)+ line[y] > max:
                max = (x*10)+ line[y]
    print(max)
    total+=max

print(total)

