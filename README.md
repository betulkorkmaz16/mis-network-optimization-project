# E-Commerce Logistics Route Optimization

## 1. Real-World Problem Context
In the e-commerce and logistics industry, minimizing transportation costs while ensuring timely deliveries is a daily operational challenge. "Marmara Logistics", a hypothetical large-scale e-commerce distributor, dispatches dozens of delivery trucks daily from its Main Headquarters in Gebze (Kocaeli) to its Southern Regional Depot in Adana. Without a standardized routing protocol, truck drivers often choose different highways, leading to fluctuating fuel expenditures and unpredictable delivery times.

## 2. Problem Definition
The primary objective of this project is to find the most cost-effective and time-efficient route between the Gebze HQ and the Adana Depot. By determining the shortest path based on highway distances, the company can standardize the route for its entire fleet, thereby minimizing total kilometers driven, reducing fuel consumption, and lowering fleet maintenance costs.

## 3. Network Model
This logistics challenge is formulated as a **Shortest Path Problem**. 
* The network models the highway system connecting major cities and junctions in Turkey.
* The goal is to find a path between two designated vertices (source and destination) in a graph such that the sum of the weights of its constituent edges is minimized.

## 4. Nodes and Edges
* **Nodes (8):** Represent the key cities and highway junctions along the potential routes. 
  * `Gebze_HQ` (Source)
  * `Sakarya`, `Eskisehir`, `Ankara`, `Konya`, `Aksaray`, `Nigde` (Waypoints/Hubs)
  * `Adana_Depot` (Destination)
* **Edges (12):** Represent the available intercity highways connecting these nodes.
* **Weights:** Represent the physical distance between two nodes in kilometers (`Distance_KM`).

## 5. Selected Algorithm
The project utilizes **Dijkstra's Algorithm** (implemented via NetworkX's `shortest_path` function). Dijkstra's algorithm is the industry standard for finding the shortest paths between nodes in a graph. It works by systematically calculating the shortest distance from the source to all other nodes until it reaches the target destination, ensuring the mathematically absolute shortest route is found.

## 6. Python Implementation
The analytical model was developed in Python using the following libraries:
* `pandas`: Used to import the hypothetical routing data from a structured `.csv` file.
* `networkx`: Used to construct the undirected weighted graph and execute Dijkstra's shortest path algorithm.
* `matplotlib.pyplot`: Used to generate a network topology map, visually distinguishing the optimal route (in thick red) from the suboptimal alternative highways (in gray).

## 7. Results
The algorithm successfully evaluated all possible highway combinations and identified the optimal route.

**Optimal Route (Node Sequence):**
Gebze_HQ -> Sakarya -> Ankara -> Aksaray -> Adana_Depot

**Total Minimum Distance:** 790 KM

![Network Visualization](results/network_visualization.png)

## 8. Managerial Interpretation
From a strategic management perspective, standardizing fleet operations through data-driven network optimization yields massive financial returns. 

If a driver relied on traditional navigation or personal preference, they might easily choose the route via *Eskisehir -> Konya -> Nigde* which totals **950 KM**. By enforcing the algorithmic optimal route of **790 KM**, the company saves **160 KM per trip**. 

**ROI Impact:** For a logistics fleet dispatching 50 trucks daily on this specific route, the algorithm prevents **8,000 kilometers of unnecessary driving every single day**. Over a year, this translates to millions of liras saved in diesel fuel costs, reduced carbon footprint, and significantly extended vehicle lifespans.

## 9. How to Run the Code
To reproduce this analysis locally, follow these instructions:

1. Clone this repository to your local machine.
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt