from genetic_agorithm import GeneticAlgorithm
import numpy as np

def main():
    # Example distance matrix (symmetric, with zeros on the diagonal)
    distance_matrix = np.array([[0, 10, 20, 30, 40],
                                [10, 0, 15, 25, 35],
                                [20, 15, 0, 35, 45],
                                [30, 25, 35, 0, 50],
                                [40, 35, 45, 50, 0]])
    
    num_vehicles = 2
    population_size = 50
    generations = 100
    mutation_rate = 0.01

    gen_algorithm = GeneticAlgorithm(distance_matrix, num_vehicles, population_size, generations, mutation_rate)
    
    parent_1 = gen_algorithm.create_individual()
    parent_2 = gen_algorithm.create_individual()
    offspring = gen_algorithm.crossover(parent_1, parent_2)

    print("Parent 1:", parent_1)
    print("Parent 2:", parent_2)
    print("Offspring:", offspring)

if __name__ == "__main__":
    main()