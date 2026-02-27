def add_student(dictionary, key):
    dictionary[key] = ""
    return dictionary

def print_student(dictionary, key):
    for item in dictionary:
        if key not in dictionary:
            print(f"{key}: no such person in the database")
            break
        elif dictionary[item] == "":
            print(f"{key}:")
            print(" no completed courses")
            break
        else:
            print(f"{key}:")
            total_courses = len(dictionary[key])
            print(f"{total_courses} completed courses:")
            average_list = []
            for value in dictionary[key]:
                name = value[0]
                grade = value[1]
                print(f" {name} {grade}")
                average_list.append(value[1])
            average =sum(average_list) / 2
            print(f"average grade {average}")
    return average

def add_course(dictionary, key, tuple):
    all_values = []
    for pair in dictionary[key]:
        for item in pair:
            all_values.append(item)
    if dictionary[key] == "":
        dictionary[key] = []
        dictionary[key].append(tuple)
    
    elif tuple[1] == 0:
        return dictionary
    
    elif tuple[0] not in all_values:
        dictionary[key].append(tuple)

    elif tuple[0] in all_values:
        for dict_tuple in dictionary[key]:
            if tuple[0] == dict_tuple[0]:
                if tuple[1] > dict_tuple[1]:
                    dict_tuple = tuple
        
    return dictionary

def summary(dictionary):
    all_students = set(dictionary.keys())
    number_students = len(all_students)
    print(f"students {number_students}")
    count_dict = {key: len(value) for key, value in dictionary.items()}
    most_courses = max(count_dict, key=count_dict.get)
    print(f"most courses completed {count_dict[most_courses]} {most_courses}")
    total_grades = []
    for key in dictionary:
        for value1, value2 in key:
            total_grades.append(value2)
    average_grades = sum(total_grades) / len(total_grades)
    print(average_grades)

        
students = {}
add_student(students, "Peter")
add_student(students, "Eliza")
add_course(students, "Peter", ("Data Structures and Algorithms", 1))
add_course(students, "Peter", ("Introduction to Programming", 1))
add_course(students, "Peter", ("Advanced Course in Programming", 1))
add_course(students, "Eliza", ("Introduction to Programming", 5))
add_course(students, "Eliza", ("Introduction to Computer Science", 4))
summary(students)