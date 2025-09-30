# VARIABLES

# Write a Python program to store your name, age, and city in variables and print them.

name="sharanya"
age=23
city="warangal"
print("name:",name)
print("age:",age)
print("city:",city)

# Swap the values of two variables without using a third variable.

a=10
b=20
a,b=b,a
print("a=",a)
print("b=",b)

# Assign the same value to three variables in a single line and print them.
a=b=c=5
print(a,b,c)

# Create variables x = 10 and y = 20.
# Print their values before and after swapping using tuple unpacking.

x=10
y=20
print(f"Before swapping: x={x},y={y}")
x,y=y,x
print(f"After swapping: x={x},y={y}")


# What is the difference between local and global variables?
# Write a small example code to demonstrate it.

x=10
def my_fun():
    y=30
    print("inside function,x=",x)
    print("inside function,y=",y)
my_fun()
print("outside fumction,x=",x)
# print("outside function,y=",y)


# DATA TYPES

# Create variables of all basic data types in Python (int, float, str, bool, list, tuple, set, dict) and print their values along with their types using type().

a=4
print(a,type(a))
b=4.5
print(b,type(b))
c="hello world"
print(c,type(c))
d=True
print(d,type(d))
e=[1,2,3,4,5]
print(e,type(e))
f=(1,2,3,4)
print(f,type(f))
g={1,2,3}
print(g,type(g))
h={'name':'sharanya','age':23,'course':'python'}
print(h,type(h))



# Convert an integer into a float and a string, then print the results with their types.

x=10
y=float(x)
z=str(x)
print(x,type(x))
print(y,type(y))
print(z,type(z))

# Write a Python program to check whether a variable is mutable or immutable.

s="hello"
try:
    s[0]=s
except TypeError as e:
    print("immutable",e)

lst=[1,2,3]
lst[0]=10
print("mutable",lst)


# Create a dictionary to store student details: name, roll number, marks. Print each value.

student={'name':'sharanya','roll number':34,'marks':95}
print("student name:",student['name'])
print("roll number:",student['roll number'])
print("marks:",student['marks'])

# Create a list with duplicate elements. Convert it into a set to remove duplicates and print the result.

lst=[1,2,2,4,3,5,7,2,3,4,5,3,9,6,3]
set1=set(lst)
print(set1)



# OPERATORS

# Write a program that takes two numbers from the user and performs addition, subtraction, multiplication, division, and modulus.

x=int(input("enter first number:"))
y=int(input("enter second number:"))

print("addition:",x+y)
print("subtraction:",x-y)
print("multiplication:",x*y)
print("dividion:",x/y)
print("modulus:",x%y)


# Demonstrate the use of floor division (//) and exponentiation (**) operators with examples.

a=30
b=2
print("floor division:",a//b)
print("exponentiation",a**b)


# Write a program to check whether a number is even or odd using the modulus (%) operator.

num=25
if num%2==0:
    print("even")
else:
    print("odd")


# Take two integers and show the result of all comparison operators (==, !=, >, <, >=, <=).

a=10
b=15
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)


# Demonstrate the use of logical operators (and, or, not) with boolean values.

a=True
b=False
print("a and b:",a and b)
print("a or b:",a or b)
print("not a:",not a)
print("not c:",not b)