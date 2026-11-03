NUM_CASES = 10
TIME_LIMIT = 5


def generate(case, rng):
    fixed = {
        1: (7, 10, 4, 8),      # sample: partial overlap
        2: (1, 3, 5, 9),       # no overlap
        3: (2, 6, 6, 10),      # touching at one point
        4: (0, 100, 20, 30),   # one coat inside the other
        5: (15, 40, 15, 40),   # identical coats
    }
    if case in fixed:
        a, b, c, d = fixed[case]
    else:
        a, b = sorted(rng.sample(range(0, 101), 2))
        c, d = sorted(rng.sample(range(0, 101), 2))
        if case % 2 == 0:
            a, b, c, d = c, d, a, b          # sometimes Bessie goes first
    return f"a = {a}\nb = {b}\nc = {c}\nd = {d}"
