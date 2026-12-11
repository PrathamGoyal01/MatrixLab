
import numpy as np
from .matrix import Matrix


def get_array(A):
    return np.array(
        A.data if isinstance(A, Matrix) else A,
        dtype=float
    )


def symmetric_eigen(A):
    M = get_array(A)

    if M.shape[0] != M.shape[1]:
        raise ValueError("Eigenvalue calculation requires a square matrix.")

    if not np.allclose(M, M.T):
        raise ValueError("Matrix must be symmetric.")

    values, vectors = np.linalg.eigh(M)

    return {
        "eigenvalues": values.tolist(),
        "eigenvectors": vectors.tolist()
    }


def general_eigen(A):
    M = get_array(A)

    if M.shape[0] != M.shape[1]:
        raise ValueError("Eigenvalue calculation requires a square matrix.")

    values, vectors = np.linalg.eig(M)

    return {
        "eigenvalues": values.tolist(),
        "eigenvectors": vectors.tolist()
    }


def characteristic_polynomial(A):
    M = get_array(A)

    if M.shape[0] != M.shape[1]:
        raise ValueError("Characteristic polynomial requires a square matrix.")

    coefficients = np.poly(M)

    return coefficients.tolist()


def eigenspace(A, eigenvalue):
    M = get_array(A)
    n = M.shape[0]

    if M.shape[0] != M.shape[1]:
        raise ValueError("Eigenspace requires a square matrix.")

    _, singular_values, VT = np.linalg.svd(
        M - eigenvalue * np.eye(n)
    )

    rank = np.sum(singular_values > 1e-10)
    basis = VT[rank:, :]

    return basis.tolist()


def eigenvector_check(A, vector, eigenvalue):
    M = get_array(A)
    v = np.array(vector, dtype=float)

    if M.shape[0] != M.shape[1] or len(v) != M.shape[1]:
        raise ValueError("Invalid matrix or vector dimensions.")

    if np.allclose(v, 0):
        raise ValueError("The zero vector cannot be an eigenvector.")

    return bool(np.allclose(M @ v, eigenvalue * v))


def diagonalize_symmetric(A):
    M = get_array(A)

    if M.shape[0] != M.shape[1] or not np.allclose(M, M.T):
        raise ValueError("Matrix must be square and symmetric.")

    values, vectors = np.linalg.eigh(M)

    return {
        "P": vectors.tolist(),
        "D": np.diag(values).tolist(),
        "P_transpose": vectors.T.tolist()
    }
