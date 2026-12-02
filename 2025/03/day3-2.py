inFile = './testInput.txt'
# inFile = './input.txt'

f = open(inFile, 'r')
inputs = []
for line in  f.readlines():
    innerLine = [int(x) for x in list(line.strip())]
    inputs.append(innerLine)
# print(inputs)
#  Take the largest number before the 11th last number in the row
#    - there's no point starting with any later number
#  Get the largest number to the right of it, before the 10th last number
targetLen = 12
total = 0
# print(inputs)
for line in inputs:
    # maxInLine=0
    curr=0
    currIndex = 0
    while currIndex < targetLen:

        biggest = max(line[currIndex:-13+len(str(curr))])
        # print(f"Biggest {biggest}")
        

        curr = (curr*10)+biggest
        # print(f"{line[currIndex:-13+x].index(biggest)+1}")
        currIndex = (line[currIndex:-13+len(str(curr))].index(biggest))+currIndex + 1
        # print(f"New index {currIndex}")
    
    total+=curr
    print(curr)
    # exit()

print(total)

