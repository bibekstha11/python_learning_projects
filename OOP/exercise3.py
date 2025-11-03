class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    
    def set_name_age(self, name, age):
        if len(self.__name) != 0 :
            self.__name = name
        else:
            print("Name shouldn't be empty string.")
        if age > 0 and age < 120:
            self.__age = age
        else:
            print("Please enter the age in the range of 0 to 120.")
    
    def get_name(self):
        return self.__name
    
    def get_age(self):
        return self.__age


person1 = Person("Bibek", 20)
person1.set_name_age("Bibek", 25)
print(person1.get_name())
print(person1.get_age())