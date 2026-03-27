from genetic_agorithm import GeneticAlgorithm
from class_vehicle import Vehicle
from class_customer import Customer
from customers_depot_graph import Customers_depot
from visualtization_of_roads import road_for_vehicles
import numpy as np

def create_distance_matrix(store, clients):
    n = len(clients) + 1
    matrix = np.zeros((n,n))

    for i in range(n):
        for j in range(n):
            if i == 0:
                matrix[i][j] = store.distance_to(clients[j-1])
            elif j == 0:
                matrix[i][j] = clients[i-1].distance_to(store)
            else:
                matrix[i][j] = clients[i-1].distance_to(clients[j-1])
    return matrix

def main():

    #depot
    depot = Customer(0,0,0,0)
    #vehicles
    vehicles = [Vehicle(0,5,depot),
                Vehicle(1,5,depot),
                Vehicle(2,5,depot)]
    #customers
    customers = [Customer (1,50,50,1),
                Customer (2,10,20,2),
                Customer (3,20,40,1),
                Customer (4,60,70,3),
                Customer (5,80,10,2)]

    #matrix of the customers
    distance_matrix = create_distance_matrix(depot, customers)
    print(distance_matrix)
    #plot of the customers
    Customers_depot(depot, customers)

    population_size = 10
    generations = 50
    mutation_rate = 0.1
      
    gen_algorithm = GeneticAlgorithm(distance_matrix, customers, vehicles, population_size, generations, mutation_rate)
    best = gen_algorithm.run()

    print(best)
    solution, fitness = best

    road_for_vehicles(depot, customers, solution)

    for i, route in enumerate(solution):
        print(f"Vehicle {i}: depot -> {route} -> depot")
  

if __name__ == "__main__":
    main()