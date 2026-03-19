**Q3: UGV Navigation with Dynamic Obstacles**



**1. DESCRIPTION**



This program extends the obstacle model by introducing dynamic obstacles that may appear or move during navigation. 



**2. OBJECTIVE**



\* To handle unknown or moving obstacles and to construct a dynamically shortest path.



**3. FEATURES**



\* Real-time path replanning

\* Dynamic obstacle simulation

\* Adaptive navigation



**4. REQUIREMENTS**



\* Python3



**5. INPUT**



\* Grid size

\* Initial obstacle positions

\* Start and goal nodes

\* Dynamic obstacle changes during runtime



**6. OUTPUT**



\* Updated path at each step

\* Final path to goal (if reachable)



**7. HOW TO RUN**



1\. Open terminal

2\. Run:

&nbsp;  python ugv\_dynamic.py



**8. ALGORITHMS USED**



\* Dijkstra (replanning)

\* A\* (optional improvement)

\* D\* Lite (theoretical reference)



**9. WORKING PRINCIPLE**



\* The UGV starts moving toward the goal

\* If a new obstacle is detected:



&nbsp; \* The path is recalculated

&nbsp; \* The UGV adjusts its route



**10. CONCLUSION**



Dynamic environments require adaptive algorithms. This program demonstrates how real-time replanning helps in reaching the goal safely.



