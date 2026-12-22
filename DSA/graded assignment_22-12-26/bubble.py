# 3. Write a program to accept array elements from user and perform following
# operations
# a. Create Bubble_Sort Function to sort given array
# b. Create Binary_Search Function to search any elements in the data set

def bubble(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
        
    return arr 

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1



n = int(input("the lenght of the array: "))
arr = []
for i in range(n):
    user = int(input("enter the array elements: "))
    arr.append(user)
    
print("Bubble sort: ",bubble(arr))
k = int(input("Enter the element to search: "))
result = binary_search(arr,k)
if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)
 