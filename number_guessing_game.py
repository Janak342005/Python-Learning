# Let computer guesse a number and let user try to get it under 10 tries

import random

computer_guesse = random.randint(0, 100)

attempts = 0

print("Hope you enjoy the game")

while True:
    userGuesse = int(input("Take your guesse : "))

    if userGuesse == computer_guesse:
        attempts += 1
        print("You got it right")
        print(f'it took you {attempts} attempts')
        break
    elif userGuesse < computer_guesse:
        attempts += 1
        print("You got it low")
    elif userGuesse > computer_guesse:
        attempts += 1
        print("You got it high")
    if attempts >= 10:
        print("You are all out of attempts")
        print(f"Right answer was {computer_guesse}")
        break