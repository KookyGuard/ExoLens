import numpy as np


def point_lens_magnification(u):
    """Calculate point-lens magnification."""
    u = np.asarray(u, dtype=float)

    if np.any(u <= 0):
        raise ValueError("Impact parameter must be positive.")

    return (u**2 + 2) / (u * np.sqrt(u**2 + 4))


def lens_trajectory(t, u0, t0, tE):
    """Calculate source-lens separation over time."""
    if u0 <= 0 or tE <= 0:
        raise ValueError("u0 and tE must be positive.")

    tau = (np.asarray(t) - t0) / tE

    return np.sqrt(u0**2 + tau**2)


def binary_lens_parameters(q, s):
    """Calculate binary-lens mass fractions and lens positions."""
    if q <= 0 or s <= 0:
        raise ValueError("q and s must be positive.")

    m1 = 1 / (1 + q)
    m2 = q / (1 + q)

    a1 = -m2 * s
    a2 = m1 * s

    return m1, m2, a1, a2


def binary_lens_equation(z, m1, m2, a1, a2):
    """Evaluate the complex binary-lens equation."""
    z_bar = np.conjugate(z)

    return (
        z
        - m1 / (z_bar - a1)
        - m2 / (z_bar - a2)
    )


def binary_lens_jacobian(z, m1, m2, a1, a2):
    """Calculate the binary-lens Jacobian determinant."""
    z_bar = np.conjugate(z)

    derivative = (
        m1 / (z_bar - a1)**2
        + m2 / (z_bar - a2)**2
    )

    return 1 - np.abs(derivative)**2


def image_magnification(z, m1, m2, a1, a2):
    """Calculate magnification of an individual image."""
    J = binary_lens_jacobian(z, m1, m2, a1, a2)

    if np.isclose(J, 0):
        return np.inf

    return 1 / abs(J)


def total_magnification(images, m1, m2, a1, a2):
    """Calculate total magnification from all lens images."""
    magnifications = [
        image_magnification(z, m1, m2, a1, a2)
        for z in images
    ]

    return np.sum(magnifications), magnifications