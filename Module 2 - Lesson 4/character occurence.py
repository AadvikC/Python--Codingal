string=input("Enter the string")
char=input("Enter the character")
i=0
count=0
while i<len(string):
    if string[i]==char:
        count+=1
    i=i+1
print("The letter",char,"occurs", count,"times in", string)
