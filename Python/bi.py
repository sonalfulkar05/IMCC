#left shift
print(7<<3)
#right shift
print(7>>1)
#not
n=10
print(~n) #-(n+1) always counted in 2's complement

#XOR\

#GET
n= 26
pos = 2
bitmask = 1<< pos
if n & bitmask:
    print(True)
else:
    print(False)

#SET
n= 26
pos = 2
bitmask = 1<< pos
if n | bitmask:
    print(True)
else:
    print(False)

    
print(15<<1) #n*2
print(15>>1) # n//2