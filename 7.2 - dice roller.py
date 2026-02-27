def roll(die: str):
    from random import choice
    A_sides = [3, 3, 3, 3, 3, 6]
    B_sides = [2, 2, 2, 5, 5, 5]
    C_sides = [1, 4, 4, 4, 4, 4]
    if die == "A":
        result = choice(A_sides)
    elif die == "B":
        result = choice(B_sides)
    elif die == "C":
        result = choice(C_sides)
    
    return result

def play(die1: str, die2: str, times: int):
    results = [0, 0, 0]
    index = 0
    while index < times:
        a = roll(die1)
        b = roll(die2)
        if a > b:
            results[0] += 1
            index += 1
        elif b > a:
            results[1] += 1
            index += 1
        else:
            results[2] += 1
            index += 1
    results_tuple = (results[0], results[1], results[2])
    return results_tuple


result = play("A", "C", 1000)
print(result)
result = play("B", "B", 1000)
print(result)