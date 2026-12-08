def pushButton(counter: int, button: list):
   match button[0]:
      case "multiply":
         return counter * button[1]      
      case "octal":
         return int(oct(counter)[2:])
      case "divide":
         if counter == 0:
            return 0
         else:
            return int(counter/button[1])
      case "transpose":
         listCounter = list(str(counter))
         for idx, i in enumerate(listCounter):
            if i == button[1]:
               listCounter[idx]=button[2]
         return int(''.join(listCounter))
      case "backspace":
         if counter < 10:
            return 0
         return int(''.join(list(str(counter))[:-1]))
      case "append":
         listCounter = list(str(counter))
         listCounter.append(button[1])
         returnvalue = ''.join(listCounter)
         return int(returnvalue)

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

print(buttons)

targets = {}
targets[0]= []
target = 1
for button in list(buttons.values()):
   print("{} {} {}".format(button[0],button[1],pushButton(123,button)))
   print("{} {} {}".format(button[0],button[1],pushButton(0,button)))
   
# exit()
target=1
# while True:
while target <= 5: 
   print(target)
   counter0=0
   for idx1, button1 in enumerate(buttons.values()):
      val1 = pushButton(counter0, button1)
      if val1 == target:
         targets[val1]= [button1]
         target += 1
         break
      else:
         for idx2, button2 in enumerate(buttons.values()):
            val2 = pushButton(val1,button2)
            if val2 == target:
               targets[val2]  = [button1,button2]
               target += 1
               break
            else:
               for idx3, button3 in enumerate(buttons.values()):
                  val3 = pushButton(val2,button3)
                  if val3 == target:
                     targets[val3]  = [button1,button2,button3]
                     target += 1
                     break
                  else:
                     # targets[target] = ["X"]
                     target += 1
                     # break
               
      # print(i)
   # break

for target in targets:
   print(target, targets[target])
