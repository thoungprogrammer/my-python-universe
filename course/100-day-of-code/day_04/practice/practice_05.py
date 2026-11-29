import random

friends = ['alice', 'bob', 'charlie', 'david', 'emanuel']

# 1 Option: using randint to generate number and access to index.
friend_place = random.randint(0,4)
print(friends[friend_place].title())

# 2 Option: using choice function to generate choice on the list.
who_pay = random.choice(friends)
print(who_pay.title())