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
      for arg in args:
         print(arg)
      self.data = args
      self.name = args[0]
      self.left = args[1]
      self.right = args[2]
      self.xcoord = args[3]
      self.ycoord = args[4]
      self.definition = args[5]
      for arg in args:
        print(arg)


def getChildren(parent: Node):
   children = []
   if parent.left is not None:
      children.append(parent.left)
      children.extend(getChildren(nodes[parent.left]))
   if parent.right is not None:
      children.append(parent.right)
      children.extend(getChildren(nodes[parent.right]))
      
   return children
# inFile = './2026/07/testinput.txt'
inFile = './07/input.txt'

nodes = defaultdict(Node)

    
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
        nodes[match.group(1)] = Node(match.group(1),match.group(6),match.group(7),None,None,"between")
    if match.group(2).strip() == "":
        nodes[match.group(1)] = Node(match.group(1),match.group(14),None,int(match.group(8)),int(match.group(11)),"from")
    # break

# for node in nodes:
#   # print("{} {}".format(node.name,node.definition))
#   print(type(nodes[node]))
  # print(node)
      
importantNodes = defaultdict(Node)

importantNodes["SHOVEL"] = nodes["SHOVEL"]
tree = getChildren(nodes["SHOVEL"])
print(tree)
print(len(tree))