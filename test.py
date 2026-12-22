from src.physics import (
    einstein_radius,
    planet_mass_ratio,
    M_SUN,
    M_EARTH,
    PARSEC
)

from src.microlensing import (
    point_lens_magnification,
    lens_trajectory,
    binary_lens_parameters
)

# Test physical calculations
q = planet_mass_ratio(5 * M_EARTH, 0.3 * M_SUN)

RE = einstein_radius(
    M_SUN,
    4 * 1000 * PARSEC,
    8 * 1000 * PARSEC
)

# Test lensing functions
A = point_lens_magnification(0.1)
u = lens_trajectory([0, 5, 10], 0.05, 0, 35)

m1, m2, a1, a2 = binary_lens_parameters(9.55e-4, 1.0)

print("System B mass ratio:", q)
print("Einstein radius (AU):", RE / 1.496e11)
print("Point-lens magnification:", A)
print("Trajectory:", u)
print("Binary-lens parameters:", m1, m2, a1, a2)

from src.detection import (
    calculate_residuals,
    standardised_residuals,
    detect_anomalies,
    group_anomalies
)

observed = [1.0, 1.02, 1.08, 1.12, 1.09, 1.01, 1.0]
model =    [1.0, 1.01, 1.01, 1.01, 1.01, 1.01, 1.0]

residuals = calculate_residuals(observed, model)
z_scores = standardised_residuals(residuals, 0.01)
anomalies = detect_anomalies(residuals, 0.01)
groups = group_anomalies(anomalies)

print("Residuals:", residuals)
print("Z-scores:", z_scores)
print("Anomalies:", anomalies)
print("Groups:", groups)

from src.parameter_recovery import recover_binary_parameters

print("Parameter recovery module imported successfully.")