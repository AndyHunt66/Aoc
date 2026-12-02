# inFile = './testInput.txt'
inFile = './input.txt'

f = open(inFile, 'r')
inputValues = [line.strip() for line in f.readlines()]

d = dict()
for ID in inputValues:
    if ID in d:
        continue
    d[ID] = inputValues.count(ID)

for count in sorted(d, key=d.get, reverse=True)[0:3]:
    print(count, d[count])

answer = int(sorted(d, key=d.get, reverse=True)[0]) * int(sorted(d, key=d.get, reverse=True)[1]) * int(sorted(d, key=d.get, reverse=True)[2])

answer2 = int(sorted(d, key=d.get, reverse=True)[-1]) * int(sorted(d, key=d.get, reverse=True)[-2]) * int(sorted(d, key=d.get, reverse=True)[-3])

print(answer)
print(answer2)