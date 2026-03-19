**Q2: UGV Path Planning with Static Obstacles**



**1.DESCRIPTION**



\*This program simulates an Unmanned Ground Vehicle (UGV) navigating in a grid environment with predefined(static) obstacles.



**2. OBJECTIVE**



\* To find the shortest path from start to goal and to avoid obstacles in a grid-based environment.



**3. FEATURES**



\* Grid-based map (e.g., 20x20 or 70x70)

\* Random obstacle generation

\* Supports different obstacle densities:



&nbsp; -Low (0.1)

&nbsp; - Medium (0.2)

&nbsp; - High (0.3)



**4. REQUIREMENTS**



\* Python3



**5. INPUT**



\* Grid size

\* Obstacle density

\* Start position(0,0) and goal position(19,19)



**6. OUTPUT**



\* Shortest path from start to goal

\* Path that represents coordinates



**Example:**

Path: \[(0,0), (0,1), (1,1), ..., (19,19)]



**7. HOW TO RUN**



1\. Open terminal

2\. Run:

&nbsp;  python ugv\_static.py



**8. ALGORITHM USED**



\* Dijkstra’s Algorithm on grid



**9. MEASURES OF EFFECTIVENESS**



\* Path length

\* Nodes explored

\* Execution time

\* Success rate (path found or not)



**10. CONCLUSION**



The program demonstrates efficient navigation in environments with known obstacles using shortest path algorithms.



