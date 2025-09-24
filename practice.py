#  Write a Python program to swap two numbers without using a third variable.
'''
a=3
b=6
a,b=b,a
print(a)
print(b)

# Write a Python program to check whether a given number is even or odd.
n=int(input("enter a number:"))
if n%2==0:
    print("it is a even number")
else:
    print("it is a odd number")

# Take user input for name and age.
from datetime import datetime
name=input("enter your name:")
age=int(input("enter your age:"))
current_year=datetime.now().year
year=current_year+(100-age)
print(f"hello {name}, you will turn in {year}")


str="python is awesome"
count1=0
count2=0
for char in str.lower():
    if char.isalpha():
        if char in ['a','e','i','o','u']:
            count1+=1
        else:
            count2+=1
print("vowels:",count1)
print("consonants:",count2)


# Write a Python program to reverse a string without using slicing ([::-1]).
str="python"
rev=""
for char in str:
    rev=char+rev
print(rev)


# Write a Python program to check if a string is a palindrome.
word="racecar"
rev=""
for char in word:
    rev=char+rev
if rev==word:
    print("it is a palindrome string")
else:
    print("it is not a palindrome string")

# using slicing
word="Racecar".lower()
if word==word[::-1]:
     print("it is a palindrome string")
else:
    print("it is not a palindrome string")


# Write a Python program to find the largest and smallest number in a list.
lst=[22,3,65,78,32]
print("largest:",max(lst))
print("smallest:",min(lst))

# without built-in functions
ln=lst[0]
sn=lst[0]
for num in lst:
    if num > ln:
        ln=num
    if num<sn:
        sn=num
print("largest:",ln)
print("smallesr",sn)

# Write a Python program to convert a list of tuples into a dictionary.
num=[1,2,3,2,4,3,5,1,6,8,9,2,4,1]
list=[]
for i in num:
    if i not in list:
        list.append(i)
print("original list",num)
print("list without duplicatees ",list)

list1=[(1,'a'),(2,'b'),(3,'c')]
dictionary=dict(list1)
print(dictionary)
dict={}
for key,value in list1:
    dict[key]=value
print(dict)
'''

# Write a Python program to count the frequency of each word in a string using a dictionary.
text = "python is easy and python is powerful"
words = text.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word Frequency:", frequency)

