amount=int(input("enter the amount to withdraw"))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print(f"number of 100 pound notes are{note1},number of 50 pound notes are{note2},number of 10 pound notes are{note3}")