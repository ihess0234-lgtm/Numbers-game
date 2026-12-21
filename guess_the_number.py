# Random number from 1 - 10. guess which one. 

import random
points = 0
user_file = "users_info.txt"


random_number = random.randint(1, 10)

guess = input("Guess the number between 1 and 10:")

if guess == None or guess != int:
    print("Please enter a number")

if guess == random_number:
    print("Correct number")
else:
    print("Wrong number")

