# Write a Python program to check whether a given number is even or odd.

'''num=int(input("enter a number:"))
if num%2==0:
    print("it is an even number")
else:
    print("it is an odd number")

'''

# Write a Python program to find the largest of three numbers entered by the user.

'''num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))
if num1>num2 and num1>num3:
    print(f"{num1} is largest number")
elif num2>num1 and num2>num3:
    print(f"{num2} is largest number")
else:
    print(f"{num3} is largest number")



num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))

largest=max(num1,num2,num3)
print(f"{largest} is the largest number")
'''

# Write a Python program that prints the multiplication table of a given number.

# number=int(input("enter a number:"))
# for i in range(1,11):
#     print(f"{number}X{i}={number*i}")


# Write a Python program to reverse a string without using slicing ([::-1]).

'''str=input("enter a word:")
rev=""
for char in str:
    rev=char+rev
print(rev)
'''

# Write a Python program to count the number of vowels in a given word.

'''word=input("enter a word:").lower()
count=0
for char in word:
    if char in ['a','e','i','o','u']:
        count+=1
print(count)'''


# Write a Python program that keeps taking numbers from the user until they enter 0. Then, print the sum of all numbers entered.

'''sum=0
while True:
    n=int(input("enter a number:"))
    if n==0:
        break
    sum+=n
print("the sum of all numbers:",sum)
'''

# Write a Python program to check if a given string is a palindrome.

'''str1=input("enter a string:")
rev=""
for char in str1:
    rev=char+rev
if rev==str1:
    print("it is palindrome:")
else:
    print("it is not palindrome")

'''

str1="madam"
rev=""
i=len(str1)-1
while (i>=0):
    rev+=str1[i]
    i-=1
print(rev)

# Write a Python program to print the first 10 prime numbers.

'''count=0
num=2
while count<10:
    is_prime=True
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
        print(num,end=" ")
        count+=1
    num+=1'''



'''def is_prime(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
count=0
num=2
while count<10:
    if is_prime(num):
        print(num,end=" ") 
        count+=1
    num+=1'''


# Write a Python program to print the first n terms of the Fibonacci series.

'''
num=int(input("enter a number:"))
a=0
b=1
for i in range(num):
    print(a,end=" ")
    a,b=b,a+b
'''

# Write a Python program to find the second largest number in a list.
# list1=[1,2,5,8,9,5]
# unique_numbers=set(list1)
# largest=max(unique_numbers)
# unique_numbers.remove(largest)
# second_largest=max(unique_numbers)

# print("second largest number is :",second_largest)



# Write a Python program to remove all duplicate elements from a list.


# output in set

'''li1=[1, 2, 2, 3, 4, 4, 5]  
unique_numbers=set(li1)
print(unique_numbers)


li2=[1, 2, 2, 3, 4, 4, 5]  
unique_numbers=[]
for num in li2:
    if num not in unique_numbers:
        unique_numbers.append(num)
print(unique_numbers)'''

# Write a Python program that, given a list of integers, separates the even and odd numbers into two different lists.

'''list1=[1,2,3,4,5,6]
list2=[]
list3=[]
for i in list1:
    if i%2==0:
        list2.append(i)
    else:
        list3.append(i)
print(list2)
print(list3)


list4=[1,2,3,4,5,6]
evens=[x for x in list4 if x%2==0]
odds=[x for x in list4 if x%2!=0]
print(evens)
print(odds)'''

# Write a simple calculator in Python using functions that can add, subtract, multiply, and divide two numbers.

'''def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multipy(a,b):
    return a*b
def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "error!! division by zero"


num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
operation=input("enter operation(+,-,*,/):")

if operation=='+':
    print("result:",add(num1,num2))
elif operation=='-':
    print("result:",subtract(num1,num2))
elif operation=='*':
    print("result:",multipy(num1,num2))
elif operation=='/':
    print("result:",divide(num1,num2))
else:
    print("invalid operator please enter correct operator")

'''
# Write a Python program to check if two strings are anagrams.

'''str1=input("enter first string:")
str2=input("enter second string:")
if sorted(str1)==sorted(str2):
    print("anagrams")
else:
    print("not anagrams")'''


# Write a Python program to count the frequency of each word in a given sentence.

'''sentence=input("enter a sentence:").lower()
words=sentence.split()

for word in set(words):
    print(word , ":",words.count(word))'''

# Write a Python program to find all prime numbers in a given range.
'''for i in range(10,51):
    if i>1:
        is_prime=True
        for j in range(2,int(i**0.5)+1):
            if i%j==0:   
                is_prime=False
                break
        if is_prime:
            print(i,end=" " )   '''  
    


