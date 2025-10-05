class person : 

    def __init__(self, name, sex, profession):
        self.name = name
        self.sex = sex
        self.profession = profession

 
    def work(self):
        print(f"{self.name} works as a {self.profession}  ")

    def study(self, hours):
        print(f"{self.name} studies {hours} hours a week")

person1 = person("jescica" , "female" , "engineer")
person1.work()
person1.study("10hours")


person2 = person("John" , "Male" , "Doctor")
person2.work()
person2.study("15hours")

print(person1.name)
print(person2.sex)
person1.work()
person2.work()


 