import random

print("🎮 Welcome to AI Guessing Game 🎮")
print("Soch lo ek number 1 se 100 ke beech... AI usse guess karega!")

low = 1
high = 100
guesses = 0

while True:
    guess = (low + high) // 2   # AI smart guess (binary search style)
    guesses += 1
    print(f"AI ka guess: {guess}")

    feedback = input("Correct (c), Too High (h), Too Low (l): ").lower()

    if feedback == "c":
        print(f"🥳 AI ne sahi guess kar liya {guess} in {guesses} tries!")
        break
    elif feedback == "h":
        high = guess - 1
    elif feedback == "l":
        low = guess + 1
    else:
        print("❌ Invalid input, please enter c/h/l only.")
