import random

from matplotlib import colors
from matplotlib.pylab import norm
from genetic_agorithm import GeneticAlgorithm
from class_vehicle import Vehicle
from class_customer import Customer
from customers_depot_graph import Customers_depot
from visualtization_of_roads import road_for_vehicles
import numpy as np
import matplotlib.pyplot as plt

def create_distance_matrix(clients):
    n = len(clients)
    matrix = np.zeros((n,n))

    for i in range(n):
        for j in range(n):
            matrix[i][j] = clients[i].distance_to(clients[j])
    return matrix

def main():
    
    #customers
    customers = [Customer(0,0,0,0),]
    m = random.randint(2, 15)
    for n in range (1,m):
        x = random.randint(-100,100)
        y = random.randint(-100,100)
        delivery = random.randint(1,5)
        customers.append(Customer(n,x,y,delivery))
    #depot
    depot = customers[0]
    print("Customers:")
    for customer in customers:
        print(f"  {customer.id}: ({customer.x}, {customer.y}) - Delivery: {customer.delivery}")

    #vehicles
    vehicles = [Vehicle(0,7,depot, 90, 10),
                Vehicle(1,7,depot, 90, 10),
                Vehicle(2,7,depot, 90, 10),
                Vehicle(3,5,depot, 60, 8),
                Vehicle(4,5,depot, 60, 8),
                Vehicle(5,5,depot, 60, 8),]
    

    #matrix of the customers
    distance_matrix = create_distance_matrix(customers)
    #print(distance_matrix)
    #plot of the customers
    Customers_depot(customers)

    population_size = 10
    generations = 50
    mutation_rate = 0.1
      
    gen_algorithm = GeneticAlgorithm(distance_matrix, customers, vehicles, population_size, generations, mutation_rate)
    best = gen_algorithm.run()

    print(best)
    solution, fitness = best

    #temp  visualitzation of fuel consumption
    fuel_per_vehicle = []

    for i, route in enumerate(solution):
        fuel = gen_algorithm.vehicle_fuel_cost(i, route)
        fuel_per_vehicle.append(fuel)
    fuel_per_vehicle = np.array(fuel_per_vehicle)

    # normalize 0 → 1
    norm = (fuel_per_vehicle - fuel_per_vehicle.min()) / (fuel_per_vehicle.max() - fuel_per_vehicle.min() + 1e-9)

    colors = plt.cm.RdYlGn_r(norm)  # red = high fuel, green = low fuel
    plt.bar(range(len(fuel_per_vehicle)), fuel_per_vehicle, color=colors)
    plt.xlabel("Vehicle ID")
    plt.ylabel("Fuel consumption")
    plt.title("Fuel consumption per vehicle")
    plt.show()

    road_for_vehicles(customers, solution,vehicles)

    for i, route in enumerate(solution):
        vehicle = vehicles[i]
        vehicle.make_route(route, customers)
        print(f"\nVehicle {i}")
        for trip in vehicle.route:
            print(f"Vehicle {i}: depot -> {trip} -> depot")
  

if __name__ == "__main__":
    main()