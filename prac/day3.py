# Q1. Print numbers from 1 to 10 using a for loop.

for i in range(1,11):
    print(i)

# Q2. Print all even numbers from 1 to 20 using a for loop.

for i in range(1,21):
    if i%2==0:
        print(i)

#Q3. Print numbers from 10 down to 1 using a for loop.

for i in range(10,0,-1):
    print(i) 

# Q4. Print the sum of numbers from 1 to 50 using a for loop.

sum=0
for i in range(1,51):
    sum+=i
print("sum of numbers from 0 to 50:",sum)

# Q5. Print all odd numbers from 1 to 30 using a while loop.

n=1
while n<30:
    if n%2!=0:
        print(n)
    n+=1


# Q6. Print the factorial of a number using a for loop.

n=int(input("enter a number:"))
factorial=1
for i in range(1,n+1):
    factorial*=i
print(f"factorial of {n} is:",factorial)


# Q7. Print the multiplication table of a number using a for loop.

n=int(input("enter a number:"))
for i in range(1,11):
    print(f"{n}x{i}={n*i}")

# Q8. Print the sum of all numbers divisible by 3 from 1 to 100 using a for loop.

sum=0
for i in range(1,101):
    if i%3==0:
        sum+=i
print("sum of all numbers divisible by 3 from 1 to 101:",sum)


# Q9. Print the first 10 numbers of the Fibonacci series using a for loop.

a=0
b=1
for i in range(10):
    print(a)
    a,b=b,a+b

# Q10. Print all prime numbers between 1 and 50 using a loop.

for i in range(2,51):
    is_prime=True
    for j in range(2,int(i**0.5)+1):
        if i%j==0:
            is_prime=False
            break
    if is_prime:
        print(i)

# Q11. Print the sum of all even numbers from 1 to 100 using a loop.

sum=0
for i in range(2,101,2):
    sum+=i
print("sum of all even numbers from 1 to 100:",sum)


sum=0
for i in range(1,101):
    if i%2==0:
        sum+=i
print("sum of all even numbers from 1 to 100:",sum)


# Q12. Print the reverse of a given number using a while loop.

num=int(input("enter a number:"))
rev=0
while num>0:
    ld=num%10
    rev=rev*10+ld
    num=num//10
print(rev)


# Q13. Print a pattern using nested loops:


for i in range(1,6):
    print("*"*i)

for i in range(1,6):
    star=""
    for j in range(i):
        star+="*"
    print(star)


# Q14. Count the number of digits in a number using a while loop.

num=int(input("enter a number:"))
count=0
while num>0:
    ld=num%10
    count+=1
    num=num//10
print("count of digits:",count)


# Q15. Find the sum of the digits of a number using a while loop.

num=int(input("enter a number:"))
sum=0
while num>0:
    ld=num%10
    sum+=ld
    num=num//10
print("sum of the digits:",sum)