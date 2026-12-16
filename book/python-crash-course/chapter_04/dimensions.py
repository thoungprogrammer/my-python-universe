dimensions = (200, 50)

# this will cause an error
# dimensions[0] = 250

print(dimensions[0])
print(dimensions[1])

# this is the tuple cause it has comma (,)
my_tuple = (50,)
print(type(my_tuple))

# no comma that not a tuple that is integer cause tuple create with comma not parentheses
my_tuple = (50)
print(type(my_tuple))

# loop through tuple
for dimension in dimensions:
    print(dimension)

# assign new value represent tuple
print("\nOriginal dimensions:")
for dimension in dimensions:
    print(dimension)
dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)