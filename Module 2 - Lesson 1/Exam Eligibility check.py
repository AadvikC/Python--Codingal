medicalcause=input("Enter Y for a medical cause, or else enter N") 
if medicalcause == "Y":
    print("You are allowed")
else:
    Attendance=int(input("Enter your number"))
    if Attendance >= 75:
        print("You are allowed")
    else:
        print("You are not allowed")