# Write a Python program to check if a given number is positive or negative.

num=-9
if num>0:
    print("positive number")
elif num<0:
    print("negative number")
else:
    print("its zero")

# Write a program to check if a number is even or odd.

num=5
if num&1==0:
    print("even number")
else:
    print("odd number")


# Write a program to check whether a person is **eligible to vote** (age ≥ 18).  

age=int(input("enter your age:"))
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible for vote")

# Write a program to find the largest of two numbers.

num1=10
num2=20
if num1>num2:
    print(f"{num1} is largest")
else:
    print(f"{num2} is largest")
   

# Write a program to check if a number is divisible by 5.

num=35
if num%5==0:
    print("number divisible by 5")
else:
    print("number not divisible by 5")

# Write a program to check if a number is divisible by both 3 and 5.

n=15
if n%3==0 and n%5==0:
    print("number is divisible by both 3 and 5")
else:
    print("number is not divisible by both 3 and 5")

# Write a program to find the largest of three numbers using if-elif-else.

num1=6
num2=5
num3=9
if num1>num2 and num1>num3:
    print(f"{num1} is largest number")
elif num2>num1 and num3>num2:
    print(f"{num2} is largest number")
else:
    print(f"{num3} is largest number")

# Write a program to check if a year is a leap year.

year=int(input("enter a year:"))
if (year%400==0) or (year%4==0 and year%100!=0):
    print("it is a leap year")
else:
    print("it is not a leap year")

# Write a program to display the grade of a student based on marks:

marks=55
if marks>=90:
    print("grade A")
elif marks>=75:
    print("grade B")
elif marks>=50:
    print("grade C")
else:
    print("fail")

# Write a program to check if a character entered by the user is a vowel or consonant.

char=input("enter a character:").lower()
if char in["a","e","i","o","u"]:
    print("vowel")
else:
    print("consonant")


# Write a program to accept a username and password and check if both are correct.

username="sharanya"
password=1234
if username=="sharanya" and password==1234:
    print("login successfully")
else:
    print("password in correct!!! please enter correct password")


# Write a program to check whether a given number is prime or not.

num=int(input("enter a number:"))
if num<=1:
    print(f"{num} is not a prime number")
else:
    is_prime=True
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
        print("it is prime number")
    else:
        print("not a prime number")

# Write a program that takes a day number (1–7) and prints the corresponding day name (1=Monday, 2=Tuesday, …).

day=int(input("enter a day(1-7):"))
if day==1:
    print("monday")
elif day==2:
    print("tuesday")
elif day==3:
    print("wednesday")
elif day==4:
    print("thursday")
elif day==5:
    print("friday")
elif day==6:
    print("saturday")
elif day==7:
    print("sunday")
else:
    print("please enter number 1-7 only")

# Write a program to check if a number is positive, negative, or zero. 

num=int(input("enter a number:"))
if num>0:
    print("it is a positive number")
elif num<0:
    print("it is negative number")
else:
    print("it is zero")


# Write a program to calculate the electricity bill:
# First 100 units → ₹5 per unit
# Next 100 units → ₹7 per unit
# Above 200 units → ₹10 per unit

units=int(input("enter the number of electricity units consumed:"))
bill=0
if units<=100:
    bill=units*5
elif units<=200:
    bill=(100*5)+((units-100)*7)
else:
    bill=(100*5)+(100*7)+((units-200)*10)

print("total electricity bill:",bill)