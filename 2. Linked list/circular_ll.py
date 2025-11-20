class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class CircularLL:
    def __init__(self):
        self.head = None

    def insert_beg(self,data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            newnode.next = self.head
        
        else:
            curr = self.head
            while curr.next!=self.head:
                curr = curr.next
            curr.next = newnode
            newnode.next = self.head
            self.head = newnode

    def append(self,data):
        newnode = Node(data)
        curr = self.head

        while curr.next!= self.head:
                curr = curr.next
        curr.next = newnode
        newnode.next = self.head

    def delete_beg(self):
        curr = self.head
        while curr.next != self.head:
            curr = curr.next  # Traverse to last node
        curr.next = self.head.next  # Point last node to 2nd node
        self.head = self.head.next

    def delete_end(self):
        curr = self.head
        while curr.next.next!=self.head:
            curr = curr.next
        curr.next = self.head

    def traverse(self):
        if self.head is None:
            return
        curr = self.head
        while True:
            print(curr.data)
            curr = curr.next
            if curr == self.head:
                break


c = CircularLL()
c.insert_beg(3)
c.insert_beg(2)
c.insert_beg(1)
c.traverse()
print('-------')
c.append(4)
c.traverse()
print('----------')
c.delete_beg()
c.traverse()
print('--------')
c.delete_end()
c.traverse()