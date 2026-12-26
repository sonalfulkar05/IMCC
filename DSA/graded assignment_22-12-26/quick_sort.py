#write a program to accept array elements from user and write a quick sorrt function to sort the array elements

def quick_sort(arr,low,high):
    if low < high:
        pivot = partition(arr,low,high)
        quick_sort(arr,low,pivot-1)
        quick_sort(arr,pivot+1,high)

def partition(arr,low,high):
    p = arr[low]
    i = low + 1
    j = high
    
    while True:
        while i <= j and arr[i] <= p:
            i+=1
        while i <=j and arr[j] >= p:
            j -= 1
        if i < j:
            arr[i],arr[j] = arr[j],arr[i]
        else:
            break
    arr[low],arr[j] = arr[j],arr[low]
    return j

n = int(input("the lenght of the array: "))
arr = []
for i in range(n):
    user = int(input("enter the array elements: "))
    arr.append(user)

quick_sort(arr,0,len(arr)-1)
print("sorted array: ",arr)