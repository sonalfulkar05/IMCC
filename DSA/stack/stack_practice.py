class node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
class stack:
    def __init__(self):
        self.head = None
    
    def isempty(self):
        return self.head is None
    
    def push(self,data):
        newnode = node(data)
        # if self.isempty:
        #     self.head = newnode
        #     return
        
        newnode.next = self.head
        self.head = newnode
        
    def pop(self):
        if self.isempty():
            print("stack is empty")
            return
        else:
 
            print("popped item: ",self.head.data)
            self.head = self.head.next
            
            
    def display(self):
        if self.isempty():
            print("stack is empty")
            
        curr = self.head
        while curr != None:
            print(curr.data,end = " ")
            curr = curr.next
    def reverse(self):  
        temp = self.head
        while temp:
            newnode =temp.data
            s2.push(newnode)
            temp = temp.next
s1= stack()
s2= stack()
s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)
s1.display()
print()
s1.pop()
s1.display()
print()
s1.reverse()
s2.display()