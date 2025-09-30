# Create two variables: x=10 ,y=3.5 Print their sum.Print the type of each variable.

'''x=10
y=3.5
print(x+y)
print(type(x))
print(type(y))'''

# Swap two numbers without using a third variable.
'''a=5
b=7
a,b=b,a
print("a=",a)
print("b=",b)'''


# Take a user’s name and age as input, then print a message in this format:
# Hello <name>, you are <age> years old.
'''name=input("enter your name:")
age=int(input("enter your age:"))

print(f"hello {name},you are {age} years old")'''


# Write a program to check if a number is even or odd.

'''num=7
if num&1==0:
    print("even")
else:
    print("odd")'''

'''num=7
if num%2==0:
    print("even")
else:
    print("odd")'''


# Find the remainder when 123 is divided by 7.

'''a=123
b=7
print(123%7)'''

# Write a program that calculates Simple Interest (SI).

'''p=1000
r=5
t=2
si=(p*r*t)/100
print(si)'''

# Take a number as input. Print whether it is Positive, Negative, or Zero.

'''num=-3
if num>0:
    print("positive")
elif num<0:
    print("negative")
else:
    print("zero")
'''
# Write a program to check if a given year is a leap year.

'''year=int(input("enter a year:"))

if year%400==0 or (year%4==0 and year%100!=0):
    print("leap year")
else:
    print("not a leap year")'''

# Accept 3 numbers from the user and print the largest one.

'''n1=int(input("enter first number:"))
n2=int(input("enter second number:"))
n3=int(input("enter third number:"))

if n1>n2 and n1>n3:
    print("largest number",n1)
elif n2>n1 and n2>n3:
    print("largest number",n2)
else:
    print("largest number",n3)

print("largest number",max(n1,n2,n3))'''

# Print numbers from 1 to 50 using a for loop.

'''for i in range(1,51):
    print(i,end=" ")'''

# Print the multiplication table of 7 (from 1×7 to 10×7) using a for loop.

'''num=7
for i in range(1,11):
    print(f"{num}x{i}={num*i}")'''

# Reverse a number using a while loop.

'''num=1234
rev=0
while num>0:
    ld=num%10
    rev=rev*10+ld
    num=num//10
print(rev)'''

# Reverse a string without using slicing ([::-1]).

'''str1="python"
rev=""
for char in str1:
    rev=char+rev
print(rev)

rev1=""
for char in range(len(str1)-1,-1,-1):
    rev1+=str1[char]
print(rev1)'''

# Count the number of vowels in a given string.

'''str1="hello world"
count=0
for char in str1:
    if char in ['a','e','i','o','u']:
        count+=1
print(count)


str2="hello world good morning".lower()
count1=0
for i in str2:
    if i in'aeiou':
        count1+=1
print(count1)'''

# Check if a given string is a palindrome (reads the same forward and backward).

'''str1=input("enter a string:")
rev=""
for char in str1:
    rev=char+rev
if(rev==str1):
    print("palindrome")
else:
    print("not a palindrome")

rev1=""
for i in range(len(str1)-1,-1,-1):
    rev1+=str1[i]
if(rev1==str1):
    print("palindrome")
else:
    print("not a palindrome")

if str1==str1[::-1]:
     print("palindrome")
else:
    print("not a palindrome")'''


# Create a list of 5 numbers. Print the maximum and minimum values.

'''li=[3,7,2,9,5]
print(max(li))
print(min(li))
'''

# Remove duplicates from a list.

'''li1=[1, 2, 2, 3, 4, 4, 5] 
li2=[]
for i in li1:
    if i not in li2:
        li2.append(i)
print(li2)

li3=list(set(li1))
print(li3)
'''

# Accept 5 names from the user, store them in a list, and print them in sorted order.

'''names=[]
for i in range(5):
    name=input(f"enter name {i+1}:")
    names.append(name)
names.sort()
print("sorted names:",names)'''

# Create a tuple of 5 numbers. Then try to change one element of the tuple and observe what happens.

'''tpl=(1,2,3,4,5)
tpl[2]=10
print(tpl)'''


'''t=(1,2,3,4,5)
temp=list(t)
temp[2]=10
t=tuple(temp)
print(t)'''

# Find the union and intersection of two sets:

set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set=set1|set2
print("union:",union_set)

intersction_set=set1&set2
print("intersection:",intersction_set)