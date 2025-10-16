import random
score = 3
while True:
    if score == 0:
        print("Game Over! You've run out of score.")
        break
    print("Welcome to Rock, Paper, Scissors!")
    user_choice = input("Enter your choice (rock, paper, scissors): ")
    computer_chooice = random.choice(['rock', 'paper', 'scissors'])
    if user_choice == computer_chooice:
        print("Both chose {user_choice}. It's a tie!")

    elif (user_choice == 'rock' and computer_chooice == 'scissors') or (user_choice == 'paper' and computer_chooice == 'rock') or (user_choice == 'scissors' and computer_chooice == 'paper'):
        print(f"You chose {user_choice}, computer chose {computer_chooice}. You win!")
        score += 1

    elif (user_choice == 'rock' and computer_chooice == 'paper') or (user_choice == 'paper' and computer_chooice == 'scissors') or (user_choice == 'scissors' and computer_chooice == 'rock'):
        print(f"You chose {user_choice}, computer chose {computer_chooice}. You lose!")
        score -= 1

    else:
        print("Invalid choice! Please choose rock, paper, or scissors.")