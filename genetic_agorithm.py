import numpy as np
import random
from class_customer import Customer
from class_vehicle import Vehicle

class GeneticAlgorithm:
    
    def __init__(self, distance_matrix: np.ndarray, customers: list, vehicles: list, population_size: int, generations: int, mutation_rate: float):
        self.distance_matrix = distance_matrix
        self.num_destinations = distance_matrix.shape[0] - 1  # Exclude the depot
        self.vehicles = vehicles
        self.num_vehicles = len(vehicles)
        self.customers = customers
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate

    def create_individual(self) -> tuple:
        """Create a random individual
        retuns a list of vehicles, each containing a list of destinations in the order they will be visited"""
        individual = tuple([] for _ in range(self.num_vehicles))
        destinations = list(range(1, self.num_destinations + 1))  # Exclude the depot
        random.shuffle(destinations)

        for dest in destinations:
            vehicle = random.randint(0, self.num_vehicles - 1)
            individual[vehicle].append(dest)

        return individual
    
    def vehicle_fuel_cost(self, vehicle_idx: int, route: list) -> float:

        vehicle = self.vehicles[vehicle_idx]

        fuel = vehicle.fuel  # starting fuel
        load = 0
        total_fuel_used = 0

        current = 0  # depot

        for dest in route:

            load += self.customers[dest - 1].delivery

            distance = self.distance_matrix[current][dest]

            # fuel increases with load
            consumption_per_km = (vehicle.average_burning + load) / 100

            fuel_used = distance * consumption_per_km

            total_fuel_used += fuel_used
            fuel -= fuel_used

            current = dest

        # return to depot
        distance_back = self.distance_matrix[current][0]
        fuel_used = distance_back * (vehicle.average_burning / 100)

        total_fuel_used += fuel_used

        return total_fuel_used

    def fitness(self, individual: tuple) -> float:
        """Evaluate the fitness of an individual"""

        total_fuel = 0
        
        for i, vehicle_route in enumerate(individual):
            if not vehicle_route:  # Skip empty routes
                continue
                      
            total_fuel += self.vehicle_fuel_cost(i, vehicle_route)
            # for dest in vehicle:
            #     load += self.customers[dest - 1].delivery
            #     if load > self.vehicles[i].capacity: # If load would exceed capacity
            #         total_distance += self.distance_matrix[current_location][0] + self.distance_matrix[0][dest]  # Return to depot and go to destination
            #         load = self.customers[dest - 1].delivery  # Reset load after returning to depot
            #     else:
            #         total_distance += self.distance_matrix[current_location][dest]
                    
            #     current_location = dest
            
            # # Return to the depot
            # total_distance += self.distance_matrix[current_location][0]
        
        return -(total_fuel)  # We want to minimize fuel, so we return the negative
    
    def calculate_selection_probs(self, fitness_scores: list) -> list:
        """Calculate selection probabilities based on fitness scores."""

        ranked_population = sorted(enumerate(fitness_scores), key=lambda score: score[1], reverse=True)
        selection_probs = [self.population_size - rank for rank in range(len(ranked_population))]
        total_probs = sum(selection_probs)
        selection_probs = [prob / total_probs for prob in selection_probs]
        selection_probs = [selection_probs[idx] for idx, _ in ranked_population]

        return selection_probs

    def select_parents(self, population: list, selection_probs: list) -> tuple[tuple, tuple]:
        """Select parents based on fitness"""
        population = population.copy()
        selection_probs = selection_probs.copy()

        parent1_idx = random.choices(range(len(population)), weights=selection_probs)[0]
        parent1 = population[parent1_idx]

        population.pop(parent1_idx)
        selection_probs.pop(parent1_idx)
        parent2_idx = random.choices(range(len(population)), weights=selection_probs)[0]
        parent2 = population[parent2_idx]

        return parent1, parent2

    def crossover(self, parent1: tuple, parent2: tuple) -> tuple:
        """Perform crossover between two parents to create offspring"""

        offspring = tuple([] for _ in range(self.num_vehicles))

        split_point = random.randint(2, self.num_destinations)

        for vehicle in range(self.num_vehicles):
            for dest in parent1[vehicle]:
                if dest < split_point:
                    offspring[vehicle].append(dest)
            
            for dest in parent2[vehicle]:
                if dest >= split_point:
                    offspring[vehicle].append(dest)              

        return offspring

    def mutate(self, individual: tuple) -> tuple:
        """Mutate an individual based on the mutation rate"""

        while random.random() < self.mutation_rate:
            if random.random() < 0.5: # Swap two destinations between two vehicles
                vehicle1, vehicle2 = random.sample(range(self.num_vehicles), 2)
                if individual[vehicle1] and individual[vehicle2]:  # Ensure both vehicles have at least one destination
                    dest1 = random.choice(individual[vehicle1])
                    dest2 = random.choice(individual[vehicle2])
                    individual[vehicle1].remove(dest1)
                    individual[vehicle2].remove(dest2)
                    individual[vehicle1].insert(random.randint(0, len(individual[vehicle1])), dest2)
                    individual[vehicle2].insert(random.randint(0, len(individual[vehicle2])), dest1)

            else: # Move a destination to randomly selected vehicle
                vehicle_from = random.randint(0, self.num_vehicles - 1)
                if individual[vehicle_from]:  # Ensure the vehicle has at least one destination
                    dest = random.choice(individual[vehicle_from])
                    individual[vehicle_from].remove(dest)
                    vehicle_to = random.randint(0, self.num_vehicles - 1)
                    individual[vehicle_to].insert(random.randint(0, len(individual[vehicle_to])), dest)
        
        return individual

    def next_generation(self, population: list) -> list:
        """Create the next generation of the population"""

        fitness_scores = [self.fitness(ind) for ind in population]
        selection_probs = self.calculate_selection_probs(fitness_scores)
        new_population = []
        
        for _ in range(self.population_size):
            parent1, parent2 = self.select_parents(population, selection_probs)
            offspring = self.crossover(parent1, parent2)
            mutated_offspring = self.mutate(offspring)
            new_population.append(mutated_offspring)

        return new_population


    def run(self) -> tuple[tuple, int]:
        """Main loop of the genetic algorithm"""

        #TODO: Implement early stopping

        population = [self.create_individual() for _ in range(self.population_size)]
        best_individual = max(population, key=self.fitness)
        best_individual = (best_individual, self.fitness(best_individual))
        
        for generation in range(self.generations):

            population = self.next_generation(population)

            best_from_generation = max(population, key=self.fitness)
            best_from_generation = (best_from_generation, self.fitness(best_from_generation))
            if best_from_generation[1] > best_individual[1]:
                best_individual = best_from_generation
        
        return best_individual