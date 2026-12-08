for press in bessy:
    if press == "NOT":
        new_belt = ""
        for box in belt:
            if box == "1":
                new_belt += "0"
            else:
                new_belt += "1"
        belt = new_belt
    elif press == "RSHFT":
        belt = "0" + belt[:-1]
    elif press == "LSHFT":
        belt = belt[1:] + "0"
    elif press == "RCIRC":
        belt = belt[-1] + belt[:-1]
    elif press == "LCIRC":
        belt = belt[1:] + belt[0]

    count = 0
    for box in belt:
        if box == "1":
            count += 1
    print(count)
