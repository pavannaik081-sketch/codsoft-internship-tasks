import random


def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "scissors" and computer == "paper") or
        (user == "paper" and computer == "rock")
    ):
        return "user"
    else:
        return "computer"


def main():
    user_score = 0
    computer_score = 0

    print("===== ROCK PAPER SCISSORS GAME =====")
    print("Instructions:")
    print("Type rock, paper, or scissors to play.")
    print("Type 'exit' to quit the game.\n")

    while True:
        user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

        if user_choice == "exit":
            print("\nGame Over!")
            break

        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid input! Please try again.\n")
            continue

        computer_choice = get_computer_choice()

        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a tie!\n")
        elif result == "user":
            print("You win this round!\n")
            user_score += 1
        else:
            print("Computer wins this round!\n")
            computer_score += 1

        print("Current Score:")
        print(f"You: {user_score}")
        print(f"Computer: {computer_score}\n")

    print("Final Score:")
    print(f"You: {user_score}")
    print(f"Computer: {computer_score}")
    print("Thank you for playing!")


if __name__ == "__main__":
    main()