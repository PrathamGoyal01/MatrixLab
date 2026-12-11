
import numpy as np
from .matrix import Matrix


def get_array(A):
    A = A.data if isinstance(A, Matrix) else A
    return np.array(A, dtype=float)


def lu_decomposition(A):
    M = get_array(A)

    if M.shape[0] != M.shape[1]:
        raise ValueError("LU decomposition requires a square matrix.")

    n = M.shape[0]
    U = M.copy()
    L = np.eye(n)
    P = np.eye(n)

    for i in range(n):
        pivot = i + np.argmax(np.abs(U[i:, i]))

        if abs(U[pivot, i]) < 1e-12:
            raise ValueError("Matrix is singular.")

        if pivot != i:
            U[[i, pivot]] = U[[pivot, i]]
            P[[i, pivot]] = P[[pivot, i]]

            if i > 0:
                L[[i, pivot], :i] = L[[pivot, i], :i]

        for j in range(i + 1, n):
            factor = U[j, i] / U[i, i]
            L[j, i] = factor
            U[j] -= factor * U[i]

    return {
        "P": P.tolist(),
        "L": L.tolist(),
        "U": U.tolist()
    }


def qr_decomposition(A):
    M = get_array(A)
    Q, R = np.linalg.qr(M, mode="complete")

    return {
        "Q": Q.tolist(),
        "R": R.tolist()
    }


def svd(A):
    M = get_array(A)
    U, S, VT = np.linalg.svd(M, full_matrices=True)

    return {
        "U": U.tolist(),
        "S": S.tolist(),
        "VT": VT.tolist()
    }
