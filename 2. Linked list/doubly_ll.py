class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLL:
    def __init__(self):
        self.head = None
    
    def insert_beg(self,data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
        else:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode
        
    def traverse(self):
        curr = self.head
        while curr!=None:
            print(curr.data,end='\n')
            curr = curr.next

d = DoublyLL()
d.insert_beg(3)
d.insert_beg(2)
d.insert_beg(1)
d.traverse()
        
