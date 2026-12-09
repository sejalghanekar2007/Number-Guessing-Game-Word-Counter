
import random

def number_guessing_game():
    print("\n--- Number Guessing Game ---")

    secret_number = random.randint(1, 100)
    attempts = 0
    score = 100

    print("Guess a number between 1 and 100")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess == secret_number:
            print("Congratulations! You guessed the correct number.")
            print("Total attempts:", attempts)
            print("Your score:", max(score, 0))
            break

        elif guess < secret_number:
            print("Your guess is too low.")

        else:
            print("Your guess is too high.")

        score -= 10
        print("Try again!")


def word_counter():
    print("\n--- Word Counter ---")

    filename = input("Enter text file name (example: sample.txt): ")

    try:
        file = open(filename, "r")
        text = file.read()
        file.close()

        words = text.lower().split()
        total_words = len(words)

        frequency = {}

        for word in words:
            word = word.strip(".,!?;:\"'()[]{}")
            if word != "":
                if word in frequency:
                    frequency[word] += 1
                else:
                    frequency[word] = 1

        print("\nTotal words:", total_words)
        print("\nWord Frequency:")

        for word, count in frequency.items():
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found. Please check the file name.")


while True:
    print("\n===== MAIN MENU =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Please try again.")
