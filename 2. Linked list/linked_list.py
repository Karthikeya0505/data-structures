class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_end(self,data):
        new_node = Node(data)
        if  not self.head:
            self.head = new_node
            return 
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def insert_beg(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_aft(self,key,data):
        newnode = Node(data)
        curr=self.head
        while curr.next!=None:
            if curr.data == key:
                break
            curr = curr.next
        
        newnode.next = curr.next
        curr.next = newnode

    def delete_beg(self):
        curr = self.head
        self.head = curr.next

    def delete_end(self):
        curr = self.head
        while curr.next.next!=None:
            curr = curr.next
        curr.next = None

    def search(self,key):
        curr = self.head
        flag = False
        while curr!=None:
            if curr.data == key:
                flag = True
            curr = curr.next
        if flag:
            print(f'{key} is found')
        else:
            print('not found')
        
    def traverse(self):
        curr = self.head
        while curr:
            print(curr.data,end=" ")
            curr = curr.next

    def length(self):
        curr = self.head
        count = 0
        while curr:
            count+=1
            curr = curr.next
        print(count)
l = LinkedList()
l.insert_end(10)
l.insert_beg(3)
l.insert_aft(3,20)
l.insert_aft(20,30)
l.traverse()
print()
l.delete_beg()
l.traverse()
print()
l.delete_end()
l.traverse()
print()
l.search(30)