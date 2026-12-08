NUM_CASES = 14
TIME_LIMIT = 5

PRIMES = [p for p in range(2, 320) if all(p % d != 0 for d in range(2, p))]

FIXED = [
    (5, 13, 6),       # sample 1
    (11, 37, 2),      # sample 2
    (7, 17, 1),       # official ACSL test data
    (5, 23, 7),
    (11, 31, 1),
    (11, 19, 9),
    (17, 19, 9),
    (23, 7, 5),
    (2, 3, 6),
    (67, 37, 7),
    (19, 23, 9),      # answer is 0
    (50051, 2, 5),    # a is itself a 5-digit prime
]


def generate(case, rng):
    if case <= len(FIXED):
        a, b, k = FIXED[case - 1]
    else:
        a, b = rng.sample(PRIMES, 2)
        k = rng.randint(1, 9)
    return f"a = {a}\nb = {b}\nk = {k}"
