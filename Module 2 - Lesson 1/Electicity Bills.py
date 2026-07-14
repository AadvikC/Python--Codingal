units=int(input("Enter your number of units of electicity consumed."))
if units < 50:
    amount=2.60*units
    tax=25
elif units <= 100:
    amount=2.60*50+((units-50)*3.25)
    tax=35
elif units <= 200:
    amount=2.60*50+((units-50)*3.25)+(units-100)*5.26
    tax=45
else:
    amount=2.60*50+((units-50)*3.25)+(units-100)*5.26+(units-200)*8.45
    tax=75
total= amount+tax
print(total)