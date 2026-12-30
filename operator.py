class sampel:
    def set_name(self,name):
        self.name=name
    def  __add__(self,other):
            name=self.name+other.name
first_name=sampel()
second_name=sampel()

first_name.set_name("Vinu")

second_name.set_name("vinayak")

full_name=first_name+second_name
print(full_name)
