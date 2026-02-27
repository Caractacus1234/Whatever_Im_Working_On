def factorials(n: int):
    factorial_dictionary = {}
    index = 1
    while index <= n:
        factorial_index = 1
        factorial = 1
        while factorial_index <= index:
            factorial *= factorial_index
            factorial_index += 1
        factorial_dictionary[index] = factorial
        index += 1
    return factorial_dictionary



k = factorials(7)
print(k[1])
print(k[3])
print(k[7])