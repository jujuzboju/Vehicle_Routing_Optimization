from math import sqrt 
class Customer:
    def __init__(self,id, x: int, y: int, delivery=0, type='customer'):
        self.id = id
        #location of the customer
        self.x = x
        self.y = y
        self.delivery = delivery
        self.type = type
    def distance_to(self, other):
        return sqrt((self.x-other.x)**2+(self.y-other.y)**2)
    def is_depot(self):
        return self.type == 'depot'
    def is_customer(self):
        return self.type == 'customer'
    def is_fuel_station(self):
        return self.type == 'fuel_station'