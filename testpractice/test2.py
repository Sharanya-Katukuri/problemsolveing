print(not(5>3 and 2<4))
print(type([]))
print(10//3)


#partB
#1
x=15
if x%3==0 and x%5==0:
    print('FizzBuzz')
#2
lst=[1,2,3]
print(len(lst))
lst.append(4)
print(lst[-1])

#3
def compare(a,b):
    if a>b:
        return 'a'
    else:
        return 'b'
print(compare(7,5))

#4
a=[0]*3
a[1]=5
print(a)

#5
for i in range(1,4):
    for j in range(1,i+1):
        print(j, end=' ')
    print()

#6
x=1
y=2
x,y=y,x
print(x,y)

#7
def calc(n):
    return n*n
print(calc(5))

#8
a='hello'
print(a.upper())

#9
x=3
while x>0:
 print(x)
 x-=1

 #10
 def show():
     print('inside function')
show()
print('outside function')

#partc
# 1. Write a program that takes a number and prints whether it is a multiple of 3, 5, or both.
num=7
if(num%3==0 and num%5==0):
    print("number is divisible by both")
elif(num%3==0):
    print("nuber is divisible by 3")
elif(num%5==0):
    print("number is divisible by 5")
else:
    print("number is not divisible by none")

# 2. Write a Python function to check whether a number is a palindrome.
def palindrome(num):
        temp=num
        rev=0
        while num>0:
            ld=num%10
            rev=rev*10+ld
            num=num//10
        if(rev==temp):
            print("it is a palindrome")
        else:
            print("it is not a palindrome")
palindrome(1123)

# 3. Write a program that takes a list of numbers and prints the sum of all even numbers.
list1=[2,3,6,4,8,9,1]
sum=0
for i in list1:
    if(i%2==0):
        sum+=i
print(sum)

# 4. Write a user-defined function that takes a string and returns it in reverse.
def word(str):
    str1=""
    for x in range(len(str)-1,-1,-1):
        str1+=str[x]
    print(str1)
word("sharanya")

# 5. Write a Python program to print the Fibonacci sequence up to n terms using a loop.
num=int(input("enter a number:"))
a=0
b=1
count=0
while count<num:
    print(a)
    sum=a+b
    a=b
    b=sum
    count+=1

