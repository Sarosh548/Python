"""
i=1
while i<=100:
    print(i)
    if i==5:
        break
    i+=1
print("Loop ended")


num=(1,4,9,16,25,36,49,64,81,100)
x=int(input("enter a number"))
i=0
while i<len(num):
    if(num[i]==x):
        print("found",i)
        break
    else:
        print("not found")

    print(num[i])
    i+=1

"""
i=1
while i<=20:
    if(i%2==0):
        i+=1
        continue
    print(i)
    i+=1