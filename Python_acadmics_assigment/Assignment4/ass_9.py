from random import randint



#Jackpot-style lotteries numbers from 1 to 49
while True:
    opt = input("Do you want play (y/n)-").lower()
    if opt == 'n':
        print('Thanks for playing')
        break
    if opt == 'y':
        jackpot = randint(1, 49)
        if jackpot == 7:
            print('Congratulation lucky number(7) you win!')
        else:
            print(f'{jackpot} number You lose, better luck next time!')
    else:
        print("Invalid request")

#Rock Paper Scissor

choices = {1: "Rock", 2: "Paper", 3: "Scissor"}


while True:
    opt = input("Do you want play Rock Parer Scissor(y/n)-").lower()
    if opt == 'n':
        print('Thanks for playing')
        break
    if opt == 'y':
        try:
            your_choice = int(input("Enter choice rock(1), paper(2) and scissor(3)"))
            if your_choice not in [1, 2, 3]:
                print("Invalid choice. Please enter 1, 2, or 3.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number (1, 2, 3).")
            continue
        bot_choice = randint(1, 3)
        print(f"Your chose {choices[your_choice]} and Bot chose {choices[bot_choice]}")
        if your_choice == bot_choice:
            print(f"It is a Tie")
        elif (your_choice == 1 and bot_choice == 3) or \
                (your_choice == 2 and bot_choice == 1) or \
                (your_choice == 3 and bot_choice == 2):
            print("You Win!")
        else:
            print("Bot Wins!")
    else:
        print("Invalid request")


