import numpy as np
import random
from class_customer import Customer
from class_vehicle import Vehicle

class GeneticAlgorithm:

    class Individual:
        def __init__(self, routes: tuple, ga: 'GeneticAlgorithm'):
            self.routes = routes
            self.giant_route, self.route_lengths = self.make_giant_route_notation()
            self.fitness = self.calculate_fitness(ga.customers, ga.vehicles, ga.distance_matrix)
            self.ga = ga

            self.refils = dict()
        
        def make_giant_route_notation(self) -> tuple[list, list]:
            """Convert individual to giant route notation"""
            giant_route = []
            route_lengths = []

            for vehicle in self.routes:
                giant_route.extend(vehicle)
                route_lengths.append(len(vehicle))

            return giant_route, route_lengths
        
        def calculate_fitness(self, customers: list, vehicles: list, distance_matrix: np.ndarray) -> float:
            """Evaluate the fitness of an individual"""

            total_distance = 0
            
            for i, vehicle in enumerate(self.routes):
                if not vehicle:  # Skip empty routes
                    continue
                
                # Start from the depot
                current_location = 0
                load = 0
                
                for dest in vehicle:
                    load += customers[dest].delivery
                    if load > vehicles[i].capacity: # If load would exceed capacity
                        total_distance += distance_matrix[current_location][0] + distance_matrix[0][dest]  # Return to depot and go to destination
                        load = customers[dest].delivery  # Reset load after returning to depot
                    else:
                        total_distance += distance_matrix[current_location][dest]
                        
                    current_location = dest
                
                # Return to the depot
                total_distance += distance_matrix[current_location][0]
            
            return -(total_distance)
        
        def get_fitness(self) -> float:
            return self.fitness
    
    def __init__(
        self,
        distance_matrix: np.ndarray,
        customers: list,
        vehicles: list,
        population_size: int,
        generations: int,
        mutation_rate: float = 0.1,
        double_split_rate: float = 0.5,
    ):
        self.distance_matrix = distance_matrix
        self.num_destinations = distance_matrix.shape[0] - 1  # Exclude the depot
        self.vehicles = vehicles
        self.num_vehicles = len(vehicles)
        self.customers = customers
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.double_split_rate = double_split_rate

    def create_individual_routes(self) -> tuple:
        """Create a random individual
        returns a list of vehicles, each containing a list of destinations in the order they will be visited"""
        routes = tuple([] for _ in range(self.num_vehicles))
        destinations = list(range(1, self.num_destinations + 1))  # Exclude the depot
        random.shuffle(destinations)

        for dest in destinations:
            vehicle = random.randint(0, self.num_vehicles - 1)
            routes[vehicle].append(dest)

<<<<<<< HEAD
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
=======
        return routes
>>>>>>> ed0837c77d60d0866e851abed67f933f796f2dac

    def read_giant_route_notation(self, giant_route: list, route_lengths: list) -> tuple:
        """Convert giant route notation to individual"""

<<<<<<< HEAD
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
=======
        if len(giant_route) != self.num_destinations:
            raise ValueError("Giant route length does not match number of destinations")
        if sum(route_lengths) != self.num_destinations:
            raise ValueError("Route lengths do not sum up to number of destinations")

        routes = list([] for _ in range(self.num_vehicles))
        sum_route_length = 0

        for vehicle_idx in range(self.num_vehicles):
            routes[vehicle_idx] = giant_route[sum_route_length:sum_route_length + route_lengths[vehicle_idx]]
            sum_route_length += route_lengths[vehicle_idx]

        return tuple(routes)
