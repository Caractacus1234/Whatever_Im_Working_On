recipes = {}


with open("recipes1.txt") as new_file:
    recipe_list = []
    index = 1
    line_index = -1
    for line in new_file:
        if line == "\n":
            recipe_list = []
            index += 1
            line_index = -1
        else:
            line_index += 1
            parts = line.strip()
            recipe_list.append(parts)
            if line_index == 0:
                recipes[f"recipe {index}"] = {}
                recipes[f"recipe {index}"]["name"] = recipe_list[0]
            elif line_index == 1:
                recipes[f"recipe {index}"]["time"] = recipe_list[1]
            else:
                recipes[f"recipe {index}"]["ingredients"] = recipe_list[2:]

def search_by_name(filename: str, word: str):
    search_results = []
    for recipe in filename:
        if word in recipe["name"]:
            search_results.append(recipe["name"])




print(recipes)
found_recipes = search_by_name(recipes, "cake")
for recipe in found_recipes:
    print(recipe)