# 2:design classes

class User:
    def __init__(self , user_ID , name , email ):
        self.user_ID = user_ID
        self.name = name
        self.email = email 
    def __str__(self):
        return (f" ID :{self.user_ID}\n name:{self.name}\n email:{self.email}")

 

class Usermanager:
    def __init__(self): [] #store list user
#create

def create_user(self ,user_id , name , email ):
    user = User(user_id , name ,email )
    self.user.append(user)
    return user

#read