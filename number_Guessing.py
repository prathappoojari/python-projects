# Number guessing game
import random
random_number = random.randint(0,10)
user = int(input("Enter a number between 0 and 10 :"))
while True:
    if random_number == user:
        print("You guessed correct number")
        print(f"num is{random_number}")
    elif user < random_number:
        print("guessed number is less")
        print(f"num is{random_number}")
    elif user > random_number:
        print("Guessed larger")
        print(f"num is{random_number}")
    else:
        print("try again")
    break
