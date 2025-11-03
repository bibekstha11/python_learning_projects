class Temperature:
    def __init__(self, celsius):
        self.__celsius = celsius

    def set_temp(self, c):
        if -273 <= c and c <= 1000:
            self.__celsius = c
        else:
            print("Invalid temperature.")
    
    def get_temp(self):
        return self.__celsius
    
    def to_farenheit(self):
        return (self.__celsius * 9 / 5) + 32
        

room1 = Temperature(20)
room1.set_temp(100)
print(room1.get_temp())
print("The temperature in farenheit is ", room1.to_farenheit())
        