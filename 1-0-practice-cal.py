print("Welcome to Python for Calculation")

print("Enter the value for a and b for calculation")
a = float(input("Enter the value for a:"))
b = float(input("Enter the value for b:"))

#for calculation
print("Enter your choice:\n1.add \n2.sub \n3.mul \n4.div \n5.mod")
User_choice=int(input("Enter Choice for Calculation:"))

if(User_choice== 1):
    add = a+b
    print("Added o/p is:",add)

elif(User_choice== 2):
    sub= a-b
    print("Subtracted o/p is:",sub)

elif(User_choice ==3):
    mul = a*b
    print("Multiplied o/p is:",mul)

elif(User_choice == 4):
    div = a/b
    print("divied o/p is:",div)

elif(User_choice == 5):
    mod =a%b
    print("reminder value is:",mod)

else:
    print("Your input data is invalid, Try again")

    #tkinter->connectionto GUI