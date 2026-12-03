s = open("input.txt").read().split("\n")
maxl = len(s)
coords = [(i, j) for i in range(maxl) for j in range(maxl) if s[i][j] == "#"]
coord_set = set(coords)
sum1, sum2 = 0, 0

for (i, j) in coords:
    for k in range(1, min(maxl - i, maxl - j)):
        sum1 += ((i + k, j) in coord_set) and ((i, j + k) in coord_set) and ((i + k, j + k) in coord_set)
        for l in range(1, maxl - k):
            sum2 += ((i + l, j + k) in coord_set) and ((i + k + l, j + k - l) in coord_set) and ((i + k, j - l) in coord_set)

print("Part 1:", sum1)
print("Part 2:", sum1 + sum2)
