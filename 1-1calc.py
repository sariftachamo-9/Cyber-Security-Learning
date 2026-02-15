print("Welcome to Calc ")

print("Enter the values for the Calculation")

a= int(input("enter value of a:="))
b= int(input("enter the value of b:="))

input_choice = int(input("1. add \n 2. sub \n 3. mul\n 4. div \n 5. mod"))
#for the selection
if(input_choice == 1):
	add= a+b
	print("added value is:", add)
	

elif(input_choice == 2):
    sub= a-b
    print("subtracted value is:",sub)      

elif(input_choice == 3):
    mul= a*b
    print("multiplied value is:", mul)

elif(input_choice == 4):
    div= a/b
    print("divided value is:", div)

elif(input_choice == 5):
    mod= a%b
    print("modulus value is:", mod)

else:
    print("invalid input")




