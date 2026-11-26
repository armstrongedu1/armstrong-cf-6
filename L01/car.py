# CF-6 L01 V1: the lesson's Car class (Eng. Nur Ossamah's slides): attributes in __init__, a method, a class attribute.
class Car:
    horse_power = 300

    def __init__(self, color, speed):
        self.color = color
        self.speed = speed

    def start_engine(self):
        print("The engine has been started")


mercedes = Car("black", 250)
bmw = Car("red", 260)
audi = Car("brown", 255)

print(mercedes.color)
print(bmw.speed)
bmw.start_engine()
print(bmw.horse_power)
