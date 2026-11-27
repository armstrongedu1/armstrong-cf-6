import sys

class Car:
    def __del__(self):
        print("Car deleted")

a = Car()
b = a
c = [a]
print(sys.getrefcount(b) - 1)
del a
b = 100
print(sys.getrefcount(c[0]) - 1)
c[0] = -1
print("end")
