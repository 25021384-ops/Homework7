# W7A17
def find_majority_element(arr):
    if not arr:
        return
        
    candidate = None
    count = 0
    for num in arr:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
        
    if arr.count(candidate) > len(arr) // 2:
        print(candidate)

