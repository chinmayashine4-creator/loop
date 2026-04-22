# wrapping up of data and function into a single entiyt
# restricts access to methods and variable from outside
# prevents data accidental or unauthorized modifcation 
# provides secuirty by hiding data from outside world

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

p1 = Person("Emil", 25)
print(p1.name)
print(p1._Person__age)