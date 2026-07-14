h=int(input("enter your height"))
g=int(input("enter your weight"))
bmi=g/(h/100)**2
if bmi <=18.4:
    print("you are underweight.")
elif bmi <=24.9:
    print("you are healthy.")
elif bmi<=29.9:
    print("You are overweight.")
elif bmi<=34.9:
    print("You are severely overweight.")
elif bmi<=39.9:
    print("You are obese.")
else:
    print("you are severely obese.")