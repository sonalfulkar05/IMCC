import threading
import time

orders = 0 
lock = threading.Lock()

def verify_order():
    global orders
    print("verifying orders")
    time.sleep(3)
    lock.acquire()
    orders += 1
    lock.release()