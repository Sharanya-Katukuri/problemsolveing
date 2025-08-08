#forloop 
for i in range(5):
    print(i)
#conditional statements
x=10
if x>5:
    print("x is grater")
else:
    print("x is less")

#print even numbers from 1 to 20
for i in range(1,21):
    if(i%2==0):
        print(i,end=' ')
    
#print odd numbers from 1 to 100
for i in range(1,101):
    if(i%2!=0):
        print(i,end=' ')

#print number which numbers are divisible by 5 from 1 to 50
for i in range(1,51):
    if(i%5==0):
        print(i,end=' ')

#print multiples of 3 multiples of 5 and multiples of both 3 and 5 from 1 to 50
for i in range(1,51):
    if(i%3==0 and i%5==0):
        print(i,'is divisible by 3 & 5')
    elif(i%3==0):
        print(i,'is divisible by 3')     
    elif(i%5==0):
        print(i,'is divisible by 5')
    else:
        print(i,'multiple of none')

#find the number of numbers divisible by both 3 and 7 from 1 to 100
count=0
for i in range(1,101):
    if(i%3==0 and i%7==0):
        print(i)
        count+=1
        print(count)
     
#print all uppercase and lower case alphabets in a string also give the count of each type
str="SHAranyALAVanYAharISHRAmu"   
count1=0
count2=0
for char in str:
    if char.isupper():
        print(char,'isupper')
        count1+=1
    else:
        print(char,'is lower')
        count2+=1
print('we have',count1, 'upper characters')
print('we have' ,count2, 'lower characters' )