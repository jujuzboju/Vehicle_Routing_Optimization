import matplotlib.pyplot as plt
#do zmiany
def Customers_depot(customers):
    depot = customers[0]
    xs = [c.x for c in customers]
    ys = [c.y for c in customers]

    plt.scatter(xs, ys)

    for c in customers:
        plt.text(c.x, c.y, f"{c.id}")
    
    plt.scatter(depot.x, depot.y, c="black", s=120, label="Depot")
    plt.text(depot.x, depot.y, "Depot")
    plt.title("VRP Customers")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()