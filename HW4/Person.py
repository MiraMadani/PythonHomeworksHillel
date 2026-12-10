import re

import copy



class AgeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Вік має бути цілим числом, більшим за 0")
        setattr(instance, self.private_name, value)


class EmailDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, str) or not re.fullmatch(r"[\w.-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}", value):
            raise ValueError("Неправильний формат електронної пошти")
        setattr(instance, self.private_name, value)


class GradeDescriptor:
    def __init__(self, min_grade=0, max_grade=100):
        self.min_grade = min_grade
        self.max_grade = max_grade

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or not (self.min_grade <= value <= self.max_grade):
            raise ValueError(f"Середній бал має бути в межах від {self.min_grade} до {self.max_grade}")
        setattr(instance, self.private_name, value)


class WageDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Погодинна ставка має бути більшою за 0")
        setattr(instance, self.private_name, value)













class Person:
    age=AgeDescriptor()
    email=EmailDescriptor()
    def __init__(self, name,surname, age,email):
        self.name = name
        self.age = age
        self.email = email
        self.surname = surname

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,name):
        self._name = name

    @property
    def surname(self):
        return self._surname

    @surname.setter
    def surname(self, surname):
        self._surname = surname
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,age):
        if age>0:
            self._age = age
        else:
            raise ValueError("Вік не може бути від'ємним")

    @property
    def email(self):
        return self._email
    @email.setter
    def email(self, email):
        if re.fullmatch(r"[\w]+@[a-z]+\.[a-z]{1,3}",email):
            self._email = email
        else:
            raise ValueError("не правильна електронна пошта")

    def __str__(self):
        return f"{self.name} {self.surname} {self.age} {self.email}"

    def clone(self):
        return copy.deepcopy(self)




class Student(Person):
    average_grade=GradeDescriptor()
    def __init__(self,name,surname,age,email,group_number,course_list,average_grade):
        super().__init__(name,surname,age,email)
        self.group_number = group_number
        self.course_list = course_list
        self.average_grade = average_grade

    def __str__(self):
        return f"{self.name} {self.surname} {self.age} {self.email} {self.course_list} {self.average_grade} {self.group_number}"

    def __lt__(self,other):
        return self.average_grade < other.average_grade

class Teacher(Person):
    wage=WageDescriptor()
    def __init__(self,name,surname,age,email,specialization,experience,wage):
        super().__init__(name,surname,age,email)
        self.experience = experience
        self.wage = wage
        self.specialization = specialization

    def __str__(self):
        return f"{self.name} {self.surname} {self.age} {self.email} {self.specialization} {self.wage} {self.experience}"
    def __lt__(self,other):
        return self.experience < other.experience

class Administrator(Person):
    def __init__(self,name,surname,age,email,position, access_level):
        super().__init__(name,surname,age,email)
        self.position = position
        self.access_level = access_level

    def __str__(self):
        return f"{self.name} {self.surname} {self.age} {self.email} {self.position} {self.access_level}"



# student= Student("Ivan","Ivanov",24,"ivangmail.com","P12",["math","english"],67)
# print(student)

# teacher=Teacher("Ivan","Ivanov",24,"ivan@gmail.com","math",23,0)
# print(teacher)

admin=Administrator("admin","admin",78,"admin@gmail.com","main admin","read/write")

admin2=admin.clone()
print(admin)
print(admin2)

print(id(admin))
print(id(admin2))