from collections import Counter

# W7A16
def min_deletions_to_beautiful(arr):
    counts = Counter(arr)
    y = 0
    for x, c in counts.items():
        if c >= x:
            y += c - x
        else:
            y += c
    return y

