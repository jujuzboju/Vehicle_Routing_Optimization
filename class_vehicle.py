class Vehicle:
    def __init__(self, id: int, capacity: int, depot):
        self.id =id
        self.capacity = capacity
        self.depot = depot
        self.route = []
        self.load = 0
    def add_client(self,client):
        if self.load + client.delivery <= self.capacity:
            self.route.append(client)
            self.load = self.load + client.delivery
            return True
        return False