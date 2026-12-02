# Stack
# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.
# Requirements:
# 1.	Push a ticket ID whenever a ticket is booked.
# 2.	Display all booked ticket IDs.
# 3.	Cancel the most recently booked ticket.
# 4.	Display the cancelled ticket ID.
# 5.	Search for a particular ticket ID.
# 6.	Display the total number of booked tickets.
class node:
    def __init__(self,t_id):
        self.t_id = t_id
        self.next = None
        
class stack:
    def __init__(self):
        self.top = None
        
    def isempty(self):
        return self.top is None
    
    def push(self,t_id):
        newnode = node(t_id)
        
        newnode.next = self.top
        self.top = newnode
    def pop(self):
        if self.isempty():
            print("underflow")
            return
        print("poped item",self.top.t_id)
        self.top= self.top.next 
    def display(self):
        temp = self.top
        while temp:
            print(temp.t_id,end = " ")
            temp = temp.next
            
    def search(self,id):
        temp = self.top
        found = False
        while temp:
            if temp.t_id == id:
                print("id found",temp.t_id)   
                found = True
                return 
            
            temp = temp.next
        if found is False:
            print("id not found")
            
    def count(self):
        temp = self.top
        cnt = 0
        while temp:
            cnt += 1
            temp = temp.next
        return cnt
                 
s1 = stack()
s1.push(20)
s1.push(30)
s1.push(40)
s1.push(50)
s1.push(60)
s1.push(70)
s1.display()
s1.pop()
s1.search(00)
print(s1.count())
s1.display()