import heapq
import random
import time

ROWS = 20
COLS = 20

# Generate grid with obstacles
def generate_grid(density):
    grid = []
    for i in range(ROWS):
        row = []
        for j in range(COLS):
            if random.random() < density:
                row.append(1)  # obstacle
            else:
                row.append(0)  # free space
        grid.append(row)
    return grid


# Dijkstra Algorithm for grid (FIXED VERSION)
def dijkstra(grid, start, goal):
    directions = [(0,1),(1,0),(0,-1),(-1,0)]
    pq = [(0, start)]
    
    distances = {start: 0}   # ✅ prevents duplicates
    parent = {}
    nodes_explored = 0

    while pq:
        cost, (x, y) = heapq.heappop(pq)
        nodes_explored += 1

        # Goal reached
        if (x, y) == goal:
            path = []
            while (x, y) in parent:
                path.append((x, y))
                x, y = parent[(x, y)]
            path.append(start)
            return path[::-1], nodes_explored

        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 <= nx < ROWS and 0 <= ny < COLS and grid[nx][ny] == 0:
                new_cost = cost + 1

                # ✅ Only push if better path
                if (nx, ny) not in distances or new_cost < distances[(nx, ny)]:
                    distances[(nx, ny)] = new_cost
                    heapq.heappush(pq, (new_cost, (nx, ny)))
                    parent[(nx, ny)] = (x, y)

    return None, nodes_explored


# Optional: print grid (for understanding)
def print_grid(grid, path=None):
    for i in range(ROWS):
        for j in range(COLS):
            if (i, j) == (0, 0):
                print("S", end=" ")  # Start
            elif (i, j) == (ROWS-1, COLS-1):
                print("G", end=" ")  # Goal
            elif path and (i, j) in path:
                print("*", end=" ")  # Path
            elif grid[i][j] == 1:
                print("#", end=" ")  # Obstacle
            else:
                print(".", end=" ")  # Free
        print()


# Main
if __name__ == "__main__":
    density = float(input("Enter obstacle density (0.1 / 0.2 / 0.3): "))
    
    grid = generate_grid(density)

    start = (0, 0)
    goal = (ROWS-1, COLS-1)

    # Ensure start & goal are not blocked
    grid[start[0]][start[1]] = 0
    grid[goal[0]][goal[1]] = 0

    start_time = time.time()
    path, explored = dijkstra(grid, start, goal)
    end_time = time.time()

    print("\n--- GRID ---")
    print_grid(grid, path)

    if path:
        print("\n Path found!")
        print("Path length:", len(path))
        print("Nodes explored:", explored)
        print("Time taken:", round(end_time - start_time, 5), "seconds")
    else:
        print("\n No path found!")