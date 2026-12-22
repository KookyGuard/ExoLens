import numpy as np

# Physical constants (SI units)
G = 6.67430e-11
C = 299792458.0

M_SUN = 1.989e30
M_EARTH = 5.972e24
M_JUPITER = 1.898e27

AU = 1.496e11
PARSEC = 3.086e16


def einstein_radius(mass, distance_lens, distance_source):
    """
    Calculate the physical Einstein radius.

    Parameters
    ----------
    mass : float
        Lens mass in kg.
    distance_lens : float
        Observer-to-lens distance in metres.
    distance_source : float
        Observer-to-source distance in metres.

    Returns
    -------
    float
        Einstein radius in metres.
    """

    if mass <= 0:
        raise ValueError("Lens mass must be positive.")

    if not 0 < distance_lens < distance_source:
        raise ValueError("Require 0 < D_L < D_S.")

    distance_lens_source = distance_source - distance_lens

    return np.sqrt(
        (4 * G * mass / C**2)
        * (distance_lens * distance_lens_source / distance_source)
    )


def planet_mass_ratio(planet_mass, host_mass):
    """
    Calculate planet-to-host mass ratio.
    """

    if planet_mass <= 0 or host_mass <= 0:
        raise ValueError("Masses must be positive.")

    return planet_mass / host_mass