#circular queue implementation
class node:
    def __init__(self,data):
        self.data=data
        self.next=None

class circularqueue:
    def __init__(self):
        self.front=None
        self.rear=None
        
    def isempty(self):
        return self.front is None
    
    def enqueue(self,data):
        newnode=node(data)
        if self.isempty():
            self.front=self.rear=newnode
            newnode.next=self.front
        else:
            self.rear.next=newnode
            self.rear=newnode
            self.rear.next=self.front
            
    def dequeue(self):
        if self.isempty():
            print("Queue is empty")
            return
        elif self.front==self.rear:
            temp=self.front
            self.front=self.rear=None
            del temp
        else:
            temp=self.front
            self.front=self.front.next
            self.rear.next=self.front
            del temp
            
    def display(self):
        if self.isempty():
            print("Queue is empty")
            return
        curr=self.front
        while True:
            print(curr.data,end=" ")
            curr=curr.next
            if curr==self.front:
                break
            
