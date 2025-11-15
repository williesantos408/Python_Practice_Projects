# Bob's Adventure

print('Bob\'s adventure!')
adjective1: str = input('What\'s your favorite adjective? ')
animal: str = input('What\'s your favorite animal? ')
adjective2: str = input('What\'s your other favorite adjective? ')
noun1: str = input('Enter your first noun ')
verb: str = input('Enter a verb: ')
noun2: str = input('Enter your second noun ')

story: str = f'''
Bob went to the zoo today. He saw a(n) {adjective1} {animal} jumping up and down in its tree.
He turned his back for two seconds, and when he turned around again, the {adjective1} {animal} had 
transformed into a(n) {adjective2} {noun1}! He couldn't believe his eyes, so he started to
{verb} with his {noun2}. In the end, he woke up and realised it was all a dream.'''

print(story)

print('-' * 40)