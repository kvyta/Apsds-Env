first = b - a
second = d - c

overlap = min(b, d) - max(a, c)
if overlap < 0:
    overlap = 0

print(first + second - overlap)
