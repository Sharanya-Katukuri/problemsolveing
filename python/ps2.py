# # 1. Check Even or Odd
# number=int(input("enter a number:"))
# if number%2==0:
#     print("Even Number")
# else:
#     print("Odd Number")

# # 2. Divisible by 5 but Not by 10

# num=int(input("enter a number:"))
# if num%5==0 and num%10!=0:
#     print("satisfy")
# else:
#     print("Not satisfy")

# # 3. Biggest Among Two Numbers

# a=int(input("enter first number:"))
# b=int(input("enter second number:"))
# if a>b:
#     print(f"Biggest is:{a}")
# else:
#     print(f"Biggest is:{b}")

# # 4. Smallest Among Two Numbers
# a=int(input("enter first number:"))
# b=int(input("enter second number:"))
# if a<b:
#     print(f"Smallest is:{a}")
# else:
#     print(f"smallest is:{b}")

# # 5. Divisible by 2, 3, and 6
# num=int(input("enter a number:"))
# if num%2==0 and num%3==0 and num%6==0:
#     print("satisfy")
# else:
#     print("Not satisfy")

# # 6. Voting Eligibility
# age=int(input("enter the age:"))
# if age>=18:
#     print("Eligible to vote")
# else:
#     print("Not Eligible to vote")

# # 7. Student Pass/Fail Based on All Subjects >= 35
# maths=int(input("enter the maths marks:"))
# physics=int(input("enter the physics marks:"))
# chemistry=int(input("enter the chemistry marks:"))
# if maths>=35 and physics>=35 and chemistry>=35:
#     print("pass")
# else:
#     print("fail")

# # 8. Student Pass if Passed Any One Subject (>= 35)

# maths=int(input("enter the maths marks:"))
# physics=int(input("enter the physics marks:"))
# chemistry=int(input("enter the chemistry marks:"))
# if maths>=35 or physics>=35 or chemistry>=35:
#     print("pass")
# else:
#     print("fail")

# # 9. Student Pass if Passed Any Two Subjects

# maths=int(input("enter the maths marks:"))
# physics=int(input("enter the physics marks:"))
# chemistry=int(input("enter the chemistry marks:"))
# if (maths>=35 and physics>=35 ) or (physics>=35 and chemistry>=35) or (chemistry>=35 and maths>=35):
#     print("Pass")
# else:
#     print("fail")

# # 10. Biggest Among Three Numbers
# a=int(input("enter first number:"))
# b=int(input("enter second number:"))
# c=int(input("enter third number:"))
# if a>b and a>c:
#     print("Biggest is:",a)
# elif b>c and b>a:
#     print("Biggest is:",b)
# else:
#     print("Biggest is:",c)


# # 11. Smallest Among Three Numbers
# a=int(input("enter first number:"))
# b=int(input("enter second number:"))
# c=int(input("enter third number:"))
# if a<b and a<c:
#     print("Smallest is:",a)
# elif b<c and b<a:
#     print("Smallest is:",b)
# else:
#     print("Smallest is:",c)


# # 12. Perfect Square or Not
# num=int(input("enter a number:"))
# if num>=0:
#     sqrt=int(num**0.5)
#     if sqrt*sqrt==num:
#         print("Perfect square")
#     else:
#         print("Not perfect square")
# else:
#     print("Negative numbers cannot be perfect squares")


# import math
# num=int(input("Enter a number:"))
# sqrt_val=int(math.sqrt(num))
# if sqrt_val*sqrt_val==num:
#     print("Perfect square")
# else:
#     print("Not a perfect square")


# 13. Cars Required for Members (Max 5 per car)
members=int(input("Enter number of members:"))
if members%5==0:
    cars=members//5
else:
    cars=(members//5)+1
print(f"Cars needed={cars}")

# 14. Second Biggest Among Three Numbers
a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
if (a>b and a<c) or (a>c and a<b):
    print(f"second biggest number is:{a}")
elif (b>a and b<c) or (b>c and b<a):
    print(f"second biggest number is:{b}")
else:   
    print(f"second biggest number is:{c}")

# 15. Leap Year or Not
year=int(input("enter a year:"))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("Leap year")
else:
    print("Not leap year")

    