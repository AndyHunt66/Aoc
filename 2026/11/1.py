import re
from enum import Enum

inFile = './11/testinput.txt'
#inFile = './11/input.txt'

class Opcode(Enum):
    ADD = 0
    SUB = 1
    SUB_LT = 3
    SUB_MT = 4

def tick(acc: int, opCode: int, operand1: int,subOpCode=0,  operand2=0):
    match opCode:
        case Opcode.ADD:
            if subOpCode == Opcode.SUB_LT:
                if acc >= operand2:
                    return acc
            if subOpCode == Opcode.SUB_MT:
                if acc <= operand2:
                    return acc 
            return acc + operand1
        case Opcode.SUB: 
            if subOpCode == Opcode.SUB_LT:
                if acc >= operand2:
                    return acc
            if subOpCode == Opcode.SUB_MT:
                if acc <= operand2:
                    return acc 
            return operand1 - acc

def backtick(acc: int, opCode: int, operand1: int,subOpCode=0,  operand2=0):
    print(acc)
    if opCode == Opcode.ADD:
        if subOpCode == None:
            return acc - operand1
    if opCode == Opcode.SUB:
        if subOpCode == None:
            return acc + operand1
        if subOpCode == Opcode.SUB_LT:
          if operand1 - acc >= operand2:
            return acc
        if subOpCode == Opcode.SUB_MT:
          if acc <= operand2:
            return acc 
    return operand1 - acc


f = open(inFile, 'r')
rows = [line.strip() for line in f.readlines()]
print(rows[0])
instructions = [row.split(' ') for row in rows]
program = []

for instr in instructions:
  progLine = []
  if instr[3] == '+':
      progLine.append(Opcode.ADD)
  else:
      progLine.append(Opcode.SUB)
  if instr[2] == 'acc':
      progLine.append(int(instr[4]))
  else:
      progLine.append(int(instr[2]))
  if len(instr) > 5:
      if instr[7] == '<':
          progLine.append(Opcode.SUB_LT)
      else:
          progLine.append(Opcode.SUB_MT)
      progLine.append(int(instr[8]))
  else:
      progLine.append(None)
      progLine.append(None)
  program.append(progLine)
print(progLine)
acc = 2026
for line in program:
    acc = tick(acc,line[0],line[1],line[2],line[3])
print(acc)
# print(tick(200,Opcode.ADD,-5))
# print(tick(200,Opcode.SUB,250,None,None))
# print(tick(200,Opcode.ADD,-5,Opcode.SUB_MT,250))
# print(tick(200,Opcode.SUB,250,Opcode.SUB_LT, 1000))

# Part 2
# Run backwards ???
ranges =[]
acc = 3545
for line in program[::-1]:
  print(line)
  acc = backtick(acc,line[0],line[1],line[2],line[3])
  print(acc)