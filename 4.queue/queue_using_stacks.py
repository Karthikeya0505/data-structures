class Queue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def enqueue(self,x):
        self.in_stack.append(x)

    def dequeue(self):
        while self.in_stack:
            self.out_stack.append(self.in_stack.pop())

        self.out_stack.pop()

        while self.out_stack:
            self.in_stack.append(self.out_stack.pop())

    def peek(self):
        print(self.in_stack[-1])

q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print(q.in_stack)
print(q.out_stack)
print('--------')
q.dequeue()
print(q.in_stack)
print(q.out_stack)
q.enqueue(4)
print(q.in_stack)
q.dequeue()
print(q.in_stack)
print(q.out_stack)