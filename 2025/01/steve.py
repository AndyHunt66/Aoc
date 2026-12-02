# inFile = './testInput.txt'
inFile = './input.txt'

f = open(inFile, 'r')
inputValues = [line.strip() for line in f.readlines()]

start = 50;
current = start;
part1 = 0;
part2 = 0;

for line in inputValues:
    sign =  1 if line[0] == 'R' else -1

    value = int(line[1:])

    p2mod = value % 100
    p2inc = value // 100

    if (sign > 0 and  current + p2mod >= 100):
        part2 += p2inc + 1
        
    elif (sign < 0 and current != 0 and current - p2mod <= 0):
        part2 += p2inc + 1
    else:
        part2 += p2inc
        current += (sign * value)
    if (current % 100 == 0):
        part1 += 1
    current = (current % 100)

print(f"1 {part1}")
print(f"2 {part2}")
