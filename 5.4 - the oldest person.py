def oldest_person(people: list):
    oldest_checker = 2050
    oldest = 0
    for tuple in people:
        if tuple[1] < oldest_checker:
            oldest = tuple
            oldest_checker = tuple[1]
    
    return oldest






p1 = ("Adam", 1977)
p2 = ("Ellen", 1985)
p3 = ("Mary", 1953)
p4 = ("Ernest", 1907)
people = [p1, p2, p3, p4]

print(oldest_person(people))