def add_movie(database: list, name: str, director: str, year: int, runtime: int):
    database = {}
    database["name"] = name
    database["director"] = director
    database["year"] = year
    database["runtime"] = runtime
    return database





database = []
database.append(add_movie(database, "Gone with the Python", "Victor Pything", 2017, 116))
database.append(add_movie(database, "Pythons on a Plane", "Renny Pytholin", 2001, 94))
print(database)