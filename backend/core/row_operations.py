
def swap_rows(A, row1, row2):
    data = A.data if hasattr(A, "data") else A
    data[row1], data[row2] = data[row2], data[row1]
    return A


def scale_row(A, row, scalar):
    data = A.data if hasattr(A, "data") else A
    data[row] = [value * scalar for value in data[row]]
    return A


def add_multiple_of_row(A, source_row, target_row, scalar):
    data = A.data if hasattr(A, "data") else A

    data[target_row] = [
        data[target_row][j] + scalar * data[source_row][j]
        for j in range(len(data[target_row]))
    ]

    return A