>>>>>>> ed0837c77d60d0866e851abed67f933f796f2dac
    
    def calculate_selection_probs(self, fitness_scores: list) -> list:
        """Calculate selection probabilities based on fitness scores."""

        ranked_population = sorted(enumerate(fitness_scores), key=lambda score: score[1], reverse=True)
        selection_probs = [self.population_size - rank for rank in range(len(ranked_population))]
        total_probs = sum(selection_probs)
        selection_probs = [prob / total_probs for prob in selection_probs]
        selection_probs = [selection_probs[idx] for idx, _ in ranked_population]

        return selection_probs

    def select_parents(self, population: list[Individual], selection_probs: list) -> tuple[Individual, Individual]:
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

    def crossover(self, parent1_giant_route: list, parent1_route_lengths: list, parent2_giant_route: list, parent2_route_lengths: list) -> tuple[list, list]:
        """Perform crossover between two parents to create offspring"""

        # Route crossover with optional double split
        double_split = True if random.random() < self.double_split_rate else False

        route_len = len(parent1_giant_route)

        if double_split:
            split_point_1 = random.randint(2, route_len - 1)
            offspring_split_1 = parent1_giant_route[:split_point_1]

            split_point_2 = random.randint(split_point_1 + 1, route_len)
            offspring_split_2 = parent1_giant_route[split_point_2:]
        else:
            split_point = random.randint(2, route_len)
            offspring_split_1 = parent1_giant_route[:split_point]
            offspring_split_2 = []

        parent2_remaining = [dest for dest in parent2_giant_route if dest not in offspring_split_1 and dest not in offspring_split_2]
        offspring = offspring_split_1 + parent2_remaining + offspring_split_2

        # Route lengths crossover
        split_point = random.randint(0, self.num_vehicles - 1)

        offspring_route_lengths_1 = parent1_route_lengths[:split_point]
        offspring_route_lengths_2 = parent2_route_lengths[split_point + 1:]
        missing_length = self.num_destinations - sum(offspring_route_lengths_1) - sum(offspring_route_lengths_2)

        if missing_length < 0: # Correct for negative missing length due to crossover
            l1_argmax = np.argmax(offspring_route_lengths_1)
            l2_argmax = np.argmax(offspring_route_lengths_2)
            if offspring_route_lengths_1[l1_argmax] > offspring_route_lengths_2[l2_argmax]:
                offspring_route_lengths_1[l1_argmax] += missing_length
            else:
                offspring_route_lengths_2[l2_argmax] += missing_length
            missing_length = 0

        offspring_route_lengths = offspring_route_lengths_1 + [missing_length] + offspring_route_lengths_2

        return offspring, offspring_route_lengths

    def mutate(self, giant_route: list, route_lengths: list) -> tuple[list, list]:
        """Mutate an individual based on the mutation rate"""

        while random.random() < self.mutation_rate:
            if random.random() < 0.5: # Swap two destinations
                dest1_idx, dest2_idx = random.sample(range(len(giant_route)), 2)
                giant_route[dest1_idx], giant_route[dest2_idx] = giant_route[dest2_idx], giant_route[dest1_idx]
                
            else: # change random vechicle route length
                vehicle_1_idx, vehicle_2_idx = random.sample(range(self.num_vehicles), 2)
                if route_lengths[vehicle_1_idx] > 0:
                    route_lengths[vehicle_1_idx] -= 1
                    route_lengths[vehicle_2_idx] += 1
        
        return giant_route, route_lengths

    def next_generation(self, population: list[Individual]) -> list:
        """Create the next generation of the population"""

        fitness_scores = [ind.get_fitness() for ind in population]
        selection_probs = self.calculate_selection_probs(fitness_scores)
        new_population = []
        
        for _ in range(self.population_size):
            parent1, parent2 = self.select_parents(population, selection_probs)
            offspring_route, offspring_route_lengths = self.crossover(parent1.giant_route, parent1.route_lengths, parent2.giant_route, parent2.route_lengths)
            mutated_offspring_route, mutated_offspring_route_lengths = self.mutate(offspring_route, offspring_route_lengths)

            offspring_routes = self.read_giant_route_notation(mutated_offspring_route, mutated_offspring_route_lengths)

            mutated_offspring = self.Individual(offspring_routes, self)

            new_population.append(mutated_offspring)

        return new_population


    def run(self) -> tuple[tuple, int]:
        """Main loop of the genetic algorithm"""

        #TODO: Implement early stopping

        population = [self.Individual(self.create_individual_routes(), self) for _ in range(self.population_size)]
        best_individual = max(population, key=lambda ind: ind.get_fitness())
        best_individual = (best_individual, best_individual.get_fitness())
        
        for generation in range(self.generations):

            population = self.next_generation(population)

            best_from_generation = max(population, key=lambda ind: ind.get_fitness())
            best_from_generation = (best_from_generation, best_from_generation.get_fitness())
            if best_from_generation[1] > best_individual[1]:
                best_individual = best_from_generation
        
        return best_individual[0].routes, best_individual[1]