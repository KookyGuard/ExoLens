import numpy as np


def calculate_residuals(observed, model):
    """Calculate observed-minus-model residuals."""
    return np.asarray(observed) - np.asarray(model)


def standardised_residuals(residuals, noise_sigma):
    """Calculate residuals in units of measurement noise."""
    if noise_sigma <= 0:
        raise ValueError("Noise must be positive.")

    return np.asarray(residuals) / noise_sigma


def detect_anomalies(residuals, noise_sigma, threshold=3):
    """Flag observations exceeding the significance threshold."""
    z_scores = standardised_residuals(residuals, noise_sigma)

    return np.abs(z_scores) > threshold


def group_anomalies(mask, max_gap=2, min_points=3):
    """Group nearby anomalous observations."""
    indices = np.where(mask)[0]

    if len(indices) == 0:
        return []

    groups = []
    current_group = [indices[0]]

    for idx in indices[1:]:
        if idx - current_group[-1] <= max_gap + 1:
            current_group.append(idx)
        else:
            groups.append(current_group)
            current_group = [idx]

    groups.append(current_group)

    return [
        group for group in groups
        if len(group) >= min_points
    ]