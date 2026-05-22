# W7A22
n = int(input())
counts = {}
for _ in range(n):
    full_name = input().strip()
    if full_name:
        ten = full_name.split()[-1]
        counts[ten] = counts.get(ten, 0) + 1

if counts:
    max_count = max(counts.values())
    candidates = [ten for ten, count in counts.items() if count == max_count]
    candidates.sort()
    print(candidates[0])


