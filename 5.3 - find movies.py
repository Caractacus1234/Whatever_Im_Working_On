def find_movies(database: list, search_term: str):
    movie_list = []
    for dictionary in database:
        if search_term in (dictionary["name"]):
                movie_list.append(dictionary)
    return movie_list

database = [{"name": "Gone with the Python", "director": "Victor Pything", "year": 2017, "runtime": 116},
{"name": "Pythons on a Plane", "director": "Renny Pytholin", "year": 2001, "runtime": 94},
{"name": "Dawn of the Dead Programmers", "director": "M. Night Python", "year": 2011, "runtime": 101}]


my_movies = find_movies(database, "Python")
print(my_movies)