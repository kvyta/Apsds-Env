count = 0
x = 1                      # a to the power n
while x <= 99999:
    y = x                  # a to the power n, times b to the power m
    while y <= 99999:
        if y >= 10000:
            for d in str(y):
                if d == str(k):
                    count += 1
        y = y * b
    x = x * a
print(count)
