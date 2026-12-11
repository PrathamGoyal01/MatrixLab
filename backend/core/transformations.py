
import math
from .matrix import Matrix


def reflect_matrix(A, axis):
    A = A.data if isinstance(A, Matrix) else A

    if len(A) != 2 or len(A[0]) != 2:
        raise ValueError("Reflection requires a 2x2 matrix.")

    axis = axis.lower()

    if axis == "x":
        R = [[1, 0], [0, -1]]
    elif axis == "y":
        R = [[-1, 0], [0, 1]]
    elif axis == "origin":
        R = [[-1, 0], [0, -1]]
    else:
        raise ValueError("Axis must be x, y, or origin.")

    result = [
        [
            sum(R[i][k] * A[k][j] for k in range(2))
            for j in range(2)
        ]
        for i in range(2)
    ]

    return Matrix(result)


def rotate_matrix(A, angle):
    A = A.data if isinstance(A, Matrix) else A

    if len(A) != 2 or len(A[0]) != 2:
        raise ValueError("Rotation requires a 2x2 matrix.")

    c = math.cos(angle)
    s = math.sin(angle)

    R = [[c, -s], [s, c]]

    result = [
        [
            sum(R[i][k] * A[k][j] for k in range(2))
            for j in range(2)
        ]
        for i in range(2)
    ]

    return Matrix(result)
