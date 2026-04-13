class Car:
    def __init__(self,name,owner,color):
        self.name=name
        self.owner=owner
        self.color=color

    def brand(self):
        return self.owner,self.color,self.name
    

s1=Car("sarosh","mercides","blue")  
print(s1.brand())
     



        