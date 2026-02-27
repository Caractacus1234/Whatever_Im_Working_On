def matrix_sum(file):
    total = 0
    with open(file) as new_file:
        for line in new_file:
            values = line.strip().split(",")
            for value in values:
                total += int(value)
    return total

def matrix_max(file):
    largest = 0
    with open(file) as new_file:
        for line in new_file:
            values = line.strip().split(",")
            for value in values:
                value = int(value)
                if value > largest:
                    largest = value
    return largest

def row_sums(file):
    sum_list = []
    with open(file) as new_file:
        for line in new_file:
            values = line.strip().split(",")
            line_total = 0
            for value in values:
                line_total += int(value)
            sum_list.append(line_total)
    return sum_list

print(matrix_sum("matrix.txt"))
print(matrix_max("matrix.txt"))
print(row_sums("matrix.txt"))