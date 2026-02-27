def older_people(people: list, year: int):
    oldest_checker = year
    older_list = []
    for tuple in people:
        if tuple[1] < oldest_checker:
            older_list.append(tuple[0])
            
    
    return older_list






p1 = ("Adam", 1977)
p2 = ("Ellen", 1985)
p3 = ("Mary", 1953)
p4 = ("Ernest", 1997)
people = [p1, p2, p3, p4]

older = older_people(people, 1979)
print(older)