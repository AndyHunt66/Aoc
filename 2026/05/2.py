from datetime import datetime

def pushButton(counter: int, button: list):
   match button[0]:
      case "multiply":
         returnValue = counter * button[1]      
      case "octal":
         returnValue = int(oct(counter)[2:])
      case "divide":
         if counter == 0:
            return 0
         else:
            returnValue = int(counter/button[1])
      case "transpose":
         listCounter = list(str(counter))
         for idx, i in enumerate(listCounter):
            if i == button[1]:
               listCounter[idx]=button[2]
         returnValue = int(''.join(listCounter))
      case "backspace":
         if counter < 10:
            return 0
         returnValue = int(''.join(list(str(counter))[:-1]))
      case "append":
         listCounter = list(str(counter))
         listCounter.append(button[1])
         returnvalue = ''.join(listCounter)
         returnValue = int(returnvalue)
   if returnValue > 9999:
      return counter
   else:
      return returnValue
      

inFile = './2026/05/testinput.txt'
inFile = './05/input.txt'
    
f = open(inFile, 'r')
row = f.readline().strip()


buttons = {}
for idx, button in enumerate(row.split(' ')):
    if button[1] == '*':
       buttons[idx] = ["multiply",int(button[2])]
       continue
    if button[1] == 'o':
       buttons[idx] = ["octal",'']
       continue
    if button[1] == "/":
       buttons[idx] = ["divide",int(button[2])]
       continue
    if button[2] == '-':
       buttons[idx] = ["transpose",button[1],button[4]]
       continue
    if button[1] == 'b':
       buttons[idx] = ["backspace",'']
       continue
    buttons[idx] = ["append",button[1]]


## Tests
# print(buttons)
# for button in list(buttons.values()):
#    print("{} {} {}".format(button[0],button[1],pushButton(123,button)))
#    print("{} {} {}".format(button[0],button[1],pushButton(0,button)))

targets = {}
targets[0]= []

def goFetch(roundsLeft: int, runningTotal: int, tree: list):
   global counter
   global lastSuccessfulRound
   for button in buttons.values():
      thisTree = tree.copy()
      # thisTree.extend(tree)
      val = pushButton(runningTotal, button)
      counter += 1
      if val != runningTotal:  # don't log it if the button had no effect
         thisTree.append(button)
         if val not in targets:
            targets[val]= thisTree
            lastSuccessfulRound = numberOfRoundsToRun - roundsLeft + 1
            print(val, targets[val], " Round",lastSuccessfulRound)
      if roundsLeft > 1:
         goFetch(roundsLeft-1,val,thisTree)
   if counter % 10000 == 0:
      print("Counter: {}   Last Round that found a number: {}".format(counter,lastSuccessfulRound))

counter=0
lastSuccessfulRound = 0

numberOfRoundsToRun = 10
# 9 = 41160003

startTime = datetime.now()
goFetch(numberOfRoundsToRun,0,[])
answer = 0
for target in targets:
   # print(target, targets[target])
   answer += target

endTime = datetime.now()
print("# Rounds: {} Answer: {} Time: {} Counter {}".format(numberOfRoundsToRun,answer,endTime-startTime,counter))

# Timings
# Rounds: 1 Answer: 16 Time: 0:00:00.000133
# Rounds: 2 Answer: 560 Time: 0:00:00.000410
# Rounds: 3 Answer: 17925 Time: 0:00:00.004894
# Rounds: 4 Answer: 575482 Time: 0:00:00.019672
# Rounds: 5 Answer: 4340285 Time: 0:00:00.229678
# Rounds: 6 Answer: 15512076 Time: 0:00:00.778206
# Rounds: 7 Answer: 31499357 Time: 0:00:04.955712
# Rounds: 8 Answer: 39481076 Time: 0:00:42.907362
# Rounds: 9 Answer: 41160003 Time: 0:06:27.064719
# Indented lines 81-84
# Rounds: 9 Answer: 41160003 Time: 0:06:19.457750 Counter 435848049
# Changed to tree.copy()
# Rounds: 9 Answer: 41160003 Time: 0:06:03.980652 Counter 435848049

# for idx1, button1 in enumerate(buttons.values()):
#    counter0=0
#    val1 = pushButton(counter0, button1)
#    if val1 not in targets:
#       targets[val1]= [button1]
#    else:
#       for idx2, button2 in enumerate(buttons.values()):
#          val2 = pushButton(val1,button2)
#          if val2 not in targets:
#             targets[val2]  = [button1,button2]
#          else:
#             for idx3, button3 in enumerate(buttons.values()):
#                val3 = pushButton(val2,button3)
#                if val3 not in targets:
#                   targets[val3]  = [button1,button2,button3]

# answer = 0
# for target in targets:
#    print(target, targets[target])
#    answer += target

# print("Answer: {}".format(answer))