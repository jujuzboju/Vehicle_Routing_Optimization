import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
def road_for_vehicles(customers, solution, vehicles):
    fig, (ax_graph, ax_legend) = plt.subplots(1, 2, figsize=(12, 6), gridspec_kw={'width_ratios': [3, 1]})
    y = 1.0
    colors = ["red", "blue", "green", "orange", "purple", "cyan"]
    depot = next(c for c in customers if c.type == "depot")
    for i, route in enumerate(solution):
        vehicle = vehicles[i]
        color = colors[i % len(colors)]
        capacity = vehicle.capacity
        trips = []
        current_trip = []
        load = 0
        
        #podział na kursy
        for customer_id in route:
            demand = customers[customer_id].delivery
            if load + demand > capacity:
                trips.append(current_trip)
                current_trip = []
                load = 0

            current_trip.append(customer_id)
            load += demand
        if current_trip:
            trips.append(current_trip)
        def format_node(node_id, customers):
            if customers[node_id].type == "fuel_station":
                return "FS"
            return str(node_id)
        route_string = "depot"
        for trip in trips: 
            formatted_trip = [format_node(c, customers) for c in trip]
            route_string += f" → [{', '.join(formatted_trip)}] → depot"
        ax_legend.text(
            0,
            y,
            f"Vehicle {vehicle.id}: \n{route_string}",
            color = color,
            fontsize=9,
            wrap=True,
            verticalalignment="top",
        )
        y -= 0.2

        for trip_number,trip in enumerate(trips):
            route_x = [depot.x]
            route_y = [depot.y]

            for customer_id in trip:
                types = customers[customer_id]
                route_x.append(types.x)
                route_y.append(types.y)

            route_x.append(depot.x)
            route_y.append(depot.y)

            ax_graph.plot(route_x, route_y, "--", color=color, linewidth=2)
            # podpis pojazdu przy pierwszym punkcie kursu
            if trip:
                first = customers[trip[0]]
                ax_graph.text(first.x, first.y + 5, f"V{vehicle.id}", color=color, fontsize=9, fontweight="bold")

    depot_legend = False
    customer_legend = False
    fuel_station_legend = False
    for types in customers:
        if types.type == "depot":
            depot = customers[0]
            ax_graph.scatter(depot.x, depot.y, c="lime", s=120, marker="D", label="Depot"
                        if not depot_legend else None)
            depot_legend = True
            ax_graph.text(depot.x, depot.y, "Depot")
        elif types.type == "customer":
            ax_graph.scatter(types.x, types.y, c="black", s=60, marker="o", label="Customer"
                        if not customer_legend else None)
            ax_graph.text(types.x, types.y, f"{types.id}")
            customer_legend = True
        elif types.type == "fuel_station":
            ax_graph.scatter(types.x, types.y, c="dodgerblue", s=100, marker= "*",label="Fuel Station"
                        if not fuel_station_legend else None)
            ax_graph.text(types.x, types.y, "Fuel Station")
            fuel_station_legend = True

    ax_legend.axis("off")
    ax_graph.set_title("VRP Solution (poprawne trasy)")
    ax_graph.grid(True)
    ax_graph.legend()
    ax_graph.axis("equal")
    plt.show()