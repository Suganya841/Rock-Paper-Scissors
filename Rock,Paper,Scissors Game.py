# Rock, Paper, Scissors Game in Python

import random

def rock_paper_scissors():
    print("✂️ Welcome to Rock, Paper, Scissors Game!")
    print("Type 'rock', 'paper', or 'scissors' to play. Type 'exit' to quit.")
    
    choices = ['rock', 'paper', 'scissors']

    while True:
        # User input
        user_choice = input("Your choice: ").lower()
        
        if user_choice == 'exit':
            print("👋 Thanks for playing!")
            break
        
        if user_choice not in choices:
            print("❌ Invalid choice! Please choose rock, paper, or scissors.")
            continue

        # Computer choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        # Decide winner
        if user_choice == computer_choice:
            print("🤝 It's a tie!")
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'paper' and computer_choice == 'rock') or \
             (user_choice == 'scissors' and computer_choice == 'paper'):
            print("🎉 You win!")
        else:
            print("💻 Computer wins!")

        print("-" * 30)

# Run the game
rock_paper_scissors()
