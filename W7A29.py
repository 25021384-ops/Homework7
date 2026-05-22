# W7A29
arr = list(map(int, input().split()))
if not arr:
    print()
else:
    max_len = 1
    best_start = 0
    curr_len = 1
    curr_start = 0
    
    for i in range(1, len(arr)):
        if arr[i] > arr[i-1]:
            curr_len += 1
            if curr_len > max_len:
                max_len = curr_len
                best_start = curr_start
        else:
            curr_len = 1
            curr_start = i
            
    print(*(arr[best_start : best_start + max_len]))


