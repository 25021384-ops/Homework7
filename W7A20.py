# W7A20
nums = list(map(int, input().split()))
k = int(input())
total = sum(x for x in nums if len(str(x)) == k)
print(total)


