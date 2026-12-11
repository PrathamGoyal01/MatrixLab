
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from core.matrix import Matrix
from core.arithmetic import add, subtract, multiply, scalar_multiply, kronecker_product, transpose
from core.properties import (
    rank, determinant, inverse, trace, adjoint,
    is_symmetric, is_skew_symmetric, is_identity,
    is_diagonal, is_upper_triangular, is_lower_triangular,
    is_orthogonal
)
from core.rref import rref
from core.norms import frobenius_norm, one_norm, infinity_norm
from core.decompositions import lu_decomposition, qr_decomposition, svd
from core.eigen import (
    symmetric_eigen, general_eigen, characteristic_polynomial,
    eigenspace, eigenvector_check, diagonalize_symmetric
)
from core.subspaces import null_space, column_space, orthogonal_complement, gram_schmidt
from core.projections import projection, orthogonal_projection
from core.transformations import reflect_matrix, rotate_matrix
from core.matrix_manipulation import (
    horizontal_concat, vertical_concat, submatrix,
    partition, minor_matrix, cofactor_matrix
)


app = FastAPI(title="MatrixLab API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


def convert(value):
    if isinstance(value, Matrix):
        return convert(value.data)

    if isinstance(value, complex):
        return {"real": value.real, "imaginary": value.imaginary}

    if isinstance(value, dict):
        return {key: convert(item) for key, item in value.items()}

    if isinstance(value, (list, tuple)):
        return [convert(item) for item in value]

    if hasattr(value, "tolist"):
        return convert(value.tolist())

    if hasattr(value, "item"):
        return convert(value.item())

    return value


def get_matrix(data, key="A"):
    return Matrix(data[key])


def execute(function, *args):
    try:
        return {"result": convert(function(*args))}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/")
def home():
    return {"message": "Welcome to MatrixLab API"}


@app.post("/arithmetic")
def arithmetic(data: dict):
    A = get_matrix(data)
    B = get_matrix(data, "B") if "B" in data else None
    operation = data.get("operation")

    functions = {
        "add": lambda: add(A, B),
        "subtract": lambda: subtract(A, B),
        "multiply": lambda: multiply(A, B),
        "scalar_multiply": lambda: scalar_multiply(A, data["scalar"]),
        "kronecker": lambda: kronecker_product(A, B)
    }

    if operation not in functions:
        raise HTTPException(status_code=400, detail="Invalid arithmetic operation.")

    try:
        return {"result": convert(functions[operation]())}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/properties")
def matrix_properties(data: dict):
    A = get_matrix(data)
    operation = data.get("operation")

    functions = {
        "rank": lambda: rank(A),
        "determinant": lambda: determinant(A),
        "inverse": lambda: inverse(A),
        "trace": lambda: trace(A),
        "transpose": lambda: transpose(A),
        "adjoint": lambda: adjoint(A),
        "symmetric": lambda: is_symmetric(A),
        "skew_symmetric": lambda: is_skew_symmetric(A),
        "identity": lambda: is_identity(A),
        "diagonal": lambda: is_diagonal(A),
        "upper_triangular": lambda: is_upper_triangular(A),
        "lower_triangular": lambda: is_lower_triangular(A),
        "orthogonal": lambda: is_orthogonal(A),
        "frobenius_norm": lambda: frobenius_norm(A),
        "one_norm": lambda: one_norm(A),
        "infinity_norm": lambda: infinity_norm(A)
    }

    if operation not in functions:
        raise HTTPException(status_code=400, detail="Invalid matrix property operation.")

    try:
        return {"result": convert(functions[operation]())}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/rref")
def calculate_rref(data: dict):
    return execute(rref, get_matrix(data))


@app.post("/decompositions")
def decompositions(data: dict):
    A = get_matrix(data)
    operation = data.get("operation")

    functions = {
        "lu": lu_decomposition,
        "qr": qr_decomposition,
        "svd": svd
    }

    if operation not in functions:
        raise HTTPException(status_code=400, detail="Invalid decomposition.")

    return execute(functions[operation], A)


@app.post("/eigen")
def eigen_operations(data: dict):
    A = get_matrix(data)
    operation = data.get("operation")

    functions = {
        "symmetric_eigen": lambda: symmetric_eigen(A),
        "general_eigen": lambda: general_eigen(A),
        "characteristic_polynomial": lambda: characteristic_polynomial(A),
        "eigenspace": lambda: eigenspace(A, data["eigenvalue"]),
        "eigenvector_check": lambda: eigenvector_check(
            A, data["vector"], data["eigenvalue"]
        ),
        "diagonalize_symmetric": lambda: diagonalize_symmetric(A)
    }

    if operation not in functions:
        raise HTTPException(status_code=400, detail="Invalid eigen operation.")

    try:
        return {"result": convert(functions[operation]())}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))



@app.post("/subspaces")
def subspaces(data: dict):
    operation = data.get("operation")

    if operation == "null_space":
        function = lambda: null_space(get_matrix(data))

    elif operation == "column_space":
        function = lambda: column_space(get_matrix(data))

    elif operation == "orthogonal_complement":
        function = lambda: orthogonal_complement(
            data["vectors"], data["dimension"]
        )

    elif operation == "gram_schmidt":
        function = lambda: gram_schmidt(data["vectors"])

    else:
        raise HTTPException(status_code=400, detail="Invalid subspace operation.")

    try:
        return {"result": convert(function())}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

@app.post("/transformations")
def transformations(data: dict):
    A = get_matrix(data)
    operation = data.get("operation")

    functions = {
        "reflection": lambda: reflect_matrix(A, data["axis"]),
        "rotation": lambda: rotate_matrix(A, data["angle"]),
        "horizontal_concat": lambda: horizontal_concat(A, get_matrix(data, "B")),
        "vertical_concat": lambda: vertical_concat(A, get_matrix(data, "B")),
        "submatrix": lambda: submatrix(
            A, data["row_start"], data["row_end"],
            data["col_start"], data["col_end"]
        ),
        "partition": lambda: partition(A, data["row_split"], data["col_split"]),
        "minor": lambda: minor_matrix(A, data["row"], data["col"]),
        "cofactor": lambda: cofactor_matrix(A)
    }

    if operation not in functions:
        raise HTTPException(status_code=400, detail="Invalid transformation operation.")

    try:
        return {"result": convert(functions[operation]())}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))



@app.post("/projections")
def projections(data: dict):
    operation = data.get("operation")
    vector = data.get("vector")
    basis = data.get("basis")

    functions = {
        "projection": lambda: projection(vector, basis),
        "orthogonal_projection": lambda: orthogonal_projection(vector, basis)
    }

    if operation not in functions:
        raise HTTPException(status_code=400, detail="Invalid projection operation.")

    try:
        return {"result": convert(functions[operation]())}
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))
