
def prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if(n%i==0):
            return False
    return True
def nextprime(start,count=5):
    list=[]
    num=start+1
    while(len(list))<count:
        if prime(num):
            list.append(num)
        num+=1
    return list
intial_num=int(input("enter a number:"))
print(nextprime(intial_num))


def prime(n1):
    if n1<=1:
        return False
    for i in range(2,n1):
        if(n1%i==0):
            return False
    return True
intial_num=int(input("enter a number:"))
count=5
list1=[]
num=intial_num+1
while (len(list1))<count:
    if prime(num):
        list1.append(num)
    num+=1
print(list1)






def next5primenumbers(start):
    primes=[]
    num=start+1
    while len(primes)<5:
        if num>1:
            for i in range(2,num):
                if num%i==0:
                    break
            else:
                    primes.append(num)
        num+=1
    return primes
start_num=int(input("enter a number:"))
print("next 5 prime numbers are:",next5primenumbers(start_num))




def prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if (n%i==0):
            return False
    return True
num=int(input("enter a number:"))
print("next 5 prime numbers are:")
count=0
next_num=num+1
while count<5:
    if prime(next_num):
        print(next_num)
        count+=1
    next_num+=1


