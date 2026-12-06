from random import randint

def load_high_score():
    try:
        with open("high_score.txt", "r") as file:
            return int(file.read())

    except (FileNotFoundError, ValueError):
        return 0

def choose_difficulty():
    while True:
        print("\nChoose Difficulty Level:")
        print("1. Easy (1-10)")
        print("2. Medium (1-50)")
        print("3. Hard (1-100)")

        difficulty = input("Enter your choice (1-3): ").strip()

        if difficulty == "1":
            return 10, 5, 10

        elif difficulty == "2":
            return 50, 7, 20

        elif difficulty == "3":
            return 100, 10, 30

        else:
            print("Invalid choice! Please select a valid difficulty level.")

def get_hint(user_num, num):
    difference = abs(user_num - num)

    if difference <= 2:
        return "You're very close!"

    elif difference <= 5:
        return "You're close!"

    else:
        return "You're far from the number."

def play_round(end_range, max_tries, score):
    num = randint(1, end_range)
    tries = 0
    user_num = -1

    print(f"\nYou have {max_tries} attempts.")

    while tries < max_tries:
        user_input = input(
            f"\nEnter Number to Guess (1-{end_range}): "
        ).strip()

        if not user_input.isdigit():
            print("Invalid Input! Please enter a number.")
            continue

        user_num = int(user_input)

        if user_num < 1 or user_num > end_range:
            print(f"Please enter a number between 1 and {end_range}.")
            continue

        tries += 1

        if user_num == num:
            print(f"\nYou guessed the number {num} in {tries} tries.")
            break

        elif user_num > num:
            score = max(0, score - 2)
            print("The number is smaller. Remaining tries:", max_tries - tries)

        else:
            score = max(0, score - 2)
            print(f"The number is bigger. Remaining tries: {max_tries - tries}")

        print(get_hint(user_num, num))

    if tries == max_tries and user_num != num:
        print("\nGame Over! You've used all your attempts.")
        print(f"The correct number was {num}.")

    return score

def update_high_score(score, high_score):
    if score > high_score:
        high_score = score
        print("Congratulations! You've set a new high score!")

        with open("high_score.txt", "w") as file:
            file.write(str(high_score))

    return high_score

def ask_play_again():
    while True:
        play_again = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if play_again == "yes":
            return True

        elif play_again == "no":
            return False

        print("Invalid choice! Please enter yes or no.")

def main():
    print("Welcome to the Number Guessing Game!")
    print("Good luck!")

    high_score = load_high_score()

    while True:
        end_range, max_tries, score = choose_difficulty()

        score = play_round(end_range, max_tries, score)

        print(f"Your score: {score}")

        high_score = update_high_score(score, high_score)

        print(f"Current High Score: {high_score}")

        if not ask_play_again():
            print("Thank you for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
