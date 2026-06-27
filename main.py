import random
import numpy as np
from fuel_consumption import fuel_profile_visualization
from genetic_agorithm import GeneticAlgorithm
from class_vehicle import Vehicle
from class_customer import Customer
from customers_depot_graph import plot_customers_depot
from visualtization_of_roads import plot_roads
import matplotlib.pyplot as plt

POPULATION_SIZE = 1000
GENERATIONS = 1000
MUTATION_RATE = 0.2
DOUBLE_SPLIT_RATE = 0.2
STATION_INSERTION_RATE = 0.5
ELITE_SIZE_PERCENT = 0.1
EARLY_STOPPING_ROUNDS = 100

def create_distance_matrix(clients):
    n = len(clients)
    matrix = np.zeros((n,n))

    for i in range(n):
        for j in range(n):
            matrix[i][j] = clients[i].distance_to(clients[j])
    return matrix

def plot_cost_history(cost_history):
    plt.figure(figsize=(10, 5))
    plt.plot(cost_history, label='Best Cost')
    plt.title('Cost History Over Generations')
    plt.xlabel('Generation')
    plt.ylabel('Cost')
    plt.legend()
    plt.grid()
    plt.show()

def main():
    
    print("Option 1: Use list of depot, customers and fuel stations" \
    "nOption 2: Generate random customers with depot and fuel stations")
    option = int(input("Choose option (1 or 2): "))
    if option == 1:
        # list of customers
        customers = [Customer(0,0,0,0, 'depot'),
                    Customer(1,20,30,2,'customer'),
                    Customer(2,-40,50,3,'customer'),
                    Customer(3,60,-20,1,'customer'),
                    Customer(4,-10,-40,4,'customer'),
                    Customer(5,30,10,2,'customer'),
                    Customer(6,-50,-30,3,'customer'),
                    Customer(7,10,-50,1,'customer'),
                    Customer(8,-20,20,4,'customer'),
                    Customer(9,40,-10,2,'customer'),
                    Customer(10,-30,40,3,'customer'),
                    Customer(11,-50,-50,0,'fuel_station'),
                    Customer(12,50,50,0,'fuel_station')]
    elif option == 2:
        # depot
        customers = [Customer(0,0,0,0, 'depot'),]
        # customers random
        m = random.randint(5, 15)
        for n in range (1,m):
            x = random.randint(-100,100)
            y = random.randint(-100,100)
            delivery = random.randint(1,5)
            customers.append(Customer(n,x,y,delivery, 'customer'))
        # fuel stations
        customers.append(Customer(m,-50,-50,0,'fuel_station'))
        customers.append(Customer(m+1,50,50,0,'fuel_station'))

    # depot
    depot = customers[0]
    print("Customers:")
    for customer in customers:
        print(f"  {customer.id}: ({customer.x}, {customer.y}) - Delivery: {customer.delivery}")

    # vehicles
    vehicles = [Vehicle(0,7,depot, 20, 10),
                Vehicle(1,5,depot, 15, 8),
                Vehicle(2,5,depot, 15, 8)]
    
    # matrix of the customers
    distance_matrix = create_distance_matrix(customers)
    plot_customers_depot(customers)
      
    gen_algorithm = GeneticAlgorithm(distance_matrix, customers, vehicles, POPULATION_SIZE, GENERATIONS, MUTATION_RATE, DOUBLE_SPLIT_RATE, STATION_INSERTION_RATE, ELITE_SIZE_PERCENT, EARLY_STOPPING_ROUNDS, debug=True)
    print("Running Genetic Algorithm...")
    best = gen_algorithm.run()

    solution, fitness, history = best
    print(f"\nBest Solution: {solution}, Fitness: {fitness}")

    plot_roads(customers, solution, vehicles)
    fuel_profile_visualization(solution, gen_algorithm)
    plot_cost_history(history)

    print("\nRoutes for each vehicle:")
    for i, route in enumerate(solution):
        vehicle = vehicles[i]
        vehicle.make_route(route, customers)
        print(f"\nVehicle {i}")
        for trip in vehicle.route:
            print(f"Vehicle {i}: depot -> {trip} -> depot")
  

if __name__ == "__main__":
    main()