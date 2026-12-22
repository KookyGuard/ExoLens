import numpy as np
import MulensModel as mm
from scipy.optimize import least_squares


def recover_binary_parameters(
    times,
    observed_flux,
    noise_sigma,
    t0,
    u0,
    tE,
    rho,
    initial_q=1e-3,
    initial_s=1.0,
    initial_alpha=20.0
):
    """
    Recover q, s and alpha while keeping t0, u0, tE and rho fixed.
    """

    def residuals(params):
        log_q, s, alpha = params

        model = mm.Model({
            "t_0": t0,
            "u_0": u0,
            "t_E": tE,
            "q": 10**log_q,
            "s": s,
            "alpha": alpha,
            "rho": rho
        })

        model.set_magnification_methods([
            times[0], "VBBL", times[-1]
        ])

        prediction = model.get_magnification(times)

        return (observed_flux - prediction) / noise_sigma

    result = least_squares(
        residuals,
        [np.log10(initial_q), initial_s, initial_alpha],
        bounds=([-5, 0.3, -180], [-1.7, 3, 180]),
        max_nfev=100
    )

    q_recovered = 10**result.x[0]
    s_recovered = result.x[1]
    alpha_recovered = result.x[2]

    reduced_chi_square = (
        np.sum(result.fun**2) / (len(times) - len(result.x))
    )

    return {
        "q": q_recovered,
        "s": s_recovered,
        "alpha": alpha_recovered,
        "reduced_chi_square": reduced_chi_square,
        "success": result.success
    }