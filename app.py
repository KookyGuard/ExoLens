
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import MulensModel as mm

from scipy.optimize import curve_fit

from src.physics import (
    G, C, M_SUN, M_EARTH, AU, PARSEC,
    einstein_radius, planet_mass_ratio
)
from src.detection import (
    calculate_residuals, detect_anomalies, group_anomalies
)
from src.parameter_recovery import recover_binary_parameters


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ExoLens",
    page_icon="🔭",
    layout="wide"
)

st.title("🔭 ExoLens")
st.caption(
    "Physics-based gravitational microlensing simulation "
    "and exoplanet detection."
)


# --------------------------------------------------
# PHYSICAL SYSTEM INPUTS
# --------------------------------------------------

st.sidebar.header("Define your planetary system")

host_mass_solar = st.sidebar.number_input(
    "Host star mass (solar masses)",
    min_value=0.01,
    max_value=10.0,
    value=1.0,
    step=0.1
)

planet_mass_earth = st.sidebar.number_input(
    "Planet mass (Earth masses)",
    min_value=0.1,
    max_value=10000.0,
    value=317.8,
    step=1.0
)

lens_distance_kpc = st.sidebar.number_input(
    "Lens distance (kpc)",
    min_value=0.1,
    max_value=15.0,
    value=4.0,
    step=0.5
)

source_distance_kpc = st.sidebar.number_input(
    "Source distance (kpc)",
    min_value=0.2,
    max_value=20.0,
    value=8.0,
    step=0.5
)

planet_separation_au = st.sidebar.number_input(
    "Projected planet separation (AU)",
    min_value=0.01,
    max_value=100.0,
    value=4.0,
    step=0.5
)


# --------------------------------------------------
# ADVANCED SETTINGS
# --------------------------------------------------

with st.sidebar.expander("Advanced simulation settings"):

    velocity = st.number_input(
        "Relative transverse velocity (km/s)",
        min_value=10.0,
        max_value=1000.0,
        value=200.0
    )

    u0 = st.number_input(
        "Impact parameter",
        min_value=0.01,
        max_value=1.0,
        value=0.05
    )

    alpha_true = st.number_input(
        "Trajectory angle (degrees)",
        min_value=-180.0,
        max_value=180.0,
        value=20.0
    )

    rho = st.number_input(
        "Source radius (Einstein radii)",
        min_value=0.001,
        max_value=0.1,
        value=0.01,
        format="%.3f"
    )

    noise_sigma = st.number_input(
        "Observation noise",
        min_value=0.001,
        max_value=0.1,
        value=0.01,
        format="%.3f"
    )

    threshold = st.number_input(
        "Detection threshold (sigma)",
        min_value=1.0,
        max_value=10.0,
        value=3.0
    )

    random_seed = st.number_input(
        "Random seed",
        min_value=0,
        max_value=10000,
        value=42
    )


# --------------------------------------------------
# SIMULATION BUTTON
# --------------------------------------------------

run = st.sidebar.button("Run ExoLens", type="primary")


# --------------------------------------------------
# PHYSICAL CALCULATIONS
# --------------------------------------------------

