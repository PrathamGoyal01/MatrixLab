
import math
from .matrix import Matrix


def get_data(A):
    return A.data if isinstance(A, Matrix) else A


def frobenius_norm(A):
    A = get_data(A)
    return math.sqrt(sum(
        value ** 2
        for row in A
        for value in row
    ))


def one_norm(A):
    A = get_data(A)
    return max(
        sum(abs(A[i][j]) for i in range(len(A)))
        for j in range(len(A[0]))
    )


def infinity_norm(A):
    A = get_data(A)
    return max(
        sum(abs(value) for value in row)
        for row in A
    )
