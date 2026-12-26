#merge sort

def merge(arr):
    if len(arr)<=1:
        return arr
    
    mid = len(arr)//2
    left = merge(arr[:mid])
    right = merge(arr[mid:])
    
    result = []
    i,j = 0,0
    
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
arr = [28,17,44,5,10,81,11]
print("Sorted array:",merge(arr))