class Car():
    def __init__(self, model, horsepower):
        self.model = model
        self.horsepower = horsepower
        print(self)
    def __add__(self, other):
        self.horsepower + other.horsepower 
        return self.horsepower + other.horsepower
    def __lt__(self, other):
        return self.horsepower < other.horsepower
    def race(self):
        print(f"The {self.model} races as fast as it can!\n" + "The " + str(self.horsepower) + "horse power engine is roaring loud and strong!")
   
class Truck(Car):
    def __init__(self,model, horsepower):
        super().__init__(model, horsepower)
     
    # You'll need to change Truck
    placeholder = True

#https://en.wikipedia.org/wiki/Ford_Model_T_engine
c1 = Car("Model T", 20)
c1.race()

#https://en.wikipedia.org/wiki/Mitsubishi_Minicab
t1 = truck("Mitsubishi Minicab", 50)
t1.race()

print(c1+t1)
