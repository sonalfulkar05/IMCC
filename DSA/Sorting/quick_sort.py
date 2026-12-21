# #quick sort algorithm
# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     else:
#         pivot = arr[len(arr) // 2]
#         left = [x for x in arr if x < pivot]
#         middle = [x for x in arr if x == pivot]
#         right = [x for x in arr if x > pivot]
#         return quick_sort(left) + middle + quick_sort(right)
    
# print(quick_sort([3,6,8,10,1,2,1]))

# #OR

# def partition(arr, low, high):
#     pivot = arr[high]
#     i = low - 1
#     for j in range(low, high):
#         if arr[j] <= pivot:
#             i += 1
#             arr[i], arr[j] = arr[j], arr[i]
#     arr[i + 1], arr[high] = arr[high], arr[i + 1]
#     return i + 1
# def quick_sort(arr, low, high):
#     if low < high:
#         pi = partition(arr, low, high)
#         quick_sort(arr, low, pi - 1)
#         quick_sort(arr, pi + 1, high)
        
# print(quick_sort([3,6,8,10,1,2,1], 0, 6))



def quick_sort(arr, low, high):
    if low< high:
        pivot = partition(arr, low, high)
        quick_sort(arr, low, pivot-1)
        quick_sort(arr, pivot+1, high)
        
def partition(arr, low, high):
    p = arr[low]
    i = low + 1
    j = high
    
    while True:
        while i<= j and arr[i]<= p:
            i += 1
        while i<= j and arr[j]>= p:
            j-=1 
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
        else: 
            break
    arr[low], arr[j] = arr[j], arr[low]
    return j

arr = [50, 90, 80, 60, 70, 20]
quick_sort(arr, 0, len(arr)-1)
print(arr)