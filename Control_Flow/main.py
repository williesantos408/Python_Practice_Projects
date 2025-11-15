# Control Flow Project

name: str = 'Bob'   #Enter your name here
age: int = 15       #Enter your age here

if age >= 21:
    print('You may enter!')
elif name == 'Bob':
    print('Welcome back to your club Bob!')
else:
    print(f'Sorry.. Come back in {21 - age} year(s)')

########################################################################
# IF ELSE STATEMENT ON ONE LINE
condition: bool = False     # Change to True or False
result: str = 'Yes' if condition else 'No'
print(result)

toggled: bool = False       # Change to True or False
print('Lamp is ON') if toggled else print('Lamp is OFF')

#Above shorthand code is an Example for
if toggled:
    print('Lamp is ON')
else:
    print('Lamp is OFF')