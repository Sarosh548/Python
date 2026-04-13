# check num is even or odd

num=float(input("Enter a number : "))
if(num%2==0):
    print("Number is even")
else:
    print("number is odd")


# find the greater of 3 number or no by user

num1=float(input("enter 1st number "))
num2=float(input("enter 2nd number "))
num3=float(input("enter 3rd number "))

if(num1>=num2 and num1>=num3):
    greatest=num1
elif(num2>=num1 and num2>=num3):
    greatest=num2
else:
    greatest=num3

print("Greatest number by user is :",greatest)



#check if num is multiply by 7 or not

number=float(input("enter a number : "))
if(number%7==0):
    print("number is multiply by 7")
else:
    print("number is not multiply by 7")



