def create_tuple(x: int, y: int, z: int):
    list = [x, y, z]
    a = min(list)
    b = max(list)
    c = sum(list)
    tuple = (a, b, c)
    return tuple




if __name__ == "__main__":
    print(create_tuple(5, 3, -1))
