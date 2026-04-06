def filter_foods_with_a():
    foods = ("Taco", "Burrito", "Sandwich", "Rice")

    foods_with_an_a = [food for food in foods if 'a' in food.lower()]

    return foods_with_an_a


print('Exercise 7:', filter_foods_with_a())