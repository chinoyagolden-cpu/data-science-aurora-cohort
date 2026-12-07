#total income calculation

bonus_threshold = 100000
commission_rate_threshold = 40/100

name = print(input("what is your name?: ").split(sep = " ")[-1])
salary = float(input("what is your salary in dollars?: "))
bonus = float(input("what is your bonus in dollars?: "))
commission_rate = float(input("what is your commission rate?: "))


total_income = salary + bonus + (salary * commission_rate)

print(f"Your total compensation is: {total_income} dollars")

# using coditional statement to prevent exceeding any of the thresholds

if bonus <= bonus_threshold and commission_rate <= commission_rate_threshold:
    print(f"Your total compensation is: {total_income} dollars")
else: 
    print("Your bonus or commission rate exceeds the threshold. Please check your inputs.")

