class Baseclass:
    def __init__(self):
        print("init")
    def set_name(self,name):
        print("hello")
        self.name=name
    def display_name(self):
        print("name : "+self.name)

class subclass(Baseclass):
    def __init__(self):
        print("sub init")
    def welcome(self):
        print("welcome")
        print("sub class setname")





y=subclass()

y.welcome()

y.set_name("LOLAN")
y.display_name()

