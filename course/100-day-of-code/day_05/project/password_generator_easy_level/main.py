import random

# create a list to store all letters, numbers and symbols
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# print a message and take the user input and convert that input to integer
print("Welcome to the Password Generator!")
number_letters = int(input("How many letters would you like in your password?\n"))
number_symbols = int(input("How many symbols would you like?\n"))
number_numbers = int(input("How many numbers would you like?\n"))

# create an empty string and then add each letter to it.
all_letters = ""
for letter in range(number_letters):
    random_letters = str(random.choice(letters))
    all_letters += random_letters

# create an empty string and then add each symbol to it.
all_symbols = ""
for symbol in range(number_symbols):
    random_symbols = str(random.choice(symbols))
    all_symbols += random_symbols

# create an empty string and then add each number to it.
all_numbers = ""
for number in range(number_numbers):
    random_number = str(random.choice(numbers))
    all_numbers += random_number

# store the hold password include letter, symbol and number and print the result.
full_password = f"{all_letters}{all_symbols}{all_numbers}"
<<<<<<< HEAD
print(f"\nYour password: {full_password}")
=======
print(f"\nFinal Password: {full_password}")
>>>>>>> c1436c53dda8562326368185ba4d2766db9d340b
