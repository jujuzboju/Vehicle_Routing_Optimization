import matplotlib.pyplot as plt
from networkx import nodes

def plot_customers_depot(customers):

    depot_legend = False
    customer_legend = False
    fuel_station_legend = False
    for types in customers:
        if types.type == "depot":
            depot = customers[0]
            plt.scatter(depot.x, depot.y, c="lime", s=120, marker="D", label="Depot"
                        if not depot_legend else None)
            depot_legend = True
            plt.text(depot.x, depot.y, "Depot")
        elif types.type  == "customer":
            plt.scatter(types.x, types.y, c="black", s=60, marker="o", label="Customer"
                        if not customer_legend else None)
            plt.text(types.x, types.y, f"{types.id}")
            customer_legend = True
        elif types.type  == "fuel_station":
            plt.scatter(types.x, types.y, c="dodgerblue", s=100, marker= "*",label="Fuel Station"
                        if not fuel_station_legend else None)
            plt.text(types.x, types.y, "Fuel Station")
            fuel_station_legend = True

    plt.legend()
    plt.title("VRP Graph with Customers, Depot, and Fuel Stations")
    plt.legend()
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()