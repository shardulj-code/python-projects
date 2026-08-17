import random

choices = {1: "Rock", 2: "Paper", 3: "Scissors"}

rules = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper"
}

while True:
    print("\n1-Rock  2-Paper  3-Scissors  0-Quit")
    choice = int(input("Your choice: "))

    if choice == 0:
        break

    player   = choices[choice]
    computer = choices[random.randint(1, 3)]

    print("You     :", player)
    print("Computer:", computer)

    if player == computer:
        print("Draw!")
    elif rules[player] == computer:
        print("You win!")
    else:
        print("Computer wins!")