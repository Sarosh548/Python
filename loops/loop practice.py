"""

num=[1,4,9,16,25,36,49,64,81,100]

for el in num:
    print(el)



nums=(1,4,9,16,25,36,49,64,81,100,36)
x=int(input("enter a number: "))
idx=0
for el in nums:
    if(el == x):
        print("number found at idx",idx)
        break
    idx +=1
   
"""

