"""Поиск рецептов по названию."""
RECIPES = [
    {"name": "Омлет", "ingredients": ["яйца", "молоко"], "minutes": 10},
    {"name": "Овощной салат", "ingredients": ["огурец", "помидор"], "minutes": 15},
]

def search_recipes(query):
    query = query.strip().casefold()
    return [recipe for recipe in RECIPES if query in recipe["name"].casefold()]

if __name__ == "__main__":
    for recipe in search_recipes(input("Название рецепта: ")):
        print(recipe["name"], recipe["minutes"])
