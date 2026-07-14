rows = int(input("Enter the rows"))
number = 1
for i in range(rows):
    for j in range(1,i+1):
        print(number,end=" ")
        number=number+1
    print()