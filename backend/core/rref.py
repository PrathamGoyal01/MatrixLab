
from .matrix import Matrix
from .row_operations import swap_rows, scale_row, add_multiple_of_row


def rref(A, tolerance=1e-10):
    M = A.copy() if isinstance(A, Matrix) else Matrix([row[:] for row in A])

    pivot_row = 0

    for col in range(M.cols):
        if pivot_row >= M.rows:
            break

        selected_row = max(
            range(pivot_row, M.rows),
            key=lambda row: abs(M[row][col])
        )

        if abs(M[selected_row][col]) < tolerance:
            continue

        if selected_row != pivot_row:
            swap_rows(M, pivot_row, selected_row)

        pivot = M[pivot_row][col]
        scale_row(M, pivot_row, 1 / pivot)

        for row in range(M.rows):
            if row != pivot_row:
                factor = -M[row][col]
                if abs(factor) > tolerance:
                    add_multiple_of_row(M, pivot_row, row, factor)

        pivot_row += 1

    for i in range(M.rows):
        for j in range(M.cols):
            if abs(M[i][j]) < tolerance:
                M[i][j] = 0.0

    return M
