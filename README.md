# Python Learning Scripts

A collection of small Python scripts for practicing and trying out ideas.

## Credit card checker

Checks the format and checksum of a card number using the Luhn algorithm. It runs locally and doesn't send or save the number.

```bash
python3 credit_card_checker.py
```

A passing checksum doesn't mean the card exists or is active. This script can't verify a CVV or check with a bank.

## Pokemon lookup

Enter a Pokemon's name or number to see its type, abilities, height and weight. Uses the free [PokeAPI](https://pokeapi.co/) and needs an internet connection.

```bash
python3 pokemon_lookup.py
```
