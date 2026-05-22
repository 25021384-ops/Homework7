# W7A24
words = input().split()
res = []
for w in words:
    if not res or res[-1] != w:
        res.append(w)
print(" ".join(res))