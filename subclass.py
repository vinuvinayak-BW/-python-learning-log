class Baseclass:
    def set_name(self,name):
        print("hello")
        self.name=name
    def display_name(self):
        print("name : "+self.name)

class subclass(Baseclass):
    def welcome(self):
        print("welcome")





y=subclass()

y.welcome()

y.set_name("LOLAN")
y.display_name()

