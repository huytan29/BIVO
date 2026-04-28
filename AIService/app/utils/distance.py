# app/utils/distance.py

import numpy as np

def euclidean_distance(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))

def distance_matrix(points):
    n = len(points)
    matrix = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            matrix[i][j] = euclidean_distance(points[i], points[j])

    return matrix