import bisect

# W7A28
n = int(input())
if n < 4:
    print()
else:
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(n**0.5) + 1):
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
                
    max_len = 0
    best_start = -1
    curr_len = 0
    curr_start = -1
    
    for i in range(2, n + 1):
        if not is_prime[i]:
            if curr_len == 0:
                curr_start = i
            curr_len += 1
            if curr_len > max_len:
                max_len = curr_len
                best_start = curr_start
        else:
            curr_len = 0
            
    if max_len > 0:
        print(*(range(best_start, best_start + max_len)))
    else:
        print()


