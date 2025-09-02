"""Number Guesser"""
import random

# Ask for a range
top_of_range = input('Type number range: ')

# Check if the input is a number
if top_of_range.isdigit():
    top_of_range = int(top_of_range)
    if top_of_range <= 0:
        print('Please type a number larger then 0 next time.')
        quit()
else:
    print('Please type a number next time.')
    quit()


# Generate a random number between 1 and the top of the range
random_number = random.randint(1, top_of_range)

# Initialize the number of guesses
guesses = 0

# Start the guessing loop
while True:
    guesses += 1
    user_input = input('Make a guess: ')
    if user_input.isdigit():
        user_input = int(user_input)
    else:
        print('Please type a number next time.')
        continue

    if user_input == random_number:
        print('You got it! The number was', random_number)
        break
    elif user_input > random_number:
        print('You were above the number!')
    else:
        print('You were below the number!')

# Print the number of guesses
print('You got it in', guesses, 'guesses')