from random import randint


while True:
    opt = input('Do you want dice roll(y/n)')
    if opt == 'n':
        print('Thanks for playing')
        break
    if opt == 'y':
        dice_roll = randint(1, 6)
        print("Rolling dice", dice_roll)
    else:
        print("Invalid request !!")




