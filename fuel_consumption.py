import matplotlib.pyplot as plt
import numpy as np
import genetic_agorithm

def vehicle_fuel_profile(gen_algorithm, vehicle_idx, route):

    vehicle = gen_algorithm.vehicles[vehicle_idx]
    max_fuel = vehicle.fuel
    fuel = max_fuel
    load = 0
    current = 0
    fuel_history = [fuel]
    distance_history = [0]
    total_distance = 0

    for dest in route:

        distance = gen_algorithm.distance_matrix[current][dest]
        consumption_per_km = vehicle.average_burning / 100

        fuel_used = distance * consumption_per_km

        fuel -= fuel_used

        total_distance += distance

        distance_history.append(total_distance)
        fuel_history.append(fuel)

        #refill if destination is a fuel station
        if gen_algorithm.customers[dest].type == "fuel_station":
            fuel = max_fuel
            distance_history.append(total_distance)
            fuel_history.append(fuel)

        current = dest

    # powrót do depotu
    distance_back = gen_algorithm.distance_matrix[current][0]

    fuel_used = distance_back * (vehicle.average_burning / 100)

    fuel -= fuel_used

    total_distance += distance_back

    distance_history.append(total_distance)
    fuel_history.append(fuel)

    return distance_history, fuel_history

def fuel_profile_visualization(solution, gen_algorithm):

    plt.figure(figsize=(10, 6))
    colors = ["red", "blue", "green", "orange", "purple", "cyan"]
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
            color=colors[vehicle_idx % len(colors)],
            label=f"Vehicle {vehicle_idx}"
        )

    plt.xlabel("Distance [km]")
    plt.ylabel("Remaining fuel")
    plt.title("Fuel level during route")
    plt.legend()
    plt.grid(True)

    plt.show()