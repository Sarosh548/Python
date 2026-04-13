class Student:
    college_name = "FCC"
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("adding new student in Database..")

s1=Student("sarosh",87)
print(s1.name,s1.marks)
s2=Student("hammad",89)
print(s2.name,s2.marks)
print(s1.college_name)