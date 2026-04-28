# app/services/vrp.py

import numpy as np
from app.utils.distance import distance_matrix

class VRPSolver:

    def __init__(self, points):
        self.points = points
        self.dist_matrix = distance_matrix(points)

    def solve_nearest_neighbor(self):
        n = len(self.points)
        visited = [False] * n

        route = [0]
        visited[0] = True

        total_distance = 0

        for _ in range(n - 1):
            last = route[-1]

            distances = self.dist_matrix[last]
            next_idx = np.argmin([
                distances[i] if not visited[i] else np.inf
                for i in range(n)
            ])

            route.append(int(next_idx))
            visited[next_idx] = True
            total_distance += distances[next_idx]

        return {
            "route": route,
            "total_distance": float(total_distance)
        }