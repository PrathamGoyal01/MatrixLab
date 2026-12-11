
import numpy as np
from .matrix import Matrix


def get_array(A):
    return np.array(
        A.data if isinstance(A, Matrix) else A,
        dtype=float
    )


def null_space(A):
    M = get_array(A)

    U, S, VT = np.linalg.svd(M, full_matrices=True)

    rank = np.sum(S > 1e-10)

    return VT[rank:, :].tolist()


def column_space(A):
    M = get_array(A)

    U, S, VT = np.linalg.svd(M, full_matrices=False)

    rank = np.sum(S > 1e-10)

    return U[:, :rank].tolist()


def orthogonal_complement(vectors, dimension):
    M = np.array(vectors, dtype=float)

    if M.ndim != 2 or M.shape[1] != dimension:
        raise ValueError("Vectors must have the specified dimension.")

    return null_space(M.tolist())


def gram_schmidt(vectors):
    M = np.array(vectors, dtype=float)

    if M.ndim != 2:
        raise ValueError("Enter a valid collection of vectors.")

    basis = []

    for vector in M:
        current = vector.copy()

        for existing in basis:
            current -= np.dot(current, existing) * existing

        norm = np.linalg.norm(current)

        if norm > 1e-10:
            basis.append(current / norm)

    return [vector.tolist() for vector in basis]
