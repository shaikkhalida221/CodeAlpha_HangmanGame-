import random

# Step 1: Define a list of 5 predefined words
word_list = ["apple", "banana", "grape", "orange", "mango"]

# Step 2: Randomly choose one word from the list
chosen_word = random.choice(word_list)

# Step 3: Initialize variables
guessed_letters = []
tries = 6
display_word = ["_" for _ in chosen_word]

print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {tries} incorrect guesses allowed.\n")

# Step 4: Main game loop
while tries > 0 and "_" in display_word:
    print("Word: " + " ".join(display_word))
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("⚠️ Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("🔁 You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        print("✅ Good guess!")
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display_word[i] = guess
    else:
        tries -= 1
        print(f"❌ Wrong guess! You have {tries} tries left.")

# Step 5: Game result
if "_" not in display_word:
    print("\n🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("\n💀 Game Over! The word was:", chosen_word)