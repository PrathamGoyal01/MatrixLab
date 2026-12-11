
class Matrix:
    def __init__(self, data):
        if not isinstance(data, list) or not data:
            raise ValueError("Matrix must be a non-empty list.")

        if not all(isinstance(row, list) for row in data):
            raise ValueError("Matrix rows must be lists.")

        cols = len(data[0])

        if cols == 0 or any(len(row) != cols for row in data):
            raise ValueError("All rows must have the same non-zero length.")

        self.data = [[float(value) for value in row] for row in data]
        self.rows = len(self.data)
        self.cols = cols

    def display(self):
        for row in self.data:
            print(" ".join(f"{value:g}" for value in row))

    def shape(self):
        return self.rows, self.cols

    def copy(self):
        return Matrix([row[:] for row in self.data])

    def __getitem__(self, index):
        return self.data[index]

    def __repr__(self):
        return f"Matrix({self.data})"
