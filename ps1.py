#perfect squareroots from 1 to 100
for i in range(1,101):
    sq_root=i**0.5
    if(sq_root==int(sq_root)):
        print(i,end=' ')

#prime numbers from 1 to 100
for num in range(2,101):
    for i in range(2,num):
        if num%i==0:
            break
    else:
            print(num,end=' ')