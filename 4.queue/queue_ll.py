class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self,data):
        newnode = Node(data)
        if self.front is None and self.rear is None:
            self.front = newnode
            self.rear = newnode
        else:
            self.rear.next = newnode
            self.rear = newnode

    def dequeue(self):
        if self.front is None:
            print('Queue is empty')
        else:
            curr = self.front
            self.front = curr.next

    def peek(self):
        if self.front is None and self.rear is None:
            print('Queue is empty')
        else:
            print(self.front.data)

    def display(self):
        curr = self.front
        while curr!=None:
            print(curr.data,end='\n')
            curr = curr.next
    
q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.display()
print('-------')
q.dequeue()
q.display()
q.peek()