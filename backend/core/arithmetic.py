
from .matrix import Matrix


def add(A, B):
    A = A.data if isinstance(A, Matrix) else A
    B = B.data if isinstance(B, Matrix) else B

    if len(A) != len(B) or len(A[0]) != len(B[0]):
        raise ValueError("Matrices must have the same dimensions.")

    return Matrix([
        [A[i][j] + B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ])


def subtract(A, B):
    A = A.data if isinstance(A, Matrix) else A
    B = B.data if isinstance(B, Matrix) else B

    if len(A) != len(B) or len(A[0]) != len(B[0]):
        raise ValueError("Matrices must have the same dimensions.")

    return Matrix([
        [A[i][j] - B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ])


def multiply(A, B):
    A = A.data if isinstance(A, Matrix) else A
    B = B.data if isinstance(B, Matrix) else B

    if len(A[0]) != len(B):
        raise ValueError("Invalid dimensions for multiplication.")

    result = [
        [
            sum(A[i][k] * B[k][j] for k in range(len(B)))
            for j in range(len(B[0]))
        ]
        for i in range(len(A))
    ]

    return Matrix(result)


def scalar_multiply(A, scalar):
    A = A.data if isinstance(A, Matrix) else A

    return Matrix([
        [value * scalar for value in row]
        for row in A
    ])


def kronecker_product(A, B):
    A = A.data if isinstance(A, Matrix) else A
    B = B.data if isinstance(B, Matrix) else B

    result = []

    for row_a in A:
        for row_b in B:
            row = []

            for value_a in row_a:
                for value_b in row_b:
                    row.append(value_a * value_b)

            result.append(row)

    return Matrix(result)


def transpose(A):
    A = A.data if isinstance(A, Matrix) else A

    return Matrix([
        [A[i][j] for i in range(len(A))]
        for j in range(len(A[0]))
    ])
