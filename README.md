# 🔭 ExoLens
### Physics-Based Gravitational Microlensing Simulator and Exoplanet Detection Framework

ExoLens is a Python-based computational astrophysics project that simulates gravitational microlensing events and investigates planetary signatures in microlensing light curves.

The project implements point-mass and binary-lens models, gravitational lens equations, image solving, magnification calculations, finite-source modelling, anomaly detection and planetary parameter recovery.

It combines independent physics-based implementations with numerical validation using [MulensModel](https://github.com/rpoleski/MulensModel).

---

## 1. Project Overview

Gravitational microlensing occurs when a foreground object (the lens) passes close to the line of sight between an observer and a distant source star.

The gravitational field of the lens bends the light from the source, producing an observable magnification.

When the lens system contains a planet, the planet can introduce deviations in the otherwise smooth microlensing light curve. These deviations provide a way to investigate and detect exoplanets.

ExoLens explores this phenomenon through numerical simulation and parameter estimation.

## 2. Scientific and Mathematical Framework

### 2.1 Einstein Radius

The angular Einstein radius is given by:

\[
\theta_E = \sqrt{\frac{4GM}{c^2}
\frac{D_S-D_L}{D_LD_S}}
\]

where:

- \(G\): Gravitational constant
- \(M\): Lens mass
- \(c\): Speed of light
- \(D_L\): Observer-to-lens distance
- \(D_S\): Observer-to-source distance

### 2.2 Point-Lens Magnification

For a point source and a single point-mass lens, the magnification is:

\[
A(u)=\frac{u^2+2}{u\sqrt{u^2+4}}
\]

where \(u\) represents the angular source-lens separation in units of the Einstein radius.

The source trajectory is parameterised by:

\[
u(t)=\sqrt{u_0^2+
\left(\frac{t-t_0}{t_E}\right)^2}
\]

where:

- \(u_0\): Minimum impact parameter
- \(t_0\): Time of closest approach
- \(t_E\): Einstein crossing time

### 2.3 Binary-Lens Equation

For a binary lens system, the gravitational influence of both masses must be considered.

ExoLens implements the complex binary-lens equation:

\[
\zeta=z-
\frac{m_1}{\bar z-\bar z_1}
-
\frac{m_2}{\bar z-\bar z_2}
\]

where:

- \(z\): Image position
- \(\zeta\): Source position
- \(m_1,m_2\): Normalised lens masses
- \(z_1,z_2\): Lens positions

The corresponding Jacobian is used to calculate the magnification of individual images:

\[
\mu_i=\frac{1}{|J(z_i)|}
\]

The total magnification is obtained by summing the absolute magnifications of the individual images.

### 2.4 Planetary Mass Ratio

The planetary mass ratio is:

\[
q=\frac{M_p}{M_h}
\]

where \(M_p\) is the planet mass and \(M_h\) is the host-star mass.

The binary-lens model uses the mass ratio and projected separation to investigate planetary perturbations.

### 2.5 Finite-Source Effects

Unlike the point-source approximation, an extended source has a finite angular size.

Its observed magnification depends on the magnification distribution across the stellar surface.

ExoLens investigates finite-source effects through numerical modelling.

---

## 3. Computational Implementation

The project is organised into four primary scientific modules.

| Module | Functionality |
|---|---|
| `physics.py` | Physical constants, Einstein radius and planetary mass ratio |
| `microlensing.py` | Point-lens magnification, trajectories, binary-lens equation, Jacobian and image magnification |
| `detection.py` | Residual calculation, standardised residuals and anomaly detection |
| `parameter_recovery.py` | Numerical recovery of binary-lens parameters |

The implementation combines numerical calculations using NumPy and SciPy with scientific visualisation using Matplotlib.

## 4. Interactive Application

ExoLens includes an interactive Streamlit application.

The application allows users to define a planetary system using parameters such as:

- Host-star mass
- Planet mass
- Lens distance
- Source distance
- Planetary separation
- Advanced simulation settings

The application provides four main stages:

1. Physical System Definition
2. Microlensing Simulation
3. Exoplanet Detection and Recovery
4. Planet Parameter Recovery

To launch the application:

```bash
streamlit run app.py
```

## 5. Parameter Recovery and Validation

The parameter recovery implementation uses numerical optimisation with SciPy.

The binary-lens parameters are estimated by fitting simulated microlensing behaviour.

A representative parameter recovery experiment produced:

| Parameter | Recovered Value |
|---|---:|
| Planet-host mass ratio (q) | 0.00095464239 |
| Projected separation (s) | 1.000054 |
| Trajectory orientation (α) | 20.0007° |
| Reduced chi-squared | 0.9732 |

These values represent one demonstrated recovery experiment, rather than a general accuracy guarantee.

The independently implemented calculations are also compared against MulensModel to evaluate numerical consistency.

## 6. Repository Structure

```text
ExoLens/
│
├── app.py
├── test.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── src/
│   ├── __init__.py
│   ├── physics.py
│   ├── microlensing.py
│   ├── detection.py
│   └── parameter_recovery.py
│
└── notebooks/
    ├── PointLens.ipynb
    ├── BinaryLens.ipynb
    ├── FiniteSource.ipynb
    ├── Comparison.ipynb
    └── ExoplanetDetection.ipynb
```

## 7. Installation and Usage

### Requirements

- Python 3.10+
- NumPy
- SciPy
- Matplotlib
- Pandas
- Streamlit
- MulensModel
- Jupyter

### Setup

Clone the repository:

```bash
git clone https://github.com/KookyGuard/ExoLens.git
cd ExoLens
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch ExoLens:

```bash
streamlit run app.py
```

## 8. Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- Pandas
- Streamlit
- MulensModel
- Jupyter Notebook

## 9. References

The project is informed by research on gravitational microlensing, binary-lens modelling and exoplanet detection.

Additional references and methodological comparisons are documented within the project notebooks.

## 10. License

This project is distributed under the GNU General Public License v3.0. See [LICENSE](LICENSE) for details.

---

**ExoLens | Exploring planetary systems through gravitational microlensing.**
