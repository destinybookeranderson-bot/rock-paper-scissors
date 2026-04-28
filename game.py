import random

choices = ["rock", "paper", "scissors"]

def get_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

while True:
    player = input("Enter rock, paper, or scissors (or 'quit' to stop): ").lower()
    
    if player == "quit":
        break
    if player not in choices:
        print("Invalid choice, try again.")
        continue

    computer = random.choice(choices)

    print(f"Computer chose: {computer}")
    print(get_winner(player, computer))
    print()