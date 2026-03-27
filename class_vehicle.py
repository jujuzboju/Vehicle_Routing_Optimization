class Vehicle:
    def __init__(self, id: int, capacity: int, depot):
        self.id =id
        self.capacity = capacity
        self.depot = depot

        self.route = []
        self.load = 0

    def make_route(self, route, customers):
        self.route = route
        for dest in route:
            self.load += customers[dest].delivery