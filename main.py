# Person nomli ABSTRACT class yozing.
# class ichida 4 ta attributi bo'lsin!
# 2 ta attributi private bo'lsin
# Attributlar uchun propertyda getter, setter, deleter yozing.
#
# Employee classini yozing.
# class Person classidan voris olsin.
# Employee classiga qo'shimcha 1 ta attribut qo'shing.
# Attribut private bo'lsin.
# Attribut uchun propertyda getter, setter, deleter yozing.
#
# Employee classidan 2 ta object oling.
# class objectlarida GRUD ni gettatter, setatter, delatter, hasatter funksiyalari bilan amalga oshiring.


# from abc import ABC, abstractmethod
#
# class Person(ABC):
#     def __init__(self, name, surename, age, study):
#         self.name = name
#         self.surname = surename
#         self.__age = age
#         self.__study = study
#
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, value):
#         self.__age = value
#
#     @age.deleter
#     def age(self):
#        del self.__age
#
#     @property
#     def study(self):
#         return  self.__study
#
#     @study.setter
#     def study(self, study):
#         self.__study = study
#
#     @study.deleter
#     def study(self):
#         del self.__study
#
#     @abstractmethod
#     def __str__(self):
#         pass
#
# class Employee(Person):
#     def __init__(self, name, surname, age, study, adress):
#         super().__init__(name, surname, age, study)
#         self.__adress = adress
#
#     @property
#     def adress(self):
#         return self.__adress
#
#     @adress.setter
#     def adress(self, adress):
#         self.__adress = adress
#
#     @adress.deleter
#     def adress(self):
#         del self.__adress
#
#     def __str__(self):
#         return f" Ismi: {self.name}, Familiya: {self.surname}, Yoshi: {self.age}, Qayerda o'qiydi: {self.study}, Manzili: {self.adress}"
#
#
#
# e1 = Employee("Toxir", "Toxirov", 18, "collage", "Fergana")
# e2 = Employee("Sobir","Sobirov", 20, "universioty", "Nukus" )
#
# print(getattr(e1, "name"))
# setattr(e1, "name", "Bahodir")
# print(getattr(e1, "name"))
# print(hasattr(e1, "work"))

from abc import ABC, abstractmethod

class Course(ABC):
    def __init__(self,course_name, duration, students, teacher)
        self.__course_name = course_name
        self.__duration = duration
        self.students = students
        self.teacher = teacher

    @property
    def course_name(self):
        return self.__course_name

    @course_name.setter
    def couse_name(self, value):
        self.__course_name = value

    @couse_name.deleter
    def course_name(self):
        del self.__course_name


    @property
    def duration(self):
        return self.__duration

    @duration.setter
    def duration(self, value):
        self.__duration = value

    @duration.deleter
    def duration(self):
        del self.duration

    @abstractmethod
    def __str__(self):
        pass

class OnlineCourse(Course):
    def __init__(self,course_name, duration, students, teacher, platform):
        super().__init__(course_name, duration, students, teacher)
        self.p = platform

