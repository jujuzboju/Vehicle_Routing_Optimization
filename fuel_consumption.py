import matplotlib.pyplot as plt
import numpy as np

import genetic_agorithm
def fuel_consumption_visualization(solution, gen_algorithm, customers):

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

def vehicle_fuel_profile(gen_algorithm, vehicle_idx, route):

    vehicle = gen_algorithm.vehicles[vehicle_idx]
    fuel = vehicle.fuel
    load = 0
    current = 0
    fuel_history = [fuel]
    distance_history = [0]
    total_distance = 0

    for dest in route:

        load += gen_algorithm.customers[dest - 1].delivery
        distance = gen_algorithm.distance_matrix[current][dest]
        consumption_per_km = (vehicle.average_burning + load) / 100

        fuel_used = distance * consumption_per_km

        fuel -= fuel_used

        total_distance += distance

        distance_history.append(total_distance)
        fuel_history.append(fuel)

        current = dest

    # powrót do depotu
    distance_back = gen_algorithm.distance_matrix[current][0]

    fuel_used = distance_back * (
        vehicle.average_burning / 100
    )

    fuel -= fuel_used

    total_distance += distance_back

    distance_history.append(total_distance)
    fuel_history.append(fuel)

    return distance_history, fuel_history

def fuel_profile_visualization(solution, gen_algorithm):

    plt.figure(figsize=(10, 6))

    for vehicle_idx, route in enumerate(solution):

        distance, fuel = (vehicle_fuel_profile(
                gen_algorithm,
                vehicle_idx,
                route
            )
        )

        plt.plot(
            distance,
            fuel,
            marker="o",
            linewidth=2,
            label=f"Vehicle {vehicle_idx}"
        )

    plt.xlabel("Distance [km]")
    plt.ylabel("Remaining fuel")
    plt.title("Fuel level during route")
    plt.legend()
    plt.grid(True)

    plt.show()