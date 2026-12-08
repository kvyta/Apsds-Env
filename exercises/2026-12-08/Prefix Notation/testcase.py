NUM_CASES = 12
TIME_LIMIT = 5

LIMIT = 10 ** 6


def apply(op, lv, rv):
    """Value of (lv op rv), or None if it breaks the rules in the description."""
    if op == "+":
        val = lv + rv
    elif op == "-":
        val = lv - rv
    elif op == "*":
        val = lv * rv
    elif op == "/":
        if rv == 0 or lv % rv != 0:
            return None
        val = lv // rv
    else:
        if rv < 0 or rv > 3 or abs(lv) > 100:
            return None
        val = lv ** rv
    return val if abs(val) <= LIMIT else None


def build(rng, size):
    """Random valid prefix expression with exactly `size` items (size must be odd).

    A prefix expression is valid when it reduces to one value if you read it from
    right to left with a stack. So we build it that way: write the items in reverse
    order while tracking the stack of values, then reverse the list at the end.
    No recursion, so it also works for big expressions.
    """
    out = []          # items, in reverse order
    vals = []         # the stack of values
    left = size       # items still to write
    while left > 0:
        k = len(vals)
        if left == k - 1:                                   # only operators can still fit
            kind = "op"
        else:
            kinds = []
            if left - 1 >= k:
                kinds.append(("push", 0.34))
            if left - 3 >= k:
                kinds.append(("pow", 0.08))                 # ^ base exponent
            if left - 5 >= k:
                kinds.append(("div", 0.08))                 # / * q d d
            if k >= 2:
                kinds.append(("op", 0.50))
            r = rng.random() * sum(w for _, w in kinds)
            for kind, w in kinds:
                r -= w
                if r < 0:
                    break
        if kind == "push":
            n = rng.randint(0, 20)
            out.append(n)
            vals.append(n)
            left -= 1
        elif kind == "pow":
            base, e = rng.randint(0, 20), rng.randint(0, 3)
            out.extend([e, base, "^"])
            vals.append(base ** e)
            left -= 3
        elif kind == "div":
            q, d = rng.randint(0, 20), rng.randint(1, 20)
            out.extend([d, d, q, "*", "/"])
            vals.append(q)
            left -= 5
        else:
            a, b = vals[-1], vals[-2]                       # left and right side
            ops = ["+", "-", "*", "/", "^"]
            rng.shuffle(ops)
            for op in ops:
                val = apply(op, a, b)
                if val is not None:                         # + or - always works
                    break
            out.append(op)
            vals.pop()
            vals.pop()
            vals.append(val)
            left -= 1
    out.reverse()
    return out


def generate(case, rng):
    if case == 1:
        tokens = ["+", "*", 3, 4, "/", 12, 2]               # sample (7 items)
    elif case <= 10:
        tokens = build(rng, 7 + 2 * (case - 1))             # 9, 11, 13, ... 25 items
    elif case == 11:
        tokens = build(rng, 99)                             # about 100 items
    else:
        tokens = build(rng, 999)                            # about 1000 items
    return "expression = " + repr(tokens).replace("'", '"')
