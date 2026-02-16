height = float(input("enter the height in cm: "))
weight = float(input("enter your weight in kg: "))
bmi = weight / (height/100)**2

print("YOUR BMI IS:", bmi)

if bmi <= 18.4:
    print("you are underweight")
elif bmi <= 24.9:
    print("you are healthy")
elif bmi <= 29.9:
    print("you are overweight")
elif bmi <= 34.9:
    print("you are significantly overweight")
elif bmi <= 39.9:
    print("you are obese")
else:
    print("you are very obese consult a doctor")
    
