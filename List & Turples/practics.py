"""
movies=[]
movie1=input("Enter 1st favorite movie name :")
movie2=input("Enter 2nd favorite movie name :")
movie3=input("Enter 3rd favorite movie name :")

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)
print("3 favourite movies list: ",movies)



# check if a list contain a palindrome elemets


list1=[1,2,3,2,1]
list2=[1,2,3]

copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
    print("palindrome")
else:
    print("Not palindrome")



grade=("C","D","A","A","B","B","A")
print(grade.count("A"))

"""

grade=["C","D","A","A","B","B","A"]
grade.sort()
print(grade)



