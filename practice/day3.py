# Print all numbers from 1 to 100 using a for loop. 

'''for i in range(1,101):
    print(i)'''


# Write a program to print the sum of the first n natural numbers. (n*n+1/ 2) 
'''n=int(input("enter a number:"))
sum_n=0
for i in range(1,n+1):
    sum_n+=i
print("The sum of the first",n,"natural numbers is:",sum_n)
'''

# Print all even numbers between 1 and 50 using a while loop. 
'''for i in range(1,51):
    if i%2==0:
        print(i)

# while
i=1
while i<=50:
    if i%2==0:
        print(i ,end=" ")
    i+=1'''


# Write a program to display the multiplication table of a given number. First 20
'''num=int(input("enter a number:"))
for j in range(1,21):
        print(f"{num}*{j}={num*j}")
'''

# Reverse a number using a while loop. Also can we get the sum of all the digits.

num=12345
sum=0
rev=0
while(num>0):
    ld=num%10
    sum+=ld
    rev=rev*10+ld
    num=num//10
print("sum of digits:",sum)
print("reversed number:",rev)


# Write a program to count the number of digits in a given number using a while loop. 

num1=123456
count=0
while num1>0:
    ld=num1%10
    count+=1
    num1=num1//10
print(count)


# Write a program that keeps asking the user to enter numbers until they enter a negative number. Use a while loop.

while True:
    number=int(input("enter your number:"))
    if number<0:
        print("your enterd a negative number.program stoped")
        break
    else:
        print("your entered number:",number)


# Print the first 10 terms of the Fibonacci series using a for loop. 

n=10
a=0
b=1

print("fibonacci series:")
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b


# Check if a given number is a prime number using a for loop. 

