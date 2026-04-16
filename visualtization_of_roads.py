import matplotlib.pyplot as plt
def road_for_vehicles(customers, solution,vehicles):
    colors = ["red", "blue", "green", "orange"]
    depot = customers[0]
    plt.figure()
    for i, route in enumerate(solution):
        color = colors[i%len(colors)]
        capacity = vehicles[i].capacity
        trips = []
        current_trip = []
        load = 0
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
        for trip in trips:
            prev = depot

            for customer_id in trip:
                current = customers[customer_id]

                plt.annotate(
                    "",
                    xy=(current.x, current.y),
                    xytext=(prev.x, prev.y),
                    arrowprops=dict(
                        arrowstyle="->",
                        color=color,
                        linestyle="--",
                        lw=2
                    )
                )

                prev = current

            # powrót do depotu
            plt.annotate(
                "",
                xy=(depot.x, depot.y),
                xytext=(prev.x, prev.y),
                arrowprops=dict(
                    arrowstyle="->",
                    color=color,
                    linestyle="--",
                    lw=2
                )
            )

    # punkty
    for c in customers:
        plt.scatter(c.x, c.y, color="black")
        plt.text(c.x + 1, c.y + 1, str(c.id))

    plt.scatter(depot.x, depot.y, c="black", s=150, marker="s", label="Depot")

    plt.title("VRP Solution (poprawne trasy)")
    plt.grid(True)
    plt.legend()
    plt.axis("equal")
    plt.show()
            