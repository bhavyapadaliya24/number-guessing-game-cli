from random import randint

num = randint(1,10)

print("Welcome to the Number Guessing Game!")   

user_num = -1
tries = 0

while True:

    tries += 1

    user_num = int(input("\nEnter Number to Guess : ").strip())

    if(user_num == num):
        print(f"\nYou Have Guessed The Number {num} in {tries} Tries.")
        break

    elif(user_num > num):
        print("The Number is Smaller.")

    else:
        print("The Number is Bigger.")

