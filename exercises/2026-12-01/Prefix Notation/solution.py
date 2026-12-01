stack = []
i = len(expression) - 1
while i >= 0:
    item = expression[i]
    if item == "+" or item == "-" or item == "*" or item == "/" or item == "^":
        left = stack.pop()
        right = stack.pop()
        if item == "+":
            stack.append(left + right)
        elif item == "-":
            stack.append(left - right)
        elif item == "*":
            stack.append(left * right)
        elif item == "/":
            stack.append(left // right)
        else:
            stack.append(left ** right)
    else:
        stack.append(item)
    i -= 1

print(stack[0])
