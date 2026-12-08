from math import sqrt
# inFile = './2026/08/testinput.txt'
inFile = './08/input.txt'
    
f = open(inFile, 'r')
rows = [inputValues for inputValues in [line.strip() for line in f.readlines()]]


# Seed: cdnbhrvq
# Password start: 1290
# Password length: 16

seed = list(rows[0][6:])
pwdStart  = int(rows[1][16:])
pwdLen  = int(rows[2][17:])

#### For part 2 
pwdStart += 100000000000000

maxLenNeeded = pwdLen+pwdStart
numNormalIterations = int((sqrt(1+(8*maxLenNeeded)-1)/2)) +1 # Adding 1, could have rounded up instead
print("num Normal iterations: {}".format(numNormalIterations))
#How long would the resulting line be after numNormalIterations?
normalLineLength = int(((numNormalIterations*numNormalIterations)+numNormalIterations)/2)+len(seed)
print("Normal Line length: {}".format(normalLineLength))
previousLineLength = int((((numNormalIterations-1)*(numNormalIterations-1))+numNormalIterations-1)/2)+len(seed)
print("Previouslinelen: {}".format(previousLineLength))


reducedMaxLineLength = int((sqrt(1+(8*numNormalIterations)-1)/2)) * 2 
print(reducedMaxLineLength)



# S(n) = n( n+1) / 2.
# 100000000000060 = (n^2 + n)/2
# (SQRT(1+(8*n))-1)/2
# 14142135 < n < 14142136
#
##### What this needs to do
# On Round(n)
#   Take the 1st line where len() >= 2n
#   from that line, take characters n->2n
#   flip the characters
#   those characters become charcaters ((n(n+1))/2) onwards
# 
# So, we only need to run n rounds where S(n)= 100000000000000 + pwdStart
# So we only need to run 14142136 rounds

n = 1

while len(seed) < (numNormalIterations)*2:
    
    seed.extend(seed[n-1:n-1+n][::-1])
    n += 1


print("Seed Length: {}, Length of Line: {}, N: {}".format(len(seed),reducedMaxLineLength,n))
# print(''.join(seed))
answer= seed[numNormalIterations-1:((numNormalIterations)*2)-1]
# print(''.join(answer), len(answer))
deltaPwdStart = previousLineLength-pwdStart
# print("Delta: {}".format(deltaPwdStart))
startOfPwd = normalLineLength-pwdStart
# print("Start of pwd: {}".format(startOfPwd))
answer = answer[deltaPwdStart:-1*(pwdLen)+deltaPwdStart:-1]
print("Answer: {}".format(''.join(answer)))