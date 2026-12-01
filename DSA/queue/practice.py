class node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
class CQ:
    def __init__(self):
        self.front = None
        self.rear = None
    
    def isempty(self):
        return self.front is None
    
    def enqueue(self,data):
        newnode = node(data)
        if self.isempty():
            self.front = self.rear = newnode
            newnode.next = self.front
            return
        else:
            self.rear.next = newnode
            self.rear = newnode
            self.rear.next = self.front
            return
    
    def dequeue(self):
        if self.isempty():
            print("queue is empty")
            return
        elif self.front == self.rear:
            temp = self.front
            self.front = self.rear = None
            del temp
        else:
            temp = self.front
            self.front = self.front.next
            self.rear.next = self.front
            del temp
    
    def display(self):
        if self.isempty():
            print("queue is empty")
            return
        else:
            curr = self.front
            while curr:
                print(curr.data,end = " ")
                curr = curr.next
                if curr == self.front:
                    break
                
c1 = CQ()
c1.enqueue(1)
# c1.enqueue(2)
# c1.enqueue(3)
# c1.enqueue(4)
# c1.enqueue(5)
c1.display()
print()
c1.dequeue()
c1.display()