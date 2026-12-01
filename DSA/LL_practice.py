# Linked List
# A supermarket maintains product information using a singly linked list. Each node contains Product ID, Product Name, Quantity, and Price.
# Requirements:
# 1.	Add a new product.
# 2.	Search for a product using Product ID.
# 3.	Update product quantity.
# 4.	Delete a product that is discontinued.
# 5.	Display all products.
# 6.	Find the product with the highest price.
# 7.	Display products whose quantity is below a specified limit.

class node:
    def __init__(self,P_id,p_name,qty,price):
        
        self.P_id = P_id
        self.p_name = p_name
        self.qty = qty
        self.price = price
        self.next = None

class LL:
    def __init__(self):
        self.head = None
    
    def insert(self,P_id,p_name,qty,price):
        newnode = node(P_id,p_name,qty,price)
        
        if self.head is None:
            self.head = newnode
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
            
        curr.next = newnode
        
    def search(self,P_id):
        curr = self.head
        # val = P_id
        found = False
        while curr:
            if curr.P_id == P_id:
                found = True
                return found
            curr = curr.next
            return
        
    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.P_id,temp.p_name,temp.qty,temp.price)
            temp = temp.next
    def discontinued(self,product):
        temp = self.head
        if self.head is None:
            print("no items")
            
        elif self.head.P_id == product:
            self.head = self.head.next
            return
        else:
            while temp.next:
                if temp.P_id == product:
                    temp= temp.next
                    return
                temp = temp.next  
                
    def high_price(self):
        temp = self.head.next
        index = self.head
        if self.head is None:
            print("empty ll")
            return
        else:
            while temp:
                if temp.price > index.price:
                    index = temp
                temp = temp.next
            print(index.P_id,index.P_id,index.price)
            
    def limit_display(self,limit):
        if self.head is None:
            print("empty")
            return
        else:
            temp = self.head
            while temp:
                if temp.qty < limit:
                    print(temp.P_id,temp.p_name)
                temp = temp.next
                
    def update(self,id,qty):
        if self.head is None:
            print("empty")
            return
        else:
            temp = self.head
            while temp:
                if temp.P_id == id:
                    temp.qty = qty
                    return
                temp = temp.next
                
l1 = LL()
l1.insert(101,"chip",3,50)
l1.insert(102,"icecream",4,100)
l1.insert(103,"icecream",2,100)
l1.insert(104,"icecream",5,1000)

# # print(l1.search(101))
# # l1.display()    
# # l1.discontinued(101)
# # l1.display()
# l1.high_price()
# # l1.display()
l1.limit_display(4)
l1.update(101,6)
l1.display()