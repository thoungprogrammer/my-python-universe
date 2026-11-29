import random
import practice_02

# generate number between 1 to 6
random_integer = random.randint(1,6)
print(random_integer)

# print number from practice_02 file (module)
print(practice_02.my_favorite_number)

# print the number between floating point number between 0 to 1
random_number_0_to_1 = random.random()
print(random_number_0_to_1)

# print the floating point number between 1 to 10 
random_number_1_to_10 = random.random() * 10
print(random_number_1_to_10)

# print the float point number same as above 
random_number_1_to_10 = random.uniform(1,10)
print(random_number_1_to_10)