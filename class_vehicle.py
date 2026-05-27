from class_customer import Customer

class Vehicle:
    def __init__(self, id: int, capacity: int, depot: Customer, fuel: int, average_burning: int):
        self.id = id
        self.capacity = capacity
        self.depot = depot
        self.fuel = fuel
        self.average_burning = average_burning
        self.route = []
        self.load = 0

    def make_route(self, route, customers):
        self.route = []
        self.load = 0
        demand = 0
        current_trip = []
        for i in route:
            demand += customers[i].delivery

            if self.load + demand >self.capacity:
                self.route.append(current_trip)
                current_trip=[]
                self.load =  0
            current_trip.append(i)
            self.load=0
        if current_trip:
            self.route.append(current_trip)
    def mileage(self, route, customers, distance_matrix):
        fuel = self.fuel
        current_load = sum(customers[i].delivery for i in route)
        previous_location = 0  # Start at the depot
        for customer_id in route:
            distance = distance_matrix[previous_location][customer_id]
            fuel_used = distance * (self.average_burning + current_load)
            fuel = fuel - fuel_used
            current_load = current_load - customers[customer_id].delivery
            previous_location = customer_id
        distance_back = distance_matrix[previous_location][0]
        fuel = fuel - distance_back * (self.average_burning/100)
        fuel = fuel - fuel_used
        return fuel

        