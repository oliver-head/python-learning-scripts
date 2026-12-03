text = input("Enter a sentence: ")
words = text.split()

print("Words:", len(words))
print("Characters (including spaces):", len(text))
print("Characters (without spaces):", len("".join(text.split())))
