def retrieve_all(website):
    import urllib.request
    my_request = urllib.request.urlopen(website)
    course_list = []
    course_list2 = []
    for course in my_request:
        my_tuple = tuple(course)
        course_list.append(course)
    for course in course_list:
        tuple_course = tuple(course)
        course_list2.append(course)

    return course_list2




print(retrieve_all("https://studies.cs.helsinki.fi/stats-mock/api/courses"))
