#loops

def main():
    value = float(input('enter your score here: '))
    print(grade_cummulator(value))

def grade_cummulator(score: float):

    if score >= 75:
        return 'grade A'
    elif score >= 60:
        return 'grade B'
    elif score >= 50:
        return 'grade c'
    elif score >= 40:
        return 'grade D'
    else:
        return 'grade F'

main()