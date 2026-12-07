#queue implementation using linked list
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class Queue:    
    def __init__(self):
        self.front= None
        self.rear= None

    def enqueue(self,data):
        new_node= Node(data)
        if self.rear is None:
            self.front= new_node
            self.rear= new_node
            return
        self.rear.next= new_node
        self.rear= new_node

    def dequeue(self):
        if self.front is None:
            return None
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return data

    def is_empty(self):
        return self.front is None

    def display(self):
        current_node= self.front
        while current_node:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
        print("None")
        
q1 = Queue()
q1.enqueue(1)
q1.enqueue(2)
q1.enqueue(3)
q1.dequeue()
q1.display()