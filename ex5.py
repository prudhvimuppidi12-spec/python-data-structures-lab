def list_home_town_items():
    home_town = {
        "city": "Hyderabad",
        "state": "Telangana",
        "population": 10000000
    }

    home_town_items = []

    for key, value in home_town.items():
        home_town_items.append(f"{key} = {value}")

    return home_town_items

print('Exercise 5:', list_home_town_items())