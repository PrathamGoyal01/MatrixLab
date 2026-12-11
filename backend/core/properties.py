
from .matrix import Matrix
from .rref import rref


def get_data(A):
    return A.data if isinstance(A, Matrix) else A


def rank(A):
    M = rref(A)
    return sum(
        1 for row in M.data
        if any(value != 0 for value in row)
    )


def determinant(A):
    A = get_data(A)
    n = len(A)

    if n != len(A[0]):
        raise ValueError("Determinant requires a square matrix.")

    M = [row[:] for row in A]
    det = 1

    for col in range(n):
        pivot = next(
            (row for row in range(col, n) if M[row][col] != 0),
            None
        )

        if pivot is None:
            return 0

        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
            det *= -1

        pivot_value = M[col][col]
        det *= pivot_value

        for row in range(col + 1, n):
            factor = M[row][col] / pivot_value

            for j in range(col + 1, n):
                M[row][j] -= factor * M[col][j]

    return det


def trace(A):
    A = get_data(A)

    if len(A) != len(A[0]):
        raise ValueError("Trace requires a square matrix.")

    return sum(A[i][i] for i in range(len(A)))


def inverse(A):
    A = get_data(A)
    n = len(A)

    if n != len(A[0]):
        raise ValueError("Inverse requires a square matrix.")

    M = [
        A[i][:] + [1.0 if i == j else 0.0 for j in range(n)]
        for i in range(n)
    ]

    for col in range(n):
        pivot = next(
            (row for row in range(col, n) if M[row][col] != 0),
            None
        )

        if pivot is None:
            raise ValueError("Matrix is singular and has no inverse.")

        M[col], M[pivot] = M[pivot], M[col]

        value = M[col][col]
        M[col] = [x / value for x in M[col]]

        for row in range(n):
            if row != col:
                factor = M[row][col]
                M[row] = [
                    M[row][j] - factor * M[col][j]
                    for j in range(2 * n)
                ]

    return Matrix([row[n:] for row in M])


def adjoint(A):
    A = get_data(A)
    n = len(A)

    if n != len(A[0]):
        raise ValueError("Adjoint requires a square matrix.")

    if n == 1:
        return Matrix([[1]])

    cofactors = []

    for i in range(n):
        row = []

        for j in range(n):
            minor = [
                [A[r][c] for c in range(n) if c != j]
                for r in range(n) if r != i
            ]

            row.append(((-1) ** (i + j)) * determinant(minor))

        cofactors.append(row)

    return Matrix([
        [cofactors[j][i] for j in range(n)]
        for i in range(n)
    ])


def is_symmetric(A):
    A = get_data(A)
    return len(A) == len(A[0]) and all(
        A[i][j] == A[j][i]
        for i in range(len(A))
        for j in range(len(A[0]))
    )


def is_skew_symmetric(A):
    A = get_data(A)
    return len(A) == len(A[0]) and all(
        A[i][j] == -A[j][i]
        for i in range(len(A))
        for j in range(len(A[0]))
    )


def is_identity(A):
    A = get_data(A)
    return len(A) == len(A[0]) and all(
        A[i][j] == (1 if i == j else 0)
        for i in range(len(A))
        for j in range(len(A[0]))
    )


def is_diagonal(A):
    A = get_data(A)
    return len(A) == len(A[0]) and all(
        A[i][j] == 0
        for i in range(len(A))
        for j in range(len(A[0]))
        if i != j
    )


def is_upper_triangular(A):
    A = get_data(A)
    return len(A) == len(A[0]) and all(
        A[i][j] == 0
        for i in range(len(A))
        for j in range(i)
    )


def is_lower_triangular(A):
    A = get_data(A)
    return len(A) == len(A[0]) and all(
        A[i][j] == 0
        for i in range(len(A))
        for j in range(i + 1, len(A))
    )


def is_orthogonal(A):
    A = get_data(A)

    if len(A) != len(A[0]):
        return False

    n = len(A)

    for i in range(n):
        for j in range(n):
            value = sum(A[k][i] * A[k][j] for k in range(n))
            if abs(value - (1 if i == j else 0)) > 1e-9:
                return False

    return True
