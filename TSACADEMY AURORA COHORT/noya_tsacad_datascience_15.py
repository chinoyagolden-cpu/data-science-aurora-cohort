# list ... always defined in squate bracket [] - list is a mutuable i.e it can be modified

foods = ['beans', 'rice', 'egg', 'bread', 'croakerfish']
print(type(foods))

for food in foods:
    print(food.upper())

print(' ')

for rice in foods:
    print(rice.upper())

print(' ')

name = 'CHINOYA'
print(name[5])
print(name[-5])

print(foods[3])
print(foods[0:1]) # : is used to slice a list, the slice is exclusive of the last index, i.e for this sample index 1 gets excluded
