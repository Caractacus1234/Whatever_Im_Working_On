def largest(file):
    with open(file) as new_file:
        list = new_file.read().splitlines()
        largest = 0
        for line in list:
            line = int(line)
            if line > largest:
                largest = line
    

    return largest

print(largest("numbers.txt"))