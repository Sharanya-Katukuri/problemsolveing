#1. Swap two numbers without using a third variable
a=10
b=15
a=a+b
b=a-b
a=a-b
print("a:",a)
print("b:",b)

#2.Write a Python program to take input from the user and display it.
name=input("enter name:")
print(f"hello {name}")

#3.How to check the type of variable in Python?
a=3
b=4.5
print(type(a))
print(type(b))

#4.Convert temperature from Celsius to Fahrenheit.
celsius=27
fahrenheit=(9/5*celsius)+32
print(f"{celsius} is equal to {fahrenheit}")

#5.Write a program to calculate the area of a circle.
radius=6
pi=3.141
area=pi*(radius**2)
print("area of the circle:",{area})

#6.Write a program to convert string to list.
str1="123456789"
print(list(str1))

#7.Convert a float to int without using int() function.
import math
num1=567.45
print(math.trunc(num1))

#8.Take input of 5 numbers from user and store them in a list.
lst=[]
for i in range(5):
    lst.append(int(input("enter number:")))
print(lst)

#9.Write a program to reverse a number.
number=12345
rev=0
while number>0:
    ld=number%10
    rev=rev*10+ld
    number=number//10
print(rev)

#10.Write a Python program to check if a string is a palindrome.
str2="racecar"
rev2=""
for char in str2:
    rev2=char+rev2
if(rev2==str2):
    print("string is palinderome")
else:
    print("string is not palindrome")

#11.Count the number of vowels in a given string.
str3="sharanyaharishramulavanya"
count=0
for char in str3:
    if char in ["a","e","i","o","u"]:
        count+=1
print("number of vowels in a given string:",count)

#12.Remove all spaces from a string.
str4=" s h a r a n y a "
no_space=str4.replace(" ","")
print(no_space)

#13.Write a program to check if two strings are anagrams.
str5="silent"
str6="listen"
if sorted(str5)==sorted(str6):
    print("two strings are anagrams")
else:
    print("two strings are not anagrams")


#14.Replace all vowels with * in a string.
word="sharanyaharish"
restr=""
for char in word:
    if char in ("a","e","i","o","u"):
        restr+="*"
    else:
        restr+=char
print(restr)

#15.Check whether a number is prime or not.
num5=int(input("enter a number:"))
isprime=True
if num5<=1:
    print("please enter greter than 1")
else:
    for i in range(2,num5):
        if(num5%i==0):
            isprime=False
            break
if(isprime):
    print("it is a prime number")
else:
    print("it is not a prime number")


#16.Find all perfect numbers between 1 to 100.
def perfect(num):
    sum=0
    for i in range(1,num):
        if(num%i==0):
            sum+=i
    if(sum==num):
        return True
    else:
        return False
lst1=[x for x in range(1,101) if perfect(x)]
print("all perfect numbers from 1 to 100:",lst1)

#17.Print the Fibonacci sequence up to n terms.
num=int(input("enter a number:"))
a=0
b=1
count=0
while count<num:
    print(a)
    temp=a+b
    a=b
    b=temp
    count+=1
#18.Generate multiplication table of a number.
num=int(input("enter a number:"))
for i in range(1,11):
    print(f"{num}X{i}={num*i}")
    
#19.print next 5 prime numbers
def next5primes(start):
    primes=[]
    num=start+1
    while len(primes)<5:
        if num>1:
            for i in range(2,num):
                if num%i==0:
                    break
            else:
                primes.append(num)
        num+=1
    return primes
start_num=int(input("enter a number:"))
print("next 5 prime numbers are:",next5primes(start_num))











