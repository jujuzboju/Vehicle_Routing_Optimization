import matplotlib.pyplot as plt
def Customers_depot(depot, customers):

    xs = [c.x for c in customers]
    ys = [c.y for c in customers]

    plt.scatter(xs, ys)

    for c in customers:
        plt.text(c.x, c.y, f"{c.id}")
    
    plt.scatter(depot.x, depot.y, marker='s', s =120, label="Depot")
    plt.text(depot.x, depot.y, "Depot")
    plt.title("VRP Customers")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()