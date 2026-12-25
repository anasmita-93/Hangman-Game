import random

words = ["python", "computer", "laptop", "chai", "mango", "school", "cricket"]
word = random.choice(words)
guessed = ["_"] * len(word)
tries = 6
used_letters = []

# Hangman ki drawing - 6 galti se 0 galti tak
stages = [
"""
   +---+
   |   |
   O   |
  /|\  |
  / \  |
       |
=========""",
"""
   +---+
   |   |
   O   |
  /|\  |
  /    |
       |
=========""",
"""
   +---+
   |   |
   O   |
  /|\  |
       |
       |
=========""",
"""
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========""",
"""
   +---+
   |   |
   O   |
   |   |
       |
       |
=========""",
"""
   +---+
   |   |
   O   |
       |
       |
       |
=========""",
"""
   +---+
   |   |
       |
       |
       |
       |
========="""
]

print("🎯 WELCOME TO HANGMAN GAME")

while tries > 0 and "_" in guessed:
    print(stages[tries])
    print(f"\nChance bache: {tries}")
    print("Word:", " ".join(guessed))
    print("Use kiye hue letters:", used_letters)
    
    letter = input("Ek letter guess karo: ").lower()

    if letter in used_letters:
        print("Ye to pehle hi try kar liya!")
        continue

    used_letters.append(letter)

    if letter in word:
        print("✅ Sahi hai!")
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        print("❌ Galat hai!")
        tries -= 1

    print("Word:", " ".join(guessed))

if "_" not in guessed:
    print(f"\n🎉 JEET GAYI! Word tha: {word}")
else:
    print(stages[0])
    print(f"\n😢 HAAR GAYI! Poora latak gaya! Word tha: {word}")