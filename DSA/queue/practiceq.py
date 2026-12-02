# Queue
# Develop a Python program to manage patients in a hospital using a Priority Queue
# Requirements:
# 1.	Accept patient ID, patient name and priority
# 2.	Priority 1 represents Critical, 2 represents Serious and 3 represents Normal
# 3.	Patients with higher priority must be treated first
# Write following functions
# 1.	Add Patient (enqueue)
# 2.	Display the next patient to be treated. (display_next)
# 3.	Remove a patient from the queue after treatment. (dequeue)
# 4.	Display all waiting patients in priority order(display_all)

class node:
    def __init__(self, P_id, name, priority):
        self.P_id = P_id
        self.name = name
        self.priority = priority
        self.next = None


class Queue:
    def __init__(self):
        self.front = None

    def isempty(self):
        return self.front is None

    # 1. Add patient
    def enqueue(self, P_id, name, priority):
        newnode = node(P_id, name, priority)

        if self.isempty():
            self.front = newnode
            return

        if newnode.priority < self.front.priority:
            newnode.next = self.front
            self.front = newnode
            return

        temp = self.front

        while temp.next != None and temp.next.priority <= newnode.priority: 
            temp = temp.next

        newnode.next = temp.next
        temp.next = newnode

    # def enqueue(self,val,prio):
    #     newnode = node(val,prio)
    #     if self.isempty():
    #         self.front = newnode
    #         return
       
    #     if self.front.priority > newnode.prio:
    #         newnode.next = self.front
    #         self.front  = newnode
    #         return
    #     else:
    #         temp = self.front 
    #         while temp.next:
    #             if newnode.prio < temp.next.priority:
    #                 break
    #             temp = temp.next
    #         newnode.next = temp.next
    #         temp.next = newnode










    # 2. Display next patient
    def display_next(self):
        if self.isempty():
            print("Queue is empty")
            return

        print(self.front.P_id,
              self.front.name,
              self.front.priority)

    # 3. Remove patient after treatment
    def dequeue(self):
        if self.isempty():
            print("Queue is empty")
            return

        print("Patient treated:", self.front.name)
        self.front = self.front.next

    # 4. Display all waiting patients
    def display_all(self):
        if self.isempty():
            print("Queue is empty")
            return

        temp = self.front

        while temp:
            print(temp.P_id, temp.name, temp.priority)
            temp = temp.next


q1 = Queue()

q1.enqueue(101, "Rahul", 3)
q1.enqueue(102, "Priya", 1)
q1.enqueue(103, "Amit", 2)
q1.enqueue(104, "Neha", 1)
q1.enqueue(105, "Riya", 3)

print("All waiting patients:")
q1.display_all()

print("\nNext patient to be treated:")
q1.display_next()

print("\nRemoving treated patient:")
q1.dequeue()

print("\nRemaining patients:")
q1.display_all()


