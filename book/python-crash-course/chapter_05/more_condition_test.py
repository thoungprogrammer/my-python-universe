# Test using string
name = 'zenya'
print(name == 'zenya')

# Test using lower() method
name = 'Zenya'
print(name.lower() == 'zenya')

# Test using equality and inequality
number = 20
if number == 20:
    print(f"Number is {number}")
if number != 21:
    print(f"Number is not {21}")
if number >= 18:
    print(f"Number greater than 18")
if number <= 21:
    print(f"Number is less than 21")

# Test using and , or keyword
name = "thoung"
hobby = "programming"
if name == "thoung" and hobby == "programming":
    print("You are thoung programmer.")
if name == "thoung" or hobby == "programming":
    print("YOu are thoung programmer too.")

# Test whether item is in a list
favourite_foods = ['chicken soup', 'fry rice', 'pizza', 'korko', 'rice soup']

if 'korko' in favourite_foods:
    print("The list contain my favorite food.")

if 'hamburger' not in favourite_foods:
    print("Finally I don't need to eat hamburger again.")
    