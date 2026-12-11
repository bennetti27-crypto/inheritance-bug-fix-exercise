class car():
    def __init__(self, model, horsepower):
        self.model = model
        self.horsepower = horsepower
        print(self)
    def __add__(self, other):
        self.horsemoew = other.horsepower
        return self
    def __lt__(self, other):
        return self.horsepower < other.horsepower
    def RACE(self):
        print(f"The {self.model} races as fast as it can!\n" + "The " + self.horsepower + "horse power engine is roaring loud and strong!")
        
class truck(car):
    # You'll need to change Truck
    placeholder = True

#https://en.wikipedia.org/wiki/Ford_Model_T_engine
c1 = car("Model T", 20)
c1.RACE()

#https://en.wikipedia.org/wiki/Mitsubishi_Minicab
t1 = truck("Mitsubishi Minicab", 50)
t1.RACE()

print(c1+t1)

