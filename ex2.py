def combine_foods():
    foods = ("Biryani", "Pizza", "Burger")
    meal = ""

    for food in foods:
        meal += food + " "

    return meal.strip()

print('Exercise 2:', combine_foods())
