class Node:
    def __init__(self,data):
        self.data = data
        self.ref = None

class Links:
    def __init__(self):
        self.head = None

    def insertNewNode(self,data):
        newNode = Node(data)
        #add at end of the link
        traverse = self.head
        while traverse.ref: traverse = traverse.ref
        traverse.ref = newNode

    def readAll(self):
        traverser = self.head
        