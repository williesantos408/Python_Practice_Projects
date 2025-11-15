# Rock, Paper, Scissors

import random

symbols: dict[str, str] = {'rock': 'rock',
                           'paper': 'paper',
                           'scissor': 'scissor'}

player_choice: str = input('Choose rock(), paper(), or scissor(): ').strip().lower()
computer_choice: str = random.choice(tuple(symbols))

print('\nResults')
print('----------------')
print(f'You:            {symbols[player_choice]} {player_choice}')
print(f'Computer:       {symbols[computer_choice]} {player_choice}')
print('----------------')

if player_choice == computer_choice:
    print('It\'s a tie!')
elif player_choice == 'rock' and computer_choice == 'scissor':
    print('You won with rock! ')
elif player_choice == 'paper' and computer_choice == 'rock':
    print('You won with paper! ')
elif player_choice == 'scissor' and computer_choice == 'paper':
    print('You won with scissor! ')
else:
    print('Computer wins! ')
