def hometown_info():
    home_town = {
        "city": "Hyderabad",
        "state": "Telangana",
        "population": 10000000
    }

    home_town_message = f"I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}"

    return home_town_message

print('Exercise 4:', hometown_info())
