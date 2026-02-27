def times_ten(start_index: int, end_index: int):
    times_ten_dict = {}
    index = start_index
    while index <= end_index:
        times_ten_dict[index] = index * 10
        index += 1
    return times_ten_dict

d = times_ten(3, 8)
print(d)