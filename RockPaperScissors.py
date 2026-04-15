import random

def play_game():
    options = ["rock", "paper", "scissors"]
    
    while True:
        # Get user input and convert to lowercase for consistency
        user_choice = input("Enter rock, paper, or scissors (or 'quit' to stop): ").lower()
        
        if user_choice == "quit":
            print("Thanks for playing!")
            break
            
        if user_choice not in options:
            print("Invalid choice. Please try again.")
            continue
            
        # Computer makes a random choice
        computer_choice = random.choice(options)
        print(f"Computer chose: {computer_choice}")
        
        # Determine the winner
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You win!")
        else:
            print("You lose!")
        print("-" * 20)

if __name__ == "__main__":
    play_game()
