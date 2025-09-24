# 1.
a="python"
print(a[0]+a[-1])

# 2.
a=[1,2,3]
b=a
b.append(4)
print(a)

# 3.
x=(1)
print(type(x))

#4.
x=(1,)
print(type(x))

#5.
a=[10,20,30,40,50]
print(a[1:4])
a[1:4]=[99]
print(a)

#6.
# text="Vamsi"
# text[0]="v"
# print(text)

# 7
data=[1,2,3]
print(data+data*2)

# 8
x="python"
print(x[::3])

#9
a=[1,2,3]
b=a[:]
b.append(4)
print(a)

#10
info={'name':'vamsi','age':22}
info['name']=['vamshi','kiran']
info['name'][0]='ram'
print(info)

#11
nums=[1,2,3]
nums[1:2]=[10,20,30]
print(nums)

#12
a=['apple','banana','mango']
b=a
a=a+['grape']
print(b)

# 13
val=[100]
for i in val:
    val.append(i+1)
    if i>102:
        break
print(val)

#14
t=(1,2,[3,4])
t[2][0]=99
print(t)

#15
a="abcde"
print(a[10:])
print(a[-10:])