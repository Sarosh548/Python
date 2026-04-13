"""
n=int(input("enter a num: "))

sum=0
i=1

while i<=n:
    sum+=i
    i +=1
print("sum of total num",sum)

"""

n=int(input("enter a num: "))
factorial=1

for i in range(1,n+1):
    factorial*= i
print(factorial)
