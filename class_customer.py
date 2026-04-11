from math import sqrt 
class Customer:
    def __init__(self,id, x: int, y: int, delivery=0):
        self.id = id
        #location of the customer
        self.x = x
        self.y = y
        self.delivery = delivery
    def distance_to(self, other):
        return sqrt((self.x-other.x)**2+(self.y-other.y)**2)