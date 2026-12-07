p1 = input("Player 1, enter Rock/Paper/Scissors: ").lower()
p2 = input("Player 2, enter Rock/Paper/Scissors: ").lower()

if p1 not in ["rock", "paper", "scissors"] or p2 not in ["rock", "paper", "scissors"]:
    print("Invalid choice")

elif p1 == p2:
    print("It's a tie!")

elif (p1 == "rock" and p2 == "scissors") or \
     (p1 == "scissors" and p2 == "paper") or \
     (p1 == "paper" and p2 == "rock"):
    print("Player 1 wins!")

else:
    print("Player 2 wins!")