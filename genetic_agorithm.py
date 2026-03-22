import numpy as np
import random

class GeneticAlgorithm:
    def __init__(self, distance_matrix: np.ndarray, num_vehicles: int, population_size: int, generations: int, mutation_rate: float):
        self.distance_matrix = distance_matrix
        self.num_destinations = distance_matrix.shape[0]
        self.num_vehicles = num_vehicles
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate

    def create_individual(self) -> np.ndarray:
        """Create a random individual
        returns array with dimentions:
        0: vehicle
        1: destination
        2: order of delivery"""

        individual = np.zeros((self.num_vehicles, self.num_destinations, self.num_destinations), dtype=bool)

        combinations = [(v, d) for v in range(self.num_vehicles) for d in range(self.num_destinations)]
        random.shuffle(combinations)
        
        pass

    def fitness(self, individual: np.ndarray) -> float:
        """Evaluate the fitness of an individual"""
        pass

    def select_parents(self, population: list) -> tuple[np.ndarray, np.ndarray]:
        """Select parents based on fitness"""
        pass

    def crossover(self, parent1: np.ndarray, parent2: np.ndarray) -> np.ndarray:
        """Perform crossover between two parents to create offspring"""
        pass

    def mutate(self, individual: np.ndarray) -> np.ndarray:
        """Mutate an individual based on the mutation rate"""
        pass

    def run(self) -> list:
        """Main loop of the genetic algorithm"""

        population = [self.create_individual() for _ in range(self.population_size)]
        
        for generation in range(self.generations):
            fitness_scores = [self.fitness(ind) for ind in population]
            new_population = []
            
            for _ in range(self.population_size):
                parent1, parent2 = self.select_parents(population)
                offspring = self.crossover(parent1, parent2)
                mutated_offspring = self.mutate(offspring)
                new_population.append(mutated_offspring)
            
            population = new_population
        
        best_individual = max(population, key=self.fitness)
        return best_individual