if run:

    if lens_distance_kpc >= source_distance_kpc:
        st.error("Source distance must be greater than lens distance.")
        st.stop()

    host_mass = host_mass_solar * M_SUN
    planet_mass = planet_mass_earth * M_EARTH

    distance_lens = lens_distance_kpc * 1000 * PARSEC
    distance_source = source_distance_kpc * 1000 * PARSEC

    q_true = planet_mass_ratio(planet_mass, host_mass)

    RE = einstein_radius(
        host_mass,
        distance_lens,
        distance_source
    )

    RE_au = RE / AU

    theta_E_mas = (
        RE / distance_lens
    ) * 206264806.247

    s_true = planet_separation_au / RE_au

    tE = RE / (velocity * 1000) / 86400

    t0 = 0.0

    if s_true <= 0:
        st.error("Invalid projected separation.")
        st.stop()

    # --------------------------------------------------
    # PHYSICAL SUMMARY
    # --------------------------------------------------

    st.header("1. Physical system")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Mass ratio (q)", f"{q_true:.3e}")
    c2.metric("Einstein radius", f"{RE_au:.3f} AU")
    c3.metric("Einstein angle", f"{theta_E_mas:.3f} mas")
    c4.metric("Einstein timescale", f"{tE:.2f} days")

    st.write(
        f"**Dimensionless projected separation:** "
        f"{s_true:.4f} Einstein radii"
    )

    # --------------------------------------------------
    # GENERATE BINARY-LENS LIGHT CURVE
    # --------------------------------------------------

    st.header("2. Microlensing simulation")

    times = np.linspace(-max(60, 2.0 * tE), max(60, 2.0 * tE), 6000)

    true_model = mm.Model({
        "t_0": t0,
        "u_0": u0,
        "t_E": tE,
        "q": q_true,
        "s": s_true,
        "alpha": alpha_true,
        "rho": rho
    })

    true_model.set_magnification_methods([
        times[0], "VBBL", times[-1]
    ])

    true_magnification = true_model.get_magnification(times)

    rng = np.random.default_rng(int(random_seed))

    observed_flux = true_magnification + rng.normal(
        0, noise_sigma, len(times)
    )

    # --------------------------------------------------
    # SINGLE-LENS FIT
    # --------------------------------------------------

    def single_lens_curve(t, t0_fit, u0_fit, tE_fit, Fs, Fb):

        model = mm.Model({
            "t_0": t0_fit,
            "u_0": u0_fit,
            "t_E": tE_fit
        })

        return Fs * model.get_magnification(t) + Fb

    fitted, _ = curve_fit(
        single_lens_curve,
        times,
        observed_flux,
        p0=[t0, u0, tE, 1.0, 0.0],
        bounds=(
            [-10, 0.001, 0.1, 0.1, -1],
            [10, 2, 1000, 5, 5]
        ),
        maxfev=10000
    )

    single_fit = single_lens_curve(times, *fitted)

    residuals = calculate_residuals(
        observed_flux,
        single_fit
    )

    anomalies = detect_anomalies(
        residuals,
        noise_sigma,
        threshold
    )

    groups = group_anomalies(
        anomalies,
        max_gap=2,
        min_points=3
    )

    # --------------------------------------------------
    # BINARY-LENS PARAMETER RECOVERY
    # --------------------------------------------------

    st.header("3. Exoplanet detection and recovery")

    with st.spinner("Recovering planetary parameters..."):

        recovery = recover_binary_parameters(
            times=times,
            observed_flux=observed_flux,
            noise_sigma=noise_sigma,
            t0=t0,
            u0=u0,
            tE=tE,
            rho=rho,
            initial_q=1e-3,
            initial_s=1.0,
            initial_alpha=10.0
        )

    # --------------------------------------------------
    # LIGHT CURVE
    # --------------------------------------------------

    st.subheader("Synthetic microlensing light curve")

    fig, ax = plt.subplots(figsize=(11, 4))

    ax.scatter(
        times,
        observed_flux,
        s=5,
        alpha=0.4,
        label="Synthetic observations"
    )

    ax.plot(
        times,
        true_magnification,
        linewidth=2,
        label="Binary-lens model"
    )

    ax.plot(
        times,
        single_fit,
        "--",
        linewidth=1.5,
        label="Single-lens fit"
    )

    ax.set_xlabel("Time (days)")
    ax.set_ylabel("Magnification")
    ax.grid(alpha=0.25)
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

    # --------------------------------------------------
    # ANOMALY DETECTION
    # --------------------------------------------------

    st.subheader("Planetary anomaly detection")

    fig, ax = plt.subplots(figsize=(11, 3))

    z_scores = residuals / noise_sigma

    ax.axhline(threshold, linestyle="--", alpha=0.6)
    ax.axhline(-threshold, linestyle="--", alpha=0.6)

    ax.scatter(
        times,
        z_scores,
        s=5,
        label="Residuals"
    )

    ax.scatter(
        times[anomalies],
        z_scores[anomalies],
        color="red",
        s=15,
        label="Detected anomalies"
    )

    ax.set_xlabel("Time (days)")
    ax.set_ylabel("Residual (sigma)")
    ax.grid(alpha=0.25)
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

    c1, c2 = st.columns(2)

    c1.metric("Anomalous observations", int(np.sum(anomalies)))
    c2.metric("Detected anomaly groups", len(groups))

    for i, group in enumerate(groups, 1):
        st.write(
            f"**Event {i}:** "
            f"{times[group[0]]:.2f} to "
            f"{times[group[-1]]:.2f} days"
        )

    # --------------------------------------------------
    # PARAMETER COMPARISON
    # --------------------------------------------------

    st.header("4. Planet parameter recovery")

    comparison = pd.DataFrame({
        "Parameter": ["Mass ratio (q)", "Separation (s)", "Trajectory angle (degrees)"],
        "True value": [q_true, s_true, alpha_true],
        "Recovered value": [
            recovery["q"],
            recovery["s"],
            recovery["alpha"]
        ]
    })

    comparison["Relative error (%)"] = (
        abs(comparison["Recovered value"] - comparison["True value"])
        / abs(comparison["True value"])
    ) * 100

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    st.metric(
        "Binary fit reduced chi-square",
        f"{recovery['reduced_chi_square']:.4f}"
    )

    if recovery["success"]:
        st.success("Parameter optimisation converged.")
    else:
        st.warning("Parameter optimisation did not fully converge.")

    st.caption(
        "Recovery estimates q, s and alpha while holding t0, u0, "
        "tE and rho fixed. This is a constrained parameter recovery."
    )

else:

    st.info(
        "Define a star-planet system in the sidebar and click "
        "**Run ExoLens** to begin."
    )

    st.markdown("""
    ### What ExoLens does

    1. Calculates the physical Einstein radius and mass ratio.
    2. Generates a binary-lens microlensing event.
    3. Creates synthetic observations with noise.
    4. Fits a single-lens model to identify planetary anomalies.
    5. Recovers the binary-lens parameters.
    6. Compares recovered parameters against the actual system.
    """)
