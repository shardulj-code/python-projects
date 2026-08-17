# Card Magic Game
# This simple game lets the player guess a card from a small deck.
# It shows the magic of Python through random selection and simple logic.

import random

# Create a small deck of cards
# Each card is represented as a string like 'Ace of Spades'
def create_deck():
    suits = ['Spades', 'Hearts', 'Clubs', 'Diamonds']
    ranks = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
    return [f"{rank} of {suit}" for suit in suits for rank in ranks]

# Shuffle the deck and select a random card
# This makes the game feel magical and unpredictable.
def pick_card(deck):
    return random.choice(deck)

# Main game function
# The player tries to guess the selected card.
def play_game():
    print("Welcome to the Card Magic Game!")
    print("I have chosen one card from a deck. Can you guess it?")

    deck = create_deck()
    secret_card = pick_card(deck)

    # Give the player 3 chances to guess correctly
    attempts = 3
    while attempts > 0:
        guess = input("Enter your guess: ").strip()

        if guess.lower() == secret_card.lower():
            print("Amazing! You guessed the card correctly!")
            return

        attempts -= 1
        if attempts > 0:
            print(f"Wrong guess! You have {attempts} chance(s) left.")
        else:
            print(f"Sorry! The correct card was: {secret_card}")

# Run the game when the script is executed
if __name__ == "__main__":
    play_game()
