# W7A19
def merge_sorted_arrays(arr1, arr2):
    if len(arr1) > 1 and arr1[0] > arr1[-1]:
        arr1 = arr1[::-1]
    if len(arr2) > 1 and arr2[0] > arr2[-1]:
        arr2 = arr2[::-1]
        
    merged = []
    i, j = 0, 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1
            
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])
    return merged


