#singlely linked list implementation in python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:       
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def display(self):
        current_node = self.head
        while current_node:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
        print("None")
        
l1 = LinkedList()
l1.insert_at_end(1)
l1.display()