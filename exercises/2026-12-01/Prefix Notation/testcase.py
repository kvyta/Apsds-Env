NUM_CASES = 10
TIME_LIMIT = 5

OPS = ["+", "-", "*", "/", "^"]


def build(rng, depth):
    """Return (prefix_tokens, value) for a random expression, or None if invalid."""
    if depth == 0 or rng.random() < 0.25:
        n = rng.randint(0, 20)
        return [n], n
    op = rng.choice(OPS)
    left = build(rng, depth - 1)
    if op == "^":
        e = rng.randint(0, 3)
        right = ([e], e)
    else:
        right = build(rng, depth - 1)
    if left is None or right is None:
        return None
    lv, rv = left[1], right[1]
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
    if abs(val) > 10 ** 6:
        return None
    return [op] + left[0] + right[0], val


def generate(case, rng):
    fixed = {
        1: ["+", "*", 3, 4, "/", 12, 2],    # sample
        2: [7],                              # just a number
        3: ["-", 10, 3],                     # order matters for -
        4: ["/", 20, 4],                     # order matters for /
        5: ["^", 2, 5],                      # power
        6: ["-", "^", 2, 3, "*", 3, "-", 9, 4],
    }
    if case in fixed:
        tokens = fixed[case]
    else:
        depth = 2 if case <= 7 else 3 if case <= 9 else 4
        while True:
            res = build(rng, depth)
            if res is not None and 3 <= len(res[0]) <= 25:
                tokens = res[0]
                break
    return "expression = " + repr(tokens).replace("'", '"')
