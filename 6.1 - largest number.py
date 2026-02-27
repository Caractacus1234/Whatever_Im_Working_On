def largest(file)
    with open(file) as new_file:
        list = new_file.read()
        largest = 0
        for line in list:
            if line > largest:
                largest = line
    

    return largest

print(largest("numbers.txt"))