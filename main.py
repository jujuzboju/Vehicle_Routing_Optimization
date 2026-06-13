import random
import numpy as np
from matplotlib import colors
from matplotlib.pylab import norm
from fuel_consumption import fuel_consumption_visualization, fuel_profile_visualization
from genetic_agorithm import GeneticAlgorithm
from class_vehicle import Vehicle
from class_customer import Customer
from customers_depot_graph import Customers_depot
from visualtization_of_roads import road_for_vehicles
import matplotlib.pyplot as plt

def create_distance_matrix(clients):
    n = len(clients)
    matrix = np.zeros((n,n))

    for i in range(n):
        for j in range(n):
            matrix[i][j] = clients[i].distance_to(clients[j])
    return matrix

def main():
    
    print("Option 1: Use list of depot, customers and fuel stations" \
    "nOption 2: Generate random customers with depot and fuel stations")
    option = int(input("Choose option (1 or 2): "))
    if option == 1:
        #list of customers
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
        #depot
        customers = [Customer(0,0,0,0, 'depot'),]
        #customers random
        m = random.randint(5, 15)
        for n in range (1,m):
            x = random.randint(-100,100)
            y = random.randint(-100,100)
            delivery = random.randint(1,5)
            customers.append(Customer(n,x,y,delivery, 'customer'))
        #stacja paliw
        customers.append(Customer(m,-50,-50,0,'fuel_station'))
        customers.append(Customer(m+1,50,50,0,'fuel_station'))

    #depot
    depot = customers[0]
    print("Customers:")
    for customer in customers:
        print(f"  {customer.id}: ({customer.x}, {customer.y}) - Delivery: {customer.delivery}")

    #vehicles
    vehicles = [Vehicle(0,7,depot, 30, 10),
                Vehicle(1,7,depot, 30, 10),
                Vehicle(2,7,depot, 30, 10),
                Vehicle(3,5,depot, 20, 8),
                Vehicle(4,5,depot, 20, 8),
                Vehicle(5,5,depot, 20, 8),]
    
    #matrix of the customers
    distance_matrix = create_distance_matrix(customers)
    #print(distance_matrix)
    #plot of the customers
    #types = ["depot", "customer", "fuel_station"]
    Customers_depot(customers)

    population_size = 100
    generations = 1000
    mutation_rate = 0.1
      
    gen_algorithm = GeneticAlgorithm(distance_matrix, customers, vehicles, population_size, generations, mutation_rate)
    best = gen_algorithm.run()

    print(best)
    solution, fitness = best

    road_for_vehicles(customers, solution, vehicles)
    fuel_consumption_visualization(solution, gen_algorithm, customers)
    fuel_profile_visualization(solution, gen_algorithm)

    for i, route in enumerate(solution):
        vehicle = vehicles[i]
        vehicle.make_route(route, customers)
        print(f"\nVehicle {i}")
        for trip in vehicle.route:
            print(f"Vehicle {i}: depot -> {trip} -> depot")
  

if __name__ == "__main__":
    main()