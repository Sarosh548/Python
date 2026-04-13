"""

i=1
while i<=100:
    print(i)
    i+=1
print("Loop ended")



i=100
while i>=1:
    print(i)
    i-=1


n=int(input("Enter a number: "))
i=1
while i<=10:
    print(n*i)
    i+=1


nums=[1,4,9,16,25,36,49,64,81,100]
idx=0
while idx<len(nums):
    print(nums[idx])
    idx += 1


subject=["phy","chem","eng","math"]
i=0
while i<len(subject):
    print(subject[i])
    i+=1
    
"""
num=(1,4,9,16,25,36,49,64,81,100)
x=int(input("enter a number"))
i=0
while i<len(num):
    if(num[i]==x):
        print("found",i)
    else:
        print("not found")

    print(num[i])
    i+=1