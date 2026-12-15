pizzas = ['Pepperoni Pizza', 'Margherita Pizza','Hawaiian Pizza']

for pizza in pizzas:
    print(f"I like {pizza}.")

print("I really like pizza!")

friend_pizzas = pizzas[:]
pizzas.append("BBQ Chicken Pizza")
friend_pizzas.append("Vegetarian Pizza")

print("\n")
print(pizzas)
print(friend_pizzas)

print("\nMy favorite pizzas are:")
for pizza in pizzas:
    print(f"- {pizza}")

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(f"- {pizza}")