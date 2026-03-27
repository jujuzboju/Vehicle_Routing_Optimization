from genetic_agorithm import GeneticAlgorithm
import numpy as np

def main():
    # Example distance matrix (symmetric, with zeros on the diagonal)
    distance_matrix = np.array([[0, 15, 20, 35, 20],
                                [15, 0, 15, 70, 55],
                                [20, 15, 0, 90, 85],
                                [35, 70, 90, 0, 10],
                                [20, 55, 85, 10, 0]])
    
    num_vehicles = 3
    population_size = 10
    generations = 50
    mutation_rate = 0.1

    gen_algorithm = GeneticAlgorithm(distance_matrix, num_vehicles, population_size, generations, mutation_rate)
    best = gen_algorithm.run()

    print(best)
    

if __name__ == "__main__":
    main()