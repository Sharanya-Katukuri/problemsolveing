# # 1. Print Numbers from 1 to n
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     print (i,end=" ")
# print("\n")

# # 2. Print Numbers from m to n
# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# for i in range(m,n+1):
#     print(i,end=" ")

# print("\n")

# # 3. Print Numbers from n to 1 in Reverse
# n=int(input("enter a number:"))
# for i in range(n,0,-1):
#     print(i,end=" ")
# print("\n")

# # 4. Print Numbers from n to m in Reverse
# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# for i in range(m,n-1,-1):
#     print(i,end=" ")
# print("\n")

# # 5. Sum of n Natural Numbers
# n=int(input("enter a number:"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(f"sum of {n} Natural Numbers: {sum}")

# # 6. Factorial of a Number
# n=int(input("enter a number:"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(f"Factorial of {n} is:{fact}")

# # 7. Sum of m to n Numbers
# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# sum=0
# for i in range(m,n+1):
#     sum+=i
# print(f"sum of all numbers from {m} to {n}:{sum}")

# 8. Product of m to n Numbers
# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# sum=1
# for i in range(m,n+1):
#     sum*=i
# print(f"product of all numbers from {m} to {n}:{sum}")

# 9. Print Factors of a Number
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i,end=" ")

# # 10. Count of Factors
# n=int(input("enter a number:"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# print(count)

# # 11. Prime Number Check

# # method-1
# n=int(input("enter a number:"))
# if n<=1:
#     print("please enter a number greater than 1")
# else:
#     for i in range(2,n):
#         if(n%i==0):
#             print("it is not a prime number")
#             break
#     else:
#         print("it is a prime number")


# # method-2
# n=int(input("enter a number:"))
# if n<=1:
#     print("please enter a number greater than 1")
# else:
#     flag=True
#     for i in range(2,n):
#         if n%i==0:
#             flag=False
#             break
#     if flag:
#         print("It is a prime number")
#     else:
#         print("it is not a prime number")

# # method-3

# n=int(input("enter a number:"))
# count=0
# if n<=1:
#     print("please enter  a number greater than 1")
# else:
#     for i in range(2,n):
#         if n%i==0:
#             count+=1
#     if(count==0):
#         print("prime")
#     else:
#         print("not prime")


# 12. Even Numbers from m to n
# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# for i in range(m,n+1):
#     if(i%2==0):
#         print(i,end=" ")
# print("\n")

# # 13. Odd Numbers from m to n
# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# for i in range(m,n+1):
#     if(i%2!=0):
#         print(i,end=" ")


# # 14. Count of Even and Odd Numbers

# m=int(input("enter a number:"))
# n=int(input("enter a number:"))
# even_count=0
# odd_count=0
# for i in range(m,n+1):
#     if(i%2==0):
#         even_count+=1
#     else:
#         odd_count+=1
# print(even_count)
# print(odd_count)

# 15. Reverse a String

# method-1
# word=input("enter a string:")
# rev=""
# for i in word:
#     rev=i+rev
# print(rev)

# method-2
# print(word[::-1])

# # 16. Check for Palindrome String
# # ṃethd-1
# str1=input("enter a string:")
# rev=""
# for i in str1:
#     rev=i+rev
# if(rev==str1):
#     print("It is a palindrome string")
# else:
#     print("It is not a palindrome string")

# # method-2
# if str1==str1[::-1]:
#     print("it is a palindrome string")
# else:
#     print("it is not a palindrome string")

# # 17. Sum of Digits
# number=int(input("enter a number:"))
# sum=0
# while number>0:
#     ld=number%10
#     sum+=ld
#     number=number//10
# print(sum)

# # 18. Product of Digits
# number=int(input("enter a number:"))
# product=1
# while number>0:
#     ld=number%10
#     product*=ld
#     number=number//10
# print(product)


# # 19. Armstrong Number Check
# number=int(input("enter a number:"))
# temp=number
# count=len(str(number))
# sum=0
# while number>0:
#     ld=number%10
#     sum+=ld**count
#     number=number//10
# if(sum==temp):
#     print("armstrong number")
# else:
#     print("not armstrong number")


# # 20. Reverse a Number
# number=int(input("enter a number:"))
# rev=0
# while number>0:
#     ld=number%10
#     rev=rev*10+ld
#     number=number//10
# print(rev)

# # 21. Palindrome Number Check

# number=int(input("enter a number:"))
# temp=number
# rev=0
# while temp>0:
#     ld=temp%10
#     rev=rev*10+ld
#     temp=temp//10
# if(rev==number):
#     print("it is palindrome number")
# else:
#     print("it is not a palindrome number")


# 22. Count Vowels in String
# str3=input("enter a string:")
# count=0
# for char in str3:
#     if char in "AEIOUaeiou":
#         count+=1
# print(count)
        
# 23. Count Consonants in String

# str4=input("enter a string:")
# count=0
# for char in str4:
#     if char.isalpha() and char not in "AEIOUaeiou":
#         count+=1
# print(count)

# # 24. Count Vowels and Consonants
# string=input("enter a string:")
# vowels_count=0
# consonants_count=0
# for char in string:
#     if char in "AEIOUaeiou":
#         vowels_count+=1
#     elif char.isalpha() and char not in "AEIOUaeiou":
#         consonants_count+=1
# print(vowels_count)
# print(consonants_count)


# 25. Perfect Number Check

# number=int(input("enter a number:"))
# sum=0
# for i in range(1,number):
#     if number%i==0:
#         sum+=i
# if(sum==number):
#     print("perfect number")
# else:
#     print("not perfect number")

# # 26. Neon Number Check
# number=int(input("enter a number:"))
# square=number**2
# sum=0
# while square>0:
#     ld=square%10
#     sum+=ld
#     square=square//10
# if(sum==number):
#     print("neon number")
# else:
#     print("not neon number")

# # 27. Strong Number Check
# num=int(input("enter a number:"))
# temp=num
# sum=0
# while num>0:
#     ld=num%10
#     fact=1
#     for i in range(1,ld+1):
#         fact*=i
#     sum+=fact
#     num=num//10
# if sum==temp:
#     print("strong number")
# else:
#     print("not a strong number")



# number=int(input("enter a number:"))
# temp=number
# sum=0
# while temp>0:
#     ld=temp%10
#     fact=1
#     for i in range(1,ld+1):
#         fact*=i
#     sum+=fact
#     temp=temp//10
# if(sum==number):
#     print("strong number")
# else:
#     print("Not a strong number")


# 28. Harshad Number Check

# number=int(input("enter a number:"))
# temp=number
# sum=0
# while temp>0:
#     ld=temp%10
#     sum+=ld
#     temp//=10
# if(number%sum)==0:
#     print("Harshad number")
# else:
#     print("not harshad number")

# 29. Fibonacci Series
# n=int(input("enter a number:"))
# a=0
# b=1
# print(a)
# print(b)
# for i in range(2,n):
#     c=a+b
#     print(c)
#     a=b
#     b=c

# number=int(input("enter a nuber:"))
# a=0
# b=1
# print(a)
# print(b)
# for i in range(2,number):
#     c=a+b
#     print(c)
#     a=b
#     b=c



# 30. Check for Neon Number (Repeated)

number=int(input("enter a number:"))
square=number**2
sum=0
while square>0:
    ld=square%10
    sum+=ld
    square=square//10
if(sum==number):
    print("neon number")
else:
    print("not a neon number")
