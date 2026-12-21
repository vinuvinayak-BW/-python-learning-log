class CrossroadsTeam:
    year = 2022

def __init__(self, name, age, place):
    self.name = name
    self.age = age
    self.place = place

def add_age(self):
    self.age = self.age + 1

def relocate(self, place):
    self.place = place

def display(self):
    print("Year : " + str(CrossroadsTeam.year))
    print("Name : " + self.name + ", Age : " + str(self.age) + ", Place : " + self.place)
x = CrossroadsTeam("Dilshad", 24, "Calicut")
y = CrossroadsTeam("Nikhi", 22, "Trivandrum")

x.display()
y.display()

CrossroadsTeam.year = CrossroadsTeam.year + 1
@classmethod

def add_year(cls):
    CrossroadsTeam.year = cls.year + 1


x.add_age()
y.add_age()

x.display()
y.display()

x.relocate("Delhi")
y.relocate("Mumbai")

x.display()
y.display()

x.add_age()
y.add_age()
