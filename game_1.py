print("Hello, welcome to the number guesing game!\nyou have 3 chances to guess the correct number between lowest to highest number given")
import random
lowest =1
highest =10 
num = random.randint(lowest,highest)
ch = 3
gs = 0
while gs<ch:
    guess = int(input(f"enter you guess between {lowest} to {highest} number:"))
    gs += 1
    if guess==num:
        print(f"congratulations! The correct number is{num} you guessed the correct number{gs}")
        break
    elif guess>num:
        print("your guess is too high")
    elif guess<num:
         print("your guess is too low")
else:
    print(f"sorry! the number was {num}. better luck next time.")