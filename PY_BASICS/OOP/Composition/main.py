class Engine:
    def __init__(self, enginename):
        self.enginename = enginename

    def start(self):
        print("Engine is starting ......")

    def engine_name(self):
        return self.enginename


class Car:
    def __init__(self, enginename):# must give parameter when creating Car obj cause Engine class requires parameter "enginename"
        self.engine = Engine(enginename) # A Car HAS AN Engine. (Composition)

    def start_engine(self):
        self.engine.start()
        print(f"Engine is : {self.engine.engine_name()}")
        print("Car started")


c = Car("Inline 12 V") # Decleare a Car object with engine name "Inline 12 V"
c.start_engine()

######################################################################

class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car started")


car = Car()
car.start_car()
# Inheritance — IS-A relationship
# Inheritance means one class derives properties and methods from another class.
################################################################################
# Composition — HAS-A relationship
# Composition means creating a class using objects of other classes.

# In simple words, one class contains another class's object.
# Understand what happened:
# 1. We created an Engine class.
# 2. Inside the Car class, we created an Engine object.
# 3. The Car uses the Engine's functionality.
# A Car HAS AN Engine.
################################################################################
# Why use composition?
# Because we can build complex classes by combining smaller, reusable classes.
################################################################################
# Why is composition often preferred over inheritance?
# Composition is often preferred because it provides flexibility and reduces tight coupling. 
# Instead of inheriting all behavior from a parent class, a class can use only the functionality it needs from other objects. 
# This makes the code easier to modify, test and maintain.