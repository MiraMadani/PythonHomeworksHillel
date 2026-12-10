class Person:
    def __init__(self, name,surname, age,email):
        self._name = name
        self._age = age
        self._email = email
        self._surname = surname

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,name):
        self._name = name

    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,age):
        if age>0:
            self._age = age
        else:
            