from itertools import product

# inFile = './04/testinput.txt'
inFile = './04/input.txt'


f = open(inFile, 'r')
input = [ list(row) for row in  [ line.strip() for line in f.readlines()]]

def checkCode(x:list, barcode:list):
    checker = []
    while len(checker) < len(barcode):
       checker.extend(x)
    for i in range(len(barcode)):
       if barcode[i] == '?' or barcode[i] == checker[i]:
          pass
       else:
          return False
    return True

def checkCode2(x:list, barcode:list):
    checker = []
    while len(checker) < len(barcode):
       checker.extend(x)
    for i in range(len(barcode)):
       if barcode[i] == '?' or checker[i] == '?' or barcode[i] == checker[i]:
          pass
       else:
          return False
    return True

def findCode(x: list, barcode:list):
  for length in range(1, len(barcode)+1):
    for sequence in product(x, repeat=length):
        # print(sequence)
        if checkCode(sequence,barcode):
          return(len(sequence))


coulours = ['r','o','y','g','b','v']


# print(input[0])
# barcode = input[0]
cost = 0
for code in input:
  colInBarcode = []
  for y in coulours:
      if code.count(y) > 0:
          colInBarcode.append(y)
  # print(colInBarcode,code)
  if colInBarcode == []:
    cost += 1
  else:
    cost += int(findCode(colInBarcode,code))

print(cost)
# for p in permutations(colInBarcode):
#     print(p)
# print(length)
# print(findCode(colInBarcode,barcode))


#part 2
bigBar = []
for x in input:
  for y in x:
     bigBar.extend(y)
print(len(bigBar))
# print(bigBar)
for x in range(1,int(len(bigBar)/2)):
   matches = checkCode2(bigBar[:x],bigBar)
  #  matches =
   if matches:
      print(x)
      # print(x,bigBar[:x],bigBar[x:x*2])
  #  else:
      # print(bigBar[:x],bigBar[x:x*2])
# print(checkCode(bigBar[:4999],bigBar[5000:9999]))