# BMI calculation using the if else statement

mass = float(input("INSERT YOUR MASS IN KG: "))
height = float(input("INSERT YOUR HEIGHT IN METERS: "))

BMI = round(mass/(height**2), 3)

print(f"your bmi is: {BMI}")

if BMI < 18:
    print(f"your bmi is {BMI} therefore you are underweight")
else:
    if BMI >= 18 and BMI < 25:
        print(f"your bmi is {BMI} therefore you are normal weight")
    else:
        if BMI >= 25 and BMI < 30:
            print(f"your bmi is {BMI} therefore you are overweight")
        else:
            if BMI >= 30 and BMI < 35:
                print(f"your bmi is {BMI} therefore you are obese")
            else:
                print(f"your bmi is {BMI} therefore you are clinically obese")
