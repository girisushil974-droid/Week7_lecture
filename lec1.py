class Person():
    def __init__(self, name, gender, age, Mothername):
        self.name = name
        self.gender =gender
        self.age =age
        self.college= "Whitecliffe"
        self. age_up= age + 1
        self. Mothername= Mothername
    #sleep
    def sleep(self):
        print("Goodnight!")
    

    def eat( self): 
        meal= input("you have to eatr meat only which one?: ")
        print(f"{self.name} eats {meal}") 
        
        #what they do in the day  
    def day_plan(self,employeed):
        if employeed== True:
            print(f"{self.name} should go to school")
        else:
            print(f"{self.name} should go to the work")


            #last Method
    def aging(self):
        print(self.age+1)       



Person_1 = Person("Sushil", "Male", 20, "jane")# we can write Student  as well
Person_2 = Person("Anil", "Male", 16, "Samip")
Person_3 = Person("langtang", "Female", 22, "moon")
Person_1.sleep()
Person_2.eat()
Person_2.day_plan(False)
Person_2.aging


print(Person_1.name, Person_1.gender)
print(f"{Person_2. name} is {Person_2.age} years old. And his mother name is {Person_2.Mothername}")
