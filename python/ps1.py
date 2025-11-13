# 1. Area of Square
side=int(input("enter side value:"))
area=side*side
print(f"Area of the square is: {area}")

# 2. Area of Rectangle
length=int(input("enter length value:"))
breadth=int(input("enter breadth value:"))
area=length*breadth
print(f"Area of reactangle is:{area} ")

# 3. Area of Triangle
base=int(input("enter base value:"))
height=int(input("enter height value:"))
area=(1/2)*base*height
print(f"Area of triangle is:{area}")


# 4. Perimeter of Square
side=int(input("enter the side value:"))
perimeter=4*side
print(f"Perimeter of square is:{perimeter}")

# 5. Perimeter of Rectangle
length=int(input("enter the length value:"))
breadth=int(input("enter the breadth value:"))
perimeter=2*(length+breadth)
print(f"Perimeter of rectangle is:{perimeter}")

# 6. Perimeter of Triangle

side1=int(input("enter side1 value:"))
side2=int(input("enter side2 value:"))
side3=int(input("enter side3 value:"))
perimeter=side1+side2+side3
print(f"Perimeter of triangle is:{perimeter}")

# 7. Break Amount into 1000s, 500s, and Remaining Change

amount=int(input("enter the amount:"))
t=amount//1000
amount=amount%1000
f=amount//500
amount=amount%500
print(f"1000s:{t}-500s:{f}-Remaining:{amount}")

# 8. Convert Seconds into Hours, Minutes, and Seconds

totalseconds=int(input("enter the seconds:"))
hours=totalseconds//3600
totalseconds=totalseconds%3600
minutes=totalseconds//60
totalseconds=totalseconds%60
print(f"Hours:{hours}-Minutes:{minutes}-Seconds:{12}")

# 9. Sum of Marks (Maths, Physics, Chemistry)

maths=int(input("enter the maths marks:"))
physics=int(input("enter the physics marks:"))
chemistry=int(input("enter the chemistry marks:"))
totalmarks=maths+physics+chemistry
print(f"Total marks:{totalmarks}")

# 10. Average of Marks (Maths, Physics, Chemistry)
average=totalmarks/3
print(f"Average marks:{average}")


