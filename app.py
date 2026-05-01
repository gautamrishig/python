class Person :
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def show(self):
        print("Name:",self.name )
        print("age:",self.age)

p1 = Person("Rishi","35") 
p1.show()