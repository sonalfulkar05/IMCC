import threading
import time
class order:
    def __init__(self,o_id,p_name,qty):
        self.available = 100
        if not o_id.isdigit():
            raise ValueError("Invalid ID")
        if qty <= 0:
            raise ValueError("Quantity cannot be zero or less than zero")
        if qty > self.available:
            raise ValueError("Quantity is greater than the avialable stock")
        self.o_id = o_id
        self.p_name = p_name
        self.qty = qty
        
        
    def place_order(self):
        print("\nPlacing order...")
        print("Product ID:",self.o_id)
        print("Product name:",self.p_name)
        print("Quantity:",self.qty)
        print("Order placed!")
    def update_stock(self):
        print("\nUpdating stock...")
        print("Updated available stock : ",(self.available - self.qty))
        print("Stock updated!")
    def display_orders(self):
        print("\nYour order :-")
        print("Product ID:",self.o_id)
        print("Product name:",self.p_name)
        print("Quantity:",self.qty)
        
try:
    ids =(input("Enter product id:"))
    name = input("Enter product name:")
    qty = int(input("enter the quantity:"))
    
    o = order(ids,name,qty)
    o.display_orders()
    t1 = threading.Thread(target = o.place_order())
    t2 = threading.Thread(target = o.update_stock())

    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    
except ValueError as e:
    print(e)
    

