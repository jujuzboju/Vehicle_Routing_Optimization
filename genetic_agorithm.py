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
        orders = np.zeros(self.num_vehicles, dtype=int)

        for destination in range(self.num_destinations):
            vehicle = random.randint(0, self.num_vehicles - 1)
            order = orders[vehicle]
            orders[vehicle] += 1
            individual[vehicle, destination, order] = 1

        return individual

    def fitness(self, individual: np.ndarray) -> float:
        """Evaluate the fitness of an individual"""
        pass

    def select_parents(self, population: list) -> tuple[np.ndarray, np.ndarray]:
        """Select parents based on fitness"""
        pass

    def crossover(self, parent1: np.ndarray, parent2: np.ndarray) -> np.ndarray:
        """Perform crossover between two parents to create offspring"""

        offspring = np.zeros_like(parent1)
        split_point = random.randint(1, self.num_destinations - 1)
        print(f"Split point: {split_point}")

        parent1_genes = parent1[:, 0:split_point, :]
        parent2_genes = parent2[:, split_point:, :]

        offspring_orders = np.zeros(self.num_vehicles, dtype=int)
        
        for vehicle in range(parent1_genes.shape[0]):
            destination_order = np.argwhere(parent1_genes[vehicle, :, :])
            destination_order = destination_order[destination_order[:, 1].argsort()]
            for dest, order in destination_order:
                offspring[vehicle, dest, offspring_orders[vehicle]] = 1
                offspring_orders[vehicle] += 1

        for vehicle in range(parent2_genes.shape[0]):
            destination_order = np.argwhere(parent2_genes[vehicle, :, :])
            destination_order = destination_order[destination_order[:, 1].argsort()]
            for dest, order in destination_order:
                offspring[vehicle, dest + split_point, offspring_orders[vehicle]] = 1
                offspring_orders[vehicle] += 1

        return offspring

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