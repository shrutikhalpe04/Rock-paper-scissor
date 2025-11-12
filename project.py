import random
import os



def load_leaderboard():
    """Load leaderboard data from file into a dictionary"""
    leaderboard = {}
    if os.path.exists("leaderboard.txt"):
        with open("leaderboard.txt", "r") as f:
            for line in f:
                name, score = line.strip().split(":")
                leaderboard[name] = int(score)
    return leaderboard


def save_leaderboard(leaderboard):
    """Save leaderboard dictionary to file"""
    with open("leaderboard.txt", "w") as f:
        for name, score in leaderboard.items():
            f.write(f"{name}:{score}\n")


def show_leaderboard(leaderboard):
    """Display leaderboard in descending order"""
    print("\n🏆 LEADERBOARD 🏆")
    sorted_board = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)
    for i, (name, score) in enumerate(sorted_board, start=1):
        print(f"{i}. {name} — {score} points")
    print("-----------------------------\n")



def play_game(player_name, leaderboard):
    choices = ["rock", "paper", "scissors"]
    user_choice = input("Enter rock, paper, or scissors: ").lower()
    
    if user_choice not in choices:
        print("❌ Invalid choice! Try again.")
        return leaderboard
    
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    
    if user_choice == computer_choice:
        print("😐 It's a tie!")
        result = 0
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("🎉 You win!")
        result = 1
    else:
        print("💻 Computer wins!")
        result = -1

   
    if player_name not in leaderboard:
        leaderboard[player_name] = 0

    if result == 1:
        leaderboard[player_name] += 3  # +3 for a win
    elif result == 0:
        leaderboard[player_name] += 1  # +1 for a tie

    save_leaderboard(leaderboard)
    return leaderboard




def main():
    print("🎮 Welcome to Rock Paper Scissors with Leaderboard 🎮")

    leaderboard = load_leaderboard()
    player_name = input("Enter your name: ").capitalize()

    while True:
        print("\n1. Play Game")
        print("2. Show Leaderboard")
        print("3. Reset Leaderboard")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            leaderboard = play_game(player_name, leaderboard)
        elif choice == "2":
            show_leaderboard(leaderboard)
        elif choice == "3":
            confirm = input("Are you sure you want to reset the leaderboard? (y/n): ").lower()
            if confirm == 'y':
                leaderboard = {}
                save_leaderboard(leaderboard)
                print("✅ Leaderboard has been reset.")
        elif choice == "4":
            print("👋 Thanks for playing!")
            break
        else:
            print("❌ Invalid choice, please try again.")


if __name__ == "__main__":
    main()
