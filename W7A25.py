import re

# W7A25
def largest_number_k_digits(num_str: str, k: int) -> str:
    stack = []
    drop_count = len(num_str) - k
    
    for digit in num_str:
        while drop_count > 0 and stack and stack[-1] < digit:
            stack.pop()
            drop_count -= 1
        stack.append(digit)
        
    return "".join(stack[:k])


