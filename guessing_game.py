import random

computer_pick = random.randint(0, 100)
count = 0

while True:

    try:
        user_pick = int(input('Guess the no (1 - 100): '))
    except ValueError:
        print('Please enter a valid number.')
        continue

    if user_pick < 0 or user_pick > 100:
        print('Please enter a number between 0 and 100.')
        continue
    
    count += 1
    if(user_pick > computer_pick):
        print('Please pick lower no.')
    elif(user_pick < computer_pick):
        print('Please pick higher no.')
    else:
        print(f'You Guessed The No.{user_pick} in {count} times')
        break