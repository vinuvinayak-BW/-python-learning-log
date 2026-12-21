class myclass:
    def hello(andi,kundi):
        andi.name=kundi
    def print_name(andi):
        print(andi.name)

x=myclass()
y=myclass()
name="vinu"
x.hello(name)
y.hello("puran")
x.print_name()
y.print_name()
