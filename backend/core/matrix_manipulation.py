
from .matrix import Matrix
from .properties import determinant


def get_data(A):
    return A.data if isinstance(A, Matrix) else A


def horizontal_concat(A, B):
    A = get_data(A)
    B = get_data(B)

    if len(A) != len(B):
        raise ValueError("Matrices must have the same number of rows.")

    return Matrix([
        A[i] + B[i]
        for i in range(len(A))
    ])


def vertical_concat(A, B):
    A = get_data(A)
    B = get_data(B)

    if len(A[0]) != len(B[0]):
        raise ValueError("Matrices must have the same number of columns.")

    return Matrix(A + B)


def submatrix(A, row_start, row_end, col_start, col_end):
    A = get_data(A)

    if not (0 <= row_start < row_end <= len(A)):
        raise ValueError("Invalid row indices.")

    if not (0 <= col_start < col_end <= len(A[0])):
        raise ValueError("Invalid column indices.")

    return Matrix([
        row[col_start:col_end]
        for row in A[row_start:row_end]
    ])


def partition(A, row_split, col_split):
    A = get_data(A)

    rows = len(A)
    cols = len(A[0])

    if not (0 < row_split < rows and 0 < col_split < cols):
        raise ValueError("Split positions must be inside the matrix.")

    return {
        "top_left": submatrix(A, 0, row_split, 0, col_split).data,
        "top_right": submatrix(A, 0, row_split, col_split, cols).data,
        "bottom_left": submatrix(A, row_split, rows, 0, col_split).data,
        "bottom_right": submatrix(A, row_split, rows, col_split, cols).data
    }


def minor_matrix(A, row_to_remove, col_to_remove):
    A = get_data(A)

    if len(A) != len(A[0]):
        raise ValueError("Minor requires a square matrix.")

    if not (0 <= row_to_remove < len(A)):
        raise ValueError("Invalid row index.")

    if not (0 <= col_to_remove < len(A)):
        raise ValueError("Invalid column index.")

    result = [
        [A[i][j] for j in range(len(A)) if j != col_to_remove]
        for i in range(len(A))
        if i != row_to_remove
    ]

    return Matrix(result)


def cofactor_matrix(A):
    A = get_data(A)

    if len(A) != len(A[0]):
        raise ValueError("Cofactor matrix requires a square matrix.")

    n = len(A)

    if n == 1:
        return Matrix([[1]])

    result = []

    for i in range(n):
        row = []

        for j in range(n):
            minor = [
                [A[r][c] for c in range(n) if c != j]
                for r in range(n) if r != i
            ]

            value = ((-1) ** (i + j)) * determinant(minor)
            row.append(value)

        result.append(row)

    return Matrix(result)
