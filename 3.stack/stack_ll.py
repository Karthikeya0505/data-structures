class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack_LL:
    def __init__(self):
        self.top = None

    def push(self,data):
        newnode = Node(data)
        newnode.next = self.top
        self.top = newnode
        #print(f'{data} is pushed')

    def pop(self):
        if not self.top:
            return 'Stack is empty'
        curr = self.top
        self.top = curr.next

    def peek(self):
        print(self.top.data)

    def traverse(self):
        curr = self.top
        while curr!=None:
            print(curr.data)
            curr = curr.next

s = Stack_LL()
s.push(1)
s.push(2)
s.push(3)
s.traverse()
print('----------')
s.pop()
s.traverse()
print('---------')
s.peek()