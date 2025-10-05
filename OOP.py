#define a class
# 1 keyword
# class name

class Person : 
    def __init__(self , person_ID , person_name , person_age , person_gender , person_adress) : 
        self.person_ID = person_ID
        self.person_name = person_name
        self.person_age = person_age
        self.person_gender = person_gender
        self.person_adress = person_adress
    def __str__(self):
        return  f"Id :{self.person_ID}  name :{self.person_name} age :{self.person_age} gender : {self.person_gender} address :{self.person_adress}"
#create obj
person1 = Person(person_ID=1, person_name="kheang", person_age=18, person_gender="male", person_adress="PP")

print(person1) 

