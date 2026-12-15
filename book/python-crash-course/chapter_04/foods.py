my_foods = ['pizza', 'falafel', 'carrot cake']

# This doesn't work:
friend_foods = my_foods[:]

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite food are: ")
print(my_foods)

print("\nMy friend's favorite foods are: ")
print(friend_foods)