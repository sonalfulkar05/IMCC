class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
class LL:
    def __init__(self):
        self.head = None
    def insert(self,new_node):
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last=last.next 
        last.next = new_node
    def display(self):
        temp = self.head
        while temp:
            print(temp.data,end = " ")
            temp=temp.next 
    def count(self):
        count = 0 
        temp = self.head
        while temp:
            count += 1
            temp = temp.next 
        return count
    def del_node(self,target):
        if self.head is None:
            return
        if self.head.data == target:
            self.head = self.head.next 
            return
        curr = self.head
        while curr.next:
            if curr.next.data == target:
                curr.next = curr.next.next 
            curr = curr.next 
    def insert_at_pos(self,data,pos):
        new_node=Node(data)
        curr = self.head

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return
        # curr = self.head
        for i in range(1,pos - 1):
            curr = curr.next 
            if curr.next is None:
                curr.next = new_node
                return
        new_node.next = curr.next 
        curr.next = new_node
    
    def sort(self):
        if self.head is None:
            return
        current = self.head
        while current:
            index = current.next
            while index:
                if current.data > index.data:
                    current.data, index.data = index.data, current.data
                index = index.next
            current = current.next   
    def reverse(self):
        prev = None
        current = self.head

        while current != None:
            nextnode = current.next
            current.next = prev
            prev = current
            current = nextnode

        self.head = prev
    
list = LL()
list.insert(Node(10))
list.insert(Node(20))
list.insert(Node(70))
list.insert(Node(30))
list.insert(Node(40))
list.insert(Node(50))
list.display()
print(list.count())
list.insert_at_pos(30,7)
list.display()
list.del_node(10)
print()
list.display()
# list.sort()
print()
list.display()
print()
list.reverse()
list.display()