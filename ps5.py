'''

def isprime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
count=0
for x in range(num1,num2+1):
    if isprime(x):
        count+=1
print(count)

n1="111"
n2="100"
sum=0
j=0
for i in range(len(n1)-1,-1,-1):       
    sum+=int(n1[i])*(2**j)      
    j+=1
k=0
for i in range(len(n2)-1,-1,-1):
    sum+=int(n2[i])*(2**k)
    k+=1
print(sum)
print(str(bin(sum)))
print(str(bin(sum))[2:])


s1=input("enter a string:")
s2=s1[0]
c=1
for i in range(1,len(s1)):
    if s1[i]==s1[i-1]:
        c+=1
        if c<3:
            s2+=s1[i]
    else:
        c=1
        s2+=s1[i]
print(s2)


a=100
t_c=a
w=a
while w>=3:
    e=w//3
    t_c+=e
    w=e+w%3
print(t_c)

'''







