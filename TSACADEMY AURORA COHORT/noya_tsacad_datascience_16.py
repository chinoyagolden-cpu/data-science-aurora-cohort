# DATA STRUCTURES


students = ['NOYA', 'DINMA', 'AUDREY', 'DAN', 'KELE']
scores = [50, 78, 64, 65, 90]
print(students)
print(scores)

#XTICS OF LISTS: 
#1. it is mutable

print(' ')

students[4] = 'joey'.upper()
print(students)
print(scores)

#2. it is ordered i.e, the items in a list already have fixed position/index
print(' ')

#methods of a list
#method 1. append() - adds an item to the end of a list

students.append('chidiebere'.upper())
scores.append(47)

print('====================='*3)


print(students)
print(scores)


##method 2. extend() - adds multiple item to the end of an existing list

students.extend(['joshua'.upper(), 'isaac'.upper(), 'joseph'.upper()])
scores.extend([60,65,40])


print('====================='*3)


print(students)
print(scores)

#method 3. pop() - removes an item from the end of a list/an index position of a list

students.pop()
students.pop(1)
scores.pop()
scores.pop(1)

print('====================='*3)

print(students)
print(scores)


 # there are various other methods to list and other data structures, practice as you learn


classA = ['noya', 'dinma', 'audrey', 'dan', 'kele']
classB = ['joshua', 'isaac', 'joseph', 'chidozie', 'chidera']

student_names = classA + classB

print('====================='*3)
print(student_names)