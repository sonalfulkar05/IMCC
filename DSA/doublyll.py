class node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None
        
class DLL:
    def __init__(self):
        self.head = None
        self.tail = None
        
    def isempty(self):
        return self.head is None
    
    def append(self,data):
        newnode = node(data)
        
        if self.isempty():
            self.head  = self.tail = newnode
        else:
            self.tail.next = newnode
            newnode.prev = self.tail
            self.tail = newnode
    def display(self):
        curr = self.head
        while curr:
            print(curr.data,end=" ")
            curr = curr.next       
    
    def deleteDLL(self,data):
        val = data
        if self.head.data == val:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
                
        curr = self.head
        while curr.next is not None:
            if curr.next.data == val:
                curr.next = curr.next.next 
                if curr.next:
                    curr.next.prev = curr
                return
            curr = curr.next
    def insert_at_pos(self,data,pos):
        newnode = node(data)    
        if pos == 1:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode
            return
        curr = self.head
        for i in range(pos - 1):
            curr = curr.next
            if curr.next is None:
                curr.next = newnode
                newnode.prev = curr
                self.tail = newnode
                return            
        newnode.next = curr.next
        curr.next = newnode
        newnode.prev = curr
        newnode.next.prev = newnode
        return
    def search(self,data):
        val = data
        curr = self.head
        found = False
        while curr:
            if curr.data == val:
                found = True
            curr = curr.next
        return found 
    def sort(self):
        if self.head is None:
            return
        curr = self.head
        while curr:
            index = curr.next
            while index:
                if curr.data > index.data:
                    curr.data, index.data = index.data, curr.data
                index = index.next
            curr = curr.next
        

         
        
d1 = DLL()
d1.append(1)
d1.append(2)
d1.append(3)
d1.append(4)
d1.display()   
print()
d1.deleteDLL(3)
d1.display()  
print()
d1.insert_at_pos(10,1)
d1.insert_at_pos(10,6)
d1.display()
print()
print(d1.search(5))
print()
d1.sort()
d1.display()