# BMI Calculator Program in Python

# Taking user input for height and weight
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))

# Calculating BMI
bmi = weight / (height ** 2)

# Displaying the BMI result
print("\nYour Body Mass Index (BMI) is:", round(bmi, 2))

# Checking BMI category
if bmi < 18.5:
    print("Category: Underweight")
elif 18.5 <= bmi < 24.9:
    print("Category: Normal weight")
elif 25 <= bmi < 29.9:
    print("Category: Overweight")
else:
    print("Category: Obesity")
