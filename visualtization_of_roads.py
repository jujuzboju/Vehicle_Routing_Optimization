import matplotlib.pyplot as plt
def road_for_vehicles(depot, customers, solution):
    colors = ["red", "blue", "green", "orange"]
    for i, route in enumerate(solution):
        x = [depot.x]
        y = [depot.y]
        for customer_id in route:
            x.append(customers[customer_id - 1].x)
            y.append(customers[customer_id - 1].y)

        x.append(depot.x)
        y.append(depot.y)

        plt.plot(x,y, marker='o', color =colors[i%len(colors)], label = f"Vehicle {i}")

    for c in customers:
        plt.text(c.x, c.y, str(c.id))

    plt.scatter(depot.x, depot.y, c="black", s=120, label="Depot")

    plt.legend()
    plt.grid(True)
    plt.title("VRP Solution")
    plt.show()