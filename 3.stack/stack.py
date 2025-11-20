class Stack:
    def __init__(self):
        self.items = []

    def push(self,data):
        self.items.append(data)
    
    def pop(self):
        return self.items.pop()

    def size(self):
        return len(self.items)
    
    def peek(self):
        return self.items[-1]
    
    def isEmpty(self):
        return len(self.items)==0
    

my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
print(my_stack.size())
print(my_stack.pop())
print(my_stack.peek())
print(my_stack.isEmpty())
    