import random

secret_number = random.randint(1, 100)

attempts = 0
max_attempts = 5
guessed = False
repeated_game_over = False

previous_guesses = []

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")
print("You have 5 attempts.")
print("Type EXIT anytime to quit the game.")

while attempts < max_attempts:

    print("\nAttempt", attempts + 1, "of", max_attempts)

    user_input = input("Enter your guess: ").strip()

    # Exit Function
    if user_input.lower() == "exit":
        print("You exited the game!")
        break

    if not user_input.isdecimal():
        print("Invalid input! Please enter an integer.")
        continue

    guess = int(user_input)

    if guess < 1 or guess > 100:
        print("Out of range! Enter a number between 1 and 100.")
        continue

    attempts += 1

    if guess == secret_number:
        print("Congratulations! You got it!")
        print("You guessed the number in", attempts, "attempts.")
        guessed = True
        break

    if guess in previous_guesses:

        repeat_count = previous_guesses.count(guess)

        if repeat_count >= 3:
            print("You have repeated the same wrong guess too many times!")
            repeated_game_over = True
            break

        else:
            print("Warning! You have already tried this number.")
            print("Repeated guess:", repeat_count + 1)

    else:

        difference = abs(guess - secret_number)

        if difference <= 2:

            if guess < secret_number:
                print("Just a little higher!")

            else:
                print("Just a little lower!")

        elif guess < secret_number:
            print("Too Low!")

        else:
            print("Too High!")

    previous_guesses.append(guess)

    if attempts == 4:
        print("\nExtra Hint!")

        if secret_number % 2 == 0:
            print("The secret number is EVEN.")

        else:
            print("The secret number is ODD.")

    print("Attempts remaining:", max_attempts - attempts)

if not guessed:

    if repeated_game_over:
        print("\nGame Over! Too many repeated guesses.")

    else:
        print("\nGame Over! You ran out of attempts.")

    if user_input.lower() != "exit":
        print("The correct number was:", secret_number)

print("Thanks for playing!")