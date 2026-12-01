# class node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None

# class queue:
#     def __init__( self ,front,rear):
#         self.front = None
#         self.rear = None
    
#     def isempty(self):
#         return self.front is None
    
#     def enqueue(node(sel)f,data):
#         newnode = node(data)
#         if self.isempty():
#             self.front = newnode
#             self.rear  = newnode
#         else:
#             self.rear.next = newnode
#             self.rear = newnode
            
#     def dequeue(self,data):
#         if self.isempty():
#             print("queue is underflow")
#         else:
#             curr = self.front
#             print("deleted item:",curr.data)
#             curr.front = curr.front.next
#             if self.front is None:
#                 self.rear = None
#             curr = None        
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class queue:
    def __init__(self):
        self.front = None
        self.rear = None
    def isempty(self):
        return self.front is None
    
    def enqueue(self,data):
        newnode = node(data)
        
        if self.isempty():
            self.front = newnode
            self.rear = newnode
        else:
            self.rear.next = newnode
            self.rear = newnode
    def dequeue(self):
        if self.isempty():
            print("queue is underflow")
        else:
            curr = self.front
            print("deleted item: ",curr.data)
            self.front = self.front.next
            
            if self.front is None:
                self.rear = None
            curr = None
    
    def display(self):
        if self.isempty():
            print("queue is empty")
        else:
            curr = self.front 
            while curr != None:
                print(curr.data,end = " ")
                curr = curr.next 
            print()
    def reverse(self):
        newstack = []
        curr = self.front
        
        while curr != None:
            newstack.append(curr.data)
            curr = curr.next
        self.front = None
        self.rear = None
        while len(newstack) > 0:
            self.enqueue(newstack.pop())     


q1 = queue()
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)
q1.enqueue(40)
q1.enqueue(50)

print("Original Queue:")
q1.display()

# Dequeue
q1.dequeue()

print("After Dequeue:")
q1.display()

# Reverse Queue
q1.reverse()

print("Reversed Queue:")
q1.display()

# Create Second Queue
q2 = queue()

q2.enqueue(100)
q2.enqueue(200)
q2.enqueue(300)

# Merge Queues
# q1.merge(q2)

print("Merged Queue:")
q1.display()

# Check Identical Queues
q3 = queue()

q3.enqueue(50)
q3.enqueue(40)
q3.enqueue(30)
q3.enqueue(20)

# q1.identical(q3)
