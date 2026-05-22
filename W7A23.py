# W7A23
import re
s = input()
words = re.findall(r'[a-zA-Z]+', s)
count = sum(1 for w in words if len(w) >= 2 and w[0].isupper() and w[1:].islower())
print(count)


