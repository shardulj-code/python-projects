import random

choices = {1: "Rock", 0: "Paper", -1: "Scissors"}

you      = int(input("1-Rock  0-Paper  -1-Scissors\nYour choice: "))
computer = random.choice([1, 0, -1])

print("You     :", choices[you])
print("Computer:", choices[computer])

diff = you - computer

if diff == 0:
    print("Draw!")
elif diff in [1, -2]:
    print("You win!")
else:
    print("Computer wins!") 