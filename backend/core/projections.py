
import numpy as np


def projection(vector, basis):
    v = np.array(vector, dtype=float)
    B = np.array(basis, dtype=float)

    if B.ndim != 2 or B.shape[1] != len(v):
        raise ValueError("Invalid vector or basis dimensions.")

    coefficients, _, _, _ = np.linalg.lstsq(B.T, v, rcond=None)

    return (coefficients @ B).tolist()


def orthogonal_projection(vector, subspace_basis):
    return projection(vector, subspace_basis)
