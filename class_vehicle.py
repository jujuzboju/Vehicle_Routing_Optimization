class Vehicle:
    def __init__(self, id: int, capacity: int, depot):
        self.id =id
        self.capacity = capacity
        self.depot = depot

        self.route = []
        self.load = 0

    def make_route(self, route, customers):
        self.route = []
        self.load = 0
        demand = 0
        current_trip = []
        for dest in route:
            demand += customers[dest].delivery

            if self.load + demand >self.capacity:
                self.route.append(current_trip)
                current_trip=[]
                self.load =  0
            current_trip.append(dest)
            self.load=0
        if current_trip:
            self.route.append(current_trip)