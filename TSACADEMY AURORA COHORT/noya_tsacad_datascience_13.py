# while loop cont'd

def main():
    target = 500
    dailysavings = 10
    days = days_to_target(target, dailysavings)

    print(f'chinoya hit her target in {days} days')


def days_to_target(target, dailysavings):
    saved = 0
    days = 0

    while saved < target:
        days += 1 # also same as days = days + 1
        saved += dailysavings
        print(f"Day {days}: ${saved}, ")
    return days    

main()

