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

# seed = list("abcde")
# pwdStart = 60
# pwdLen = 8

seed.insert(0,"0")

print(pwdStart, pwdLen)
print(type(seed))
n = 1
while len(seed) <= pwdStart + pwdLen:
    
    seed.extend(seed[n:n+n][::-1])
    n += 1
    print("N: {}, Length: {}".format(len(seed),pwdLen))

print(''.join(seed[pwdStart:pwdStart+pwdLen]))

# Part 2
# 100000000000000
# 100000000000060
#      1202632454
seed = list(rows[0][6:])
pwdStart  = int(rows[1][16:]) + 100000000000000
pwdLen  = int(rows[2][17:])
n = 1
while len(seed) <= pwdStart + pwdLen:
    
    seed.extend(seed[n:n+n][::-1])
    n += 1
    if n % 1000 == 0:
      print("N: {}, PWD Length: {}".format(n,len(seed)))
print(''.join(seed[pwdStart:pwdStart+pwdLen]))
