'''num=int(input("enter a number:"))
sum=0
temp=num
n=len(str(num))
while temp>0:
    digit=temp%10
    

num=int(input("enter a number:"))
if num>1:
    for i in range(2,num):
        if num%i==0:
            print("not prime")
            break
    else:
        print("it is prime")
        
else:
    print("invalid output")
    '''

num=[5,3,9,8,7]
for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i]>num[j]:
            num[i],num[j]=num[j],num[i]
print(num)

num=[5,3,9,7,8]
for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i]<num[j]:
            num[i],num[j]=num[j],num[i]
print(num)