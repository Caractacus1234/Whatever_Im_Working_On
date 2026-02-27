from math import sqrt

def hypotenuse(leg1: float, leg2: float):
    a2 = leg1 * leg1
    b2 = leg2 * leg2
    total = a2 + b2
    hypotenuse = sqrt(total)
    return hypotenuse


print(hypotenuse(3,4)) # 5.0
print(hypotenuse(5,12)) # 13.0
print(hypotenuse(1,1)) # 1.4142135623730951
