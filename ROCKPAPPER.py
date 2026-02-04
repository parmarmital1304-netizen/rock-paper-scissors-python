import random

while True:
    print("\n🎮 ROCK PAPER SCISSORS GAME 🎮")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user = int(input("Enter your choice (1-3): "))

    if user not in [1, 2, 3]:
        print("❌ Invalid choice! Try again.")
        continue

    computer = random.randint(1, 3)

    print("Computer choice:", computer)

    if user == computer:
        print("🤝 Match Draw!")
    elif (user == 1 and computer == 3) or \
         (user == 2 and computer == 1) or \
         (user == 3 and computer == 2):
        print("🎉 You Win!")
    else:
        print("💻 Computer Wins!")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("👋 Thank you for playing!")
        break
