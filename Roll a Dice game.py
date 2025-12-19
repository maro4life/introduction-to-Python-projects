import random
game_user = input("Name?; ")

while True:
    guess = input("Roll the dice? yes or no?: ")
    if guess.lower() == "yes":
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f"({die1} {die2})")
    elif guess.lower() == "no":
        print(f"Thanks for playing, {game_user} bye!")
        break
    else:
        print("invalid input")
