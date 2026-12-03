import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


pokemon = input("Enter a Pokemon name or number: ").strip().lower()

if not pokemon or not pokemon.isascii() or not all(c.isalnum() or c == "-" for c in pokemon):
    print("Please enter a Pokemon name or number.")
else:
    try:
        with urlopen("https://pokeapi.co/api/v2/pokemon/" + pokemon, timeout=10) as response:
            data = json.load(response)

        types = ", ".join(item["type"]["name"].title() for item in data["types"])
        abilities = ", ".join(item["ability"]["name"].replace("-", " ").title() for item in data["abilities"])

        print("\nName:", data["name"].title())
        print("Pokedex number:", data["id"])
        print("Type:", types)
        print("Abilities:", abilities)
        print("Height:", data["height"] / 10, "m")
        print("Weight:", data["weight"] / 10, "kg")
    except HTTPError as error:
        if error.code == 404:
            print("Pokemon not found. Check the name or number and try again.")
        else:
            print("The Pokemon API returned an error. Try again later.")
    except (URLError, TimeoutError):
        print("Couldn't connect to the Pokemon API. Check your internet connection.")
