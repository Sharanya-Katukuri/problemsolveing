# #create a class dog ,and create 3 dogs objects must have data name and their breed and add a method displaying a dogs barking

class Dog:
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed
    def bark(self):
        print(f"{self.name} is barking")
dog1=Dog("max","german shapherd")
dog1.bark()
dog2=Dog("charlie","golden retriver")
dog2.bark()
dog3=Dog("leo","boxer")
dog3.bark()
        


