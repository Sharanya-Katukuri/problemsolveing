
str="hello"
print(str[1:4])

for i in range(5):
    if i+1==3:
        break
    print("i:",i)
    print("loop ended")

t=[[1,2],3]
t[0].append(4)
print(t)

s=""
for i in range(4):
    if i%2==0:
        s+="A"
    else:
        s+="B"
print(s)

word="python3"
print(word[1:4]+word[-1]+word[:1])

result=(3+4)*2**2-5
print(result)

#1.  Count Even and Odd Numbers in a List 
list1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
count1=0
count2=0
for i in list1:
    if i%2==0:
        count1+=1
    else:
        count2+=1
print("number of even numbers are:",count1)
print("number of odd numbers are:",count2)

#Find the Largest Number in a List Without Using max()

list1=[23, 43, 28, 57, 12, 11]
largest=list1[0]
for num in list1:
    if num>largest:
        largest=num
print(largest)

#check if a string is a palindrome
str1="tenet"
str2=""
for i in range(len(str1)-1,-1,-1):
    str2+=str1[i]
print(str2)
print(str1)
if(str2==str1):
     print("it is a palindrome")
else:
     print("it is not a palindrome")
    
string1="racecar"
palindrome=True
for i in range(len(str1)//2):
     if string1[i]!=string1[-(i+1)]:
          palindrome=False
          break
     if palindrome:
          print("string is palindrome")
     else:
          print("string is not palindrome")
       
#using slicing
str5="madam"
rev=str5[::-1]
if str5==rev:
    print("palindrome")
else:
    print("not palindrome")

# sum of all digits in a string 
string2="abc123xyz789"
sum=0
for i in string2:
    if i in "0123456789":
        sum+=int(i)
print(sum)

#remove duplicates from a list
list1=[1,2,1,2,3,4,2,5,1,6,3,7,8,4,9,6]
empty=[]
for i in list1:
    if i not in empty:
        empty.append(i)
print(empty)