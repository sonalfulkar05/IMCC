#find if a no is even or odd with using binary oparator
n = 26
if n & 1:
    print("Odd")
else:
    print("Even")


#find out if two number are equal or not using binary operator
a = 10
b = 20
if not (a ^ b):
    print("Equal")  
else:
    print("Not Equal")

#if a number is power of 2 or not using binary operator
n = 4
if not (n & (n - 1)):
    print("Power of 2")
else:
    print("Not Power of 2")