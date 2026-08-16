"""Basic Text-Based Game"""
import random  
print("*" * 50)
print("      NUMBER POSITION GUESSING GAME")
print("*" * 50)
while True:
    print("\n1. VIEW THE GAME RULES")
    print("2. PLAY THE GAME")
    choice = input("Enter your choice (1 or 2): ")  
    if choice == "1":
        print("-" * 50)
        print("GAME RULES:")
        print("- The computer will generate a secret number of a specified length.")
        print("- You need to guess the secret number.")
        print("- After each guess, you'll be told which digits are in the correct position")
        print("  and which are in the wrong position.")
        print("- Try to guess the number in as few attempts as possible.")
        print("-" * 50)
        input("\nPress Enter to return to the menu...")
        continue
    elif choice == "2":
        break
    else:
        print("Invalid choice! Please enter 1 or 2.")
while True:
    while True:
        print("-" * 50)
        length_input = input("Choose number length from 1 to 5: ")
        print("-" * 50)
        if length_input.isdigit():
            length = int(length_input)
            if 1 <= length <= 5:
                break
        print("Please enter a valid number from 1 to 5.")
    secret = ""
    for _ in range(length):
        secret += str(random.randint(0, 9))
    attempts = 0
    print("\nGuess the secret number!\n")
    while True:
        guess = input("Enter guess: ")
        if len(guess) != length or not guess.isdigit():
            print("Invalid input! Make sure it's numbers only and the right length.\n")
            continue
        attempts += 1
        if guess == secret:
            print(f"\n🎉 Correct you guessed the secret number: {secret}")
            print("Attempts:", attempts)
            break
        correct = []
        wrong = []
        for i in range(length):
            if guess[i] == secret[i]:
                correct.append(f"{guess[i]} (Place: {i+1})")
            elif guess[i] in secret:
                wrong.append(guess[i])
        print("Correct Position:", correct if correct else "None")
        print("Wrong Position :", wrong if wrong else "None")
        print()
    while True:
        replay = input("Play again? (Y/N): ").strip().lower()
        if replay in ["y", "n"]:
            break
        print("Please enter Y or N.")
    if replay != "y":
        print("\nThank you for playing! Goodbye!😊")
        break
       