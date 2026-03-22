from genetic_agorithm import GeneticAlgorithm
import numpy as np

def main():
    # Example distance matrix (symmetric, with zeros on the diagonal)
    distance_matrix = np.array([[0, 10, 20, 30],
                                [10, 0, 15, 25],
                                [20, 15, 0, 35],
                                [30, 25, 35, 0]])
    
    num_vehicles = 3
    population_size = 50
    generations = 100
    mutation_rate = 0.01

    gen_algorithm = GeneticAlgorithm(distance_matrix, num_vehicles, population_size, generations, mutation_rate)
    
    parent_1 = gen_algorithm.create_individual()
    parent_2 = gen_algorithm.create_individual()
    offspring = gen_algorithm.crossover(parent_1, parent_2)

    print("Parent 1:")
    for vehicle in range(parent_1.shape[0]):
        print(f"Vehicle {vehicle}:")
        print(parent_1[vehicle])

    print("\nParent 2:")
    for vehicle in range(parent_2.shape[0]):
        print(f"Vehicle {vehicle}:")
        print(parent_2[vehicle])

    print("\nOffspring:")
    for vehicle in range(offspring.shape[0]):
        print(f"Vehicle {vehicle}:")
        print(offspring[vehicle])

if __name__ == "__main__":
    main()