import re
from collections import defaultdict

class Node:
  def __init__(self, *args):
    if len(args) == 1:
      self.data = args
      self.name = args[0]
      self.left = None
      self.right = None
      self.xcoord = None
      self.ycoord = None
      self.definition = None
    else:
      # for arg in args:
      #    print(arg)
      self.data = args
      self.name = args[0]
      self.left = args[1]
      self.right = args[2]
      self.xcoord = args[3]
      self.ycoord = args[4]
      self.definition = args[5]
      # for arg in args:
      #   print(arg)


def getChildren(parent: Node):
   children = []
   if parent.left is not None:
      children.append(parent.left)
      children.extend(getChildren(nodes[parent.left]))
   if parent.right is not None:
      children.append(parent.right)
      children.extend(getChildren(nodes[parent.right]))
      
   return children

def parseTree(target: list):

  todo = 1
  done = 0
  while todo != 0:
    done = 0
    todo = 0
    for node in target:
        if nodes[node].definition == "at":
          done += 1
          continue
        if nodes[node].definition == "from":
          if nodes[nodes[node].left].definition == "at":
            nodes[node].xcoord = int(nodes[nodes[node].left].xcoord) + int(nodes[node].xcoord)
            nodes[node].ycoord = int(nodes[nodes[node].left].ycoord) + int(nodes[node].ycoord)
            nodes[node].definition = "at"
            done += 1
          else:
            todo += 1
        if nodes[node].definition == "between":
          if nodes[nodes[node].left].definition == "at" \
          and nodes[nodes[node].right].definition == "at":
            nodes[node].xcoord = int((int(nodes[nodes[node].left].xcoord) + int(nodes[nodes[node].right].xcoord))/2)
            nodes[node].ycoord = int((int(nodes[nodes[node].left].ycoord) + int(nodes[nodes[node].right].ycoord))/2)
            done += 1
            nodes[node].definition = "at"
          else:
            todo += 1
    print("Todo {}".format(todo))
    print("Done {}".format(done))
   
inFile = './2026/07/testinput.txt'
inFile = './2026/07/input.txt'

nodes = defaultdict(Node)

xParents = None
    
f = open(inFile, 'r')
rows = [inputValues for inputValues in [line.strip() for line in f.readlines()]]


# row = "WBWJ is -48,+108 from KGGQTP"
# match = re.search(r"(\w+) is (at |between |)((\d+),(\d+)|(\w+) and (\w+)|((\+|-)(\d+)),((\+|-)(\d+)) from (\w+))", row)
# (1) = Node name
# (2) = "at","between",""
# (3) = rest of line: "19721,17437","JG and MGWTS","-101,+108 from QDKKFT"
# (4) = at: x-coord "19721" else None
# (5) = at: y-coord "17437" else None
# (6) = between: child1 "JG" else None
# (7) = between: child2 "MGWTS" else None
# (8) = "": signed xDiff "-101" else None
# (9) = "": sign of xDiff "-" else None
# (10) = "": unsigned xDiff "101" else None
# (11) = "": signed yDiff "+108" else None
# (12) = "": sign of yDiff "+" else None
# (13) = "": unsigned yDiff "108" else None
# (14) = "": diff target "KGGQTP" else None

# print(match.group(14))


for row in rows:
    match = re.search(r"(\w+) is (at |between |)((\d+),(\d+)|(\w+) and (\w+)|((\+|-)(\d+)),((\+|-)(\d+)) from (\w+))", row)
    if match.group(2).strip() == "at":
        nodes[match.group(1)] = Node(match.group(1),None,None,match.group(4),match.group(5),"at")
    if match.group(2).strip() == "between":
        if match.group(6) == "X" or match.group(7) == "X":
           xParents = Node(match.group(1),match.group(6),match.group(7),None,None,"between")
        else:
          nodes[match.group(1)] = Node(match.group(1),match.group(6),match.group(7),None,None,"between")
    if match.group(2).strip() == "":
        nodes[match.group(1)] = Node(match.group(1),match.group(14),None,int(match.group(8)),int(match.group(11)),"from")
    # break


#Part 1
tree = []
tree.append("SHOVEL")
tree.extend( getChildren(nodes["SHOVEL"]))
# print(tree)
print("Tree length: {}".format(len(tree)))
parseTree(tree)
print("Shovel is at {},{}".format(nodes["SHOVEL"].xcoord,nodes["SHOVEL"].ycoord))


# Part 2 - WIP
# for node in nodes:
#    if nodes[node].left == "X" \
#    or nodes[node].right == "X":
#       xParents = nodes[node]
#       break

# treeA = []
# treeB = []
# # In my input, the only line that has X in it is
# #  <nodename1> is between nodename2 and X
# # I don't know if it might be the other way around in other inputs 
# if xParents.left != "X":
#    treeA.append(xParents.left)
# else:
#    treeA.append(xParents.name)
# if xParents.right != "X":
#    treeB.append(xParents.right)
# else:
#    treeB.append(xParents.name)

# treeB.extend( getChildren(nodes[treeB[0]]))
# treeA.extend( getChildren(nodes[treeA[0]]))


# print("Tree A length: {}".format(len(treeA)))
# parseTree(treeA)
# print("{} is at {},{}".format(nodes[treeA[0]],nodes[nodes[treeA[0]]].xcoord,nodes[nodes[treeA[0]]].ycoord))

# print("Tree B length: {}".format(len(treeB)))
# parseTree(treeB)
# print("{} is at {},{}".format(nodes[treeB[0]],nodes[nodes[treeB[0]]].xcoord,nodes[nodes[treeB[0]]].ycoord))
# # print("X is at {},{}".format(nodes["X"].xcoord,nodes["X"].ycoord))
