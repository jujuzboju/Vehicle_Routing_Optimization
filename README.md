
# vehicle_routing_optimization

A Python project that solves a vehicle routing problem using a genetic algorithm. The scenario includes vehicle capacity and fuel constraints. The customers graph may include fuel stations for refueling.
The cost function minimizes total distance traveled and fuel purchased at stations.

Requirements
- Python 3.8 or newer
- numpy
- matplotlib

How to use:
1. Configure the problem and solver in `main.py` (e.g. `POPULATION_SIZE`, `GENERATIONS`, `MUTATION_RATE`).
2. Run the solver: `python main.py`
3. Choose whether to use the sample data or generate random customers and view the plots.

Project files
- `main.py` — entry point and example scenarios
- `genetic_agorithm.py` — genetic algorithm implementation
- `class_customer.py`, `class_vehicle.py` — data models
- `customers_depot_graph.py`, `visualtization_of_roads.py`, `fuel_consumption.py` — plotting utilities

