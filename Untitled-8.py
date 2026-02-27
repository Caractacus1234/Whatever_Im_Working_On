def remove_smallest(numbers: list):
    small = 1000
    for i in numbers:
        if i < small:
            small = i
    for i in numbers:
        if i == small:
            numbers.remove(i)
            




if __name__ == "__main__":
    numbers = [2, 4, 6, 1, 3, 5]
    remove_smallest(numbers)
    print(numbers)