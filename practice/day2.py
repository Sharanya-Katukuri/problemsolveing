# 1)a or b which is bigger

a=6
b=8
if a>b:
    print ("a is bigger than b")
else:
    print("b is bigger than a")


# 2) a or b or c which is bigger.

a=5
b=8
c=9
if a>b and a>c:
    print(" a is bigger")
elif b>a and b>c:
    print("b is bigger")
else:
    print("c is bigger")


# 4)Wap to find a number is even or odd

num=15
if num%2==0:
    print("it is an even number")
else:
    print("it is an odd number")

# 3)Wap to find Leap Year

year=2024
if year%400==0 or year%4==0 and year!=100:
    print("it is an leap year")
else: 
    print("it is not a leap year")

# 4) Write a program to check if a given number is positive, negative, or zero. 

num=int(input("enter a number:"))
if num==0:
    print("it is zero")
elif num<0:
    print("it is negative number")
else:
    print("it is positive number")

# 5) Check if a person is eligible to vote (age >= 18). 

age=int(input("enter your age:"))
if age>=18:
    print("person eligible to vote")
else:
    print("person not eligible to vote")


# 6) Print "Pass" if a student scores more than 40 marks; otherwise, print "Fail." 


marks=40
if marks>=40:
    print("pass")
else:
    print("fail")


# 7) Write a program to display the day of the week based on a number input (1 for Monday, 2 for Tuesday, etc.).

day=int(input("enter a number from 1 to 7:"))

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
    print("invalid input enter 1 to 7 only")


# 8) Implement a simple calculator to perform addition, subtraction, multiplication, and division.


a=int(input("enter a value:"))
b=int(input("enter b value:"))
operator=input("enter operator:")
if operator=='+':
    print("addition:",a+b)
elif operator=='-':
    print("subtraction:",a-b)
elif operator=='*':
    print("multiplication:",a*b)
elif operator=="/":
    if b!=0:
        print("division:",a/b)
    else:
        print("a number not division by zero not allowed")
else:
    print("invalid output")


# 9) Write a program to classify a character entered by the user as a vowel, consonant, or neither. 

character=input("enter a character:")

if len(character)!=1:
    print("enter single character only")
elif character.lower() in ['a','e','i','o','u']:
    print("it is vowels")
elif character.isalpha():
    print("it is consonant")
else:
    print("It is neither a vowel nor a consonant.")

# 10) Calculate the grade of a student based on the marks they score: 1. 90-100: Grade A 2. 80-89: Grade B 3. 70-79: Grade C 4. <70: Fail. 
marks1=int(input("enter marks:"))
if marks1>=90:
    print("grade A")
elif marks1>=80:
    print("grade B")
elif marks1>=70:
    print("grade C")
else:
    print("fail")


# 11) Write a program to check if three sides length form a valid triangle

a=int(input("enter first side:"))
b=int(input("enter second side:"))
c=int(input("enter third side:"))

if (a+b>c) and (a+c>b) and (b+c>a):
    print("its form a valid triangle")
else:
    print("it not form a valid triangle")