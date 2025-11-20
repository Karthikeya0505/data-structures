class Queue:
    def __init__(self,k):
        self.k = k
        self.queue = [None]*self.k
        self.head = self.tail = -1

    def enqueue(self,x):
        if self.tail == self.k-1:
            print('Queue is full')
        elif self.head == -1:
            self.head = 0
            self.tail = 0
            self.queue[self.tail] = x
        else:
            self.tail+=1
            self.queue[self.tail] = x

    def dequeue(self):
        if self.head == -1:
            print('Queue is empty')
        elif self.head == self.tail:
            temp = self.queue[self.head]
            self.head = -1
            self.tail = -1
            print(temp)
        else:
            temp = self.queue[self.head]
            self.head+=1
            print(temp)
        
    def printQueue(self):
        if self.head == -1:
            print('Queue is empty')
        else:
            for i in range(self.head,self.tail+1):
                print(self.queue[i])
    
    def peek(self):
        print(self.queue[self.head])

q = Queue(4)
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.printQueue()
print('--------')
q.dequeue()
print('===')
q.printQueue()
print('-------')
q.dequeue()
print('===')
q.printQueue()
q.peek()

        
