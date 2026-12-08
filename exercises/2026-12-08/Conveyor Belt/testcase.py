NUM_CASES = 12
TIME_LIMIT = 5

BUTTONS = ["NOT", "RSHFT", "RCIRC", "LSHFT", "LCIRC"]


def show(belt, presses):
    return f'belt = "{belt}"\nbessy = ' + repr(presses).replace("'", '"')


def generate(case, rng):
    if case == 1:
        return show("011010", ["NOT", "RSHFT", "RSHFT", "LCIRC"])   # sample
    if case == 2:
        return show("10110", ["NOT"])                                # one press
    if case == 3:
        return show("1", ["LCIRC", "RCIRC", "NOT", "RSHFT", "NOT"])  # one box
    if case == 4:
        return show("1111", ["RSHFT", "RSHFT", "RSHFT", "RSHFT", "RSHFT"])  # pushed off
    if case == 5:
        return show("100000", ["LCIRC", "LCIRC", "RCIRC", "NOT"])
    if case <= 10:
        n = rng.randint(2, 12)
        presses = [rng.choice(BUTTONS) for _ in range(rng.randint(1, 10))]
    elif case == 11:
        n = 50
        presses = [rng.choice(BUTTONS) for _ in range(50)]
    else:
        n = 100
        presses = [rng.choice(BUTTONS) for _ in range(200)]
    belt = "".join(rng.choice("01") for _ in range(n))
    return show(belt, presses)
