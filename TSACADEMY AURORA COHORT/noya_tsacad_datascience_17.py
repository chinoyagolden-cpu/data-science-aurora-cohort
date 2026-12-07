# Data structures cont'D
#Tupples (): tuple is immutable - mostly used for immutable data


states = ('abia', 'enugu', 'imo', 'lagos', 'anambra')

# to be able to edit a tuple, you have to convert to list first


students = ['NOYA', 'DINMA', 'AUDREY', 'DAN', 'KELE']
scores = [50, 78, 64, 65, 90]
good_scores = [60, 70, 80, 90]

for i in zip(students, scores, good_scores): #zip list to get a tuple result of 2 or more list
    print(i)

for i in enumerate(students): #enumerate list to get a tuple result with index
    print(i)

#dictionary: key-value pair, mutable, unordered, denoted by {} i.e {'word': 'definition'}
# A dictionary is a collection which is unordered, changeable and indexed. In Python dictionaries are written with curly brackets, and they have keys and values.

students_log = {
    'name': ['Ada', 'Chidi', 'Chioma', 'Noya', 'Praise', 'Emeka', 'Goodness'],
    'score': [10, 20, 30, 40, 50, 60, 70],
    'state': ['Abia', 'Enugu', 'Imo', 'Lagos', 'Anambra', 'Benue', 'Cross River']

}

student_ID = {'name': 'Adaobi',
              'score': 70,
              'state': 'enugu'
              }

print(student_ID)

print(students_log)

print(students_log['name']) #accessing a value in a dictionary using key

print(students_log.keys)

print(students_log.values)
