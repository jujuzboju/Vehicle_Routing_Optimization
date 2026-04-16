from genetic_agorithm import GeneticAlgorithm
from class_vehicle import Vehicle
from class_customer import Customer
from customers_depot_graph import Customers_depot
from visualtization_of_roads import road_for_vehicles
import numpy as np

def create_distance_matrix(clients):
    n = len(clients)
    matrix = np.zeros((n,n))

    for i in range(n):
        for j in range(n):
            matrix[i][j] = clients[i].distance_to(clients[j])
    return matrix

def main():

    #customers
    customers = [Customer(0,0,0,0),
                Customer (1,50,50,2),
                Customer (2,10,20,4),
                Customer (3,-20,40,3),
                Customer (4,60,70,1),
                Customer (5,80,10,3)]
    depot = customers[0]
    #vehicles
    vehicles = [Vehicle(0,7,depot),
                Vehicle(1,6,depot),
                Vehicle(2,5,depot)]

    #matrix of the customers
    distance_matrix = create_distance_matrix(customers)
    print(distance_matrix)
    #plot of the customers
    Customers_depot(customers)

    population_size = 10
    generations = 50
    mutation_rate = 0.1
      
    gen_algorithm = GeneticAlgorithm(distance_matrix, customers, vehicles, population_size, generations, mutation_rate)
    best = gen_algorithm.run()

    print(best)
    solution, fitness = best

    road_for_vehicles(customers, solution,vehicles)

    for i, route in enumerate(solution):
        vehicle = vehicles[i]
        vehicle.make_route(route, customers)
        print(f"\nVehicle {i}")
        for trip in vehicle.route:
            print(f"Vehicle {i}: depot -> {trip} -> depot")
  

if __name__ == "__main__":
    main()