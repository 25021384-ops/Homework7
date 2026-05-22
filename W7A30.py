import bisect
# W7A30
arr = list(map(int, input().split()))
if not arr:
    print()
else:
    sub = []
    sub_idx = []
    parent = [-1] * len(arr)
    
    for i, x in enumerate(arr):
        idx = bisect.bisect_left(sub, x)
        if idx == len(sub):
            sub.append(x)
            sub_idx.append(i)
        else:
            sub[idx] = x
            sub_idx[idx] = i
            
        if idx > 0:
            parent[i] = sub_idx[idx - 1]
            
    curr = sub_idx[-1]
    res = []
    while curr != -1:
        res.append(arr[curr])
        curr = parent[curr]
        
    print(*(res[::-1]))