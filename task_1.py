import networkx as nx
import pandas as pd

G = nx.DiGraph()

edges = [
    ('Terminal 1', 'Warehouse 1', 25),
    ('Terminal 1', 'Warehouse 2', 25),
    ('Terminal 1', 'Warehouse 3', 25),
    ('Terminal 2', 'Warehouse 3', 25),
    ('Terminal 2', 'Warehouse 4', 25),
    ('Terminal 2', 'Warehouse 2', 25),
    ('Warehouse 1', 'Store 1', 15),
    ('Warehouse 1', 'Store 2', 10),
    ('Warehouse 1', 'Store 3', 20),
    ('Warehouse 2', 'Store 4', 15),
    ('Warehouse 2', 'Store 5', 10),
    ('Warehouse 2', 'Store 6', 25),
    ('Warehouse 3', 'Store 7', 20),
    ('Warehouse 3', 'Store 8', 15),
    ('Warehouse 3', 'Store 9', 10),
    ('Warehouse 4', 'Store 10', 20),
    ('Warehouse 4', 'Store 11', 10),
    ('Warehouse 4', 'Store 12', 15),
    ('Warehouse 4', 'Store 13', 5),
    ('Warehouse 4', 'Store 14', 10)
]

for u, v, c in edges:
    G. add_edge(u, v, capacity=c)

G.add_node('Source')
G.add_node('Stack')    

G.add_edge('Source', 'Terminal 1', capacity=60)
G.add_edge('Source', 'Terminal 2', capacity=60)

for i in range(1, 15):
    G.add_edge(f'Store {i}', 'Stack', capacity=9999)

flow_value, flow_dict = nx.maximum_flow(G, 'Source', 'Stack', flow_func=nx.algorithms.flow.edmonds_karp) 
print("Максимальний потік: ", flow_value, "одиниць.")  

records = []

for terminal in ['Terminal 1', 'Terminal 2']:
    for shop in [f'Store {i}' for i in range(1, 15)]:
        flow = 0

        for warehouse in [f'Warehouse {j}' for j in range(1, 5)]:
            if warehouse in flow_dict[terminal] and shop in flow_dict[warehouse]:
                flow += flow_dict[warehouse][shop]

        if flow > 0:
            records.append([terminal, shop, flow])

df = pd.DataFrame(records, columns=['Terminal', 'Store', 'Actual flow (units)'])      
print(df)       