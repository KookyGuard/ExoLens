# 🔭 ExoLens
### Physics-Based Gravitational Microlensing Simulator and Exoplanet Detection Framework

ExoLens is an independent Python-based computational astrophysics project developed to simulate gravitational microlensing events and investigate planetary signatures in microlensing light curves.

The project implements point-lens and binary-lens models from their underlying physical equations, including polynomial-based image solving, Jacobian magnification, finite-source integration, caustic analysis, planetary anomaly detection and parameter recovery.

Independent numerical implementations are validated against **MulensModel**, providing a reference for evaluating the accuracy of the simulated results.

---

## 1. Scientific Background

Gravitational microlensing occurs when a foreground object passes close to the line of sight between an observer and a distant source star. Its gravitational field bends the incoming light, producing an observable magnification.

A planetary companion can introduce additional perturbations into the microlensing light curve. By analysing these deviations, it is possible to investigate the properties of planets orbiting distant stars.

ExoLens explores this process through analytical modelling, numerical computation and parameter estimation.

## 2. Physics and Mathematical Modelling

### 2.1 Einstein Radius

The angular Einstein radius is:

\[
\theta_E = \sqrt{\frac{4GM}{c^2}
\frac{D_S-D_L}{D_LD_S}}
\]

It establishes the characteristic angular scale of gravitational lensing.

### 2.2 Point-Lens Model

For a point source and a single point-mass lens:

\[
A(u)=\frac{u^2+2}{u\sqrt{u^2+4}}
\]

The source trajectory is:

\[
u(t)=\sqrt{u_0^2+
\left(\frac{t-t_0}{t_E}\right)^2}
\]

The model is used to generate the baseline microlensing light curve.

### 2.3 Binary-Lens Model

The binary-lens equation is implemented in the complex plane:

\[
\zeta=z-
\frac{m_1}{\bar z-\bar z_1}
-
\frac{m_2}{\bar z-\bar z_2}
\]

where the two lens masses contribute to the deflection of light.

The Jacobian determinant is:

\[
J(z)=1-\left|
\frac{m_1}{(\bar z-\bar z_1)^2}
+
\frac{m_2}{(\bar z-\bar z_2)^2}
\right|^2
\]

The magnification of an individual image is:

\[
\mu_i=\frac{1}{|J(z_i)|}
\]

The total magnification is obtained by summing the absolute magnifications of all physical images.

### 2.4 Polynomial-Based Image Solving

Rather than relying exclusively on numerical root searches, ExoLens implements a polynomial formulation of the binary-lens equation.

The procedure involves:

1. Constructing polynomial expressions from the binary-lens equation.
2. Combining the expressions to eliminate the complex conjugate dependence.
3. Extracting candidate image positions using polynomial root solving.
4. Filtering non-finite and physically inconsistent candidates using the original lens equation.
5. Calculating the magnification of the accepted images through the Jacobian.

Depending on the source position, the binary-lens system produces three or five physical images.

### 2.5 Finite-Source Modelling

A real source star has a finite angular radius. Consequently, its observed magnification is determined by the contribution of different regions across its surface.

ExoLens implements finite-source magnification through numerical integration over the source disk.

Using polar coordinates:

\[
A_{\mathrm{FS}}=
\frac{1}{\pi\rho^2}
\int_0^\rho\int_0^{2\pi}
A(\zeta+r e^{i\theta})\,r\,d\theta\,dr
\]

where \(\rho\) is the source radius in Einstein-radius units.

Two numerical approaches are explored:

- Numerical evaluation over a discretised source region.
- Adaptive integration using `scipy.integrate.dblquad`.

The adaptive method also returns an estimated integration error.

### 2.6 Critical Curves and Caustics

The critical curves are obtained from the condition:

\[
J(z)=0
\]

Mapping these curves through the binary-lens equation produces caustics in the source plane.

The notebooks visualise critical curves, caustic structures, source positions and finite-source boundaries to investigate the relationship between lens geometry and magnification.

---

## 3. Computational Architecture

The project contains four main Python modules.

| Module | Functionality |
|---|---|
| `physics.py` | Physical constants, Einstein radius and planetary mass ratio |
| `microlensing.py` | Point-lens and binary-lens calculations, trajectories, Jacobian and image magnification |
| `detection.py` | Residual calculation, standardised residuals and planetary anomaly detection |
| `parameter_recovery.py` | Numerical optimisation and binary-lens parameter recovery |

The Jupyter notebooks contain the extended mathematical development, numerical experiments and validation studies.

## 4. Exoplanet Detection and Parameter Recovery

ExoLens investigates planetary perturbations through synthetic microlensing light curves.

The detection workflow includes:

- Single-lens baseline modelling.
- Binary-lens light-curve generation.
- Residual calculation.
- Standardised residual analysis.
- Anomaly detection and grouping.
- Numerical parameter optimisation.

The fitting process investigates the recovery of planetary mass ratio, projected separation and trajectory orientation.

## 5. Validation Against MulensModel

MulensModel is used as an independent reference implementation.

The project includes comparisons involving:

- Binary-lens image positions.
- Magnification calculations.
- Finite-source light curves using the VBBL method.
- Recovered planetary parameters.
- Point-source and finite-source magnification differences.

The notebooks also evaluate absolute and relative parameter recovery errors for multiple simulated systems.

### Representative Parameter Recovery

One demonstrated binary-lens recovery experiment produced:

| Parameter | Recovered Value |
|---|---:|
| Mass ratio (q) | 0.00095464239 |
| Projected separation (s) | 1.000054 |
| Trajectory orientation (α) | 20.0007° |
| Reduced chi-squared | 0.9732 |

These values correspond to a particular synthetic recovery experiment and should not be interpreted as universal accuracy guarantees.

---

## 6. Interactive Application

ExoLens includes a Streamlit-based interactive application.

Users can define a planetary system through parameters including host-star mass, planet mass, lens and source distances, and projected planetary separation.

The application presents four main stages:

1. Physical system definition.
2. Microlensing simulation.
3. Exoplanet detection and recovery.
4. Planet parameter recovery.

Launch the application using:

```bash
streamlit run app.py
```

---

## 7. Repository Structure

```text
ExoLens/
├── README.md
├── LICENSE
├── requirements.txt
├── app.py
├── test.py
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

## 8. Installation and Usage

### Requirements

- Python 3.10+
- NumPy
- SciPy
- Matplotlib
- Pandas
- Streamlit
- MulensModel
- Jupyter

### Installation

```bash
git clone https://github.com/KookyGuard/ExoLens.git
cd ExoLens

python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the interactive application:

```bash
streamlit run app.py
```

---

## 9. References

The project draws upon research in gravitational microlensing, binary-lens modelling and exoplanet detection.

External numerical validation is performed using [MulensModel](https://github.com/rpoleski/MulensModel).

Additional research references are documented in the project notebooks.

## 10. License

Distributed under the GNU General Public License v3.0. See [LICENSE](LICENSE) for details.

---

**ExoLens | Exploring planetary systems through gravitational microlensing.**
