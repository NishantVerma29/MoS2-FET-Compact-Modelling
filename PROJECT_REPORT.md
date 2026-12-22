# Project Report
## Physics-Based Compact Modelling and I–V Characteristics Analysis of a Monolayer MoS₂ FET

### Abstract
A compact analytical model for an n-type monolayer MoS₂ field-effect transistor is implemented in Python. The model combines oxide and approximate quantum capacitance, a temperature-dependent mobility law, a gradual-channel current expression and a lumped series contact resistance. Transfer characteristics, output characteristics and contact-resistance sensitivity are computed and exported as plots and CSV datasets. The study is intended as a reproducible modelling exercise; its parameter set is illustrative and is not calibrated to a fabricated device.

### 1. Background
Two-dimensional semiconductors such as MoS₂ are studied as possible channel materials for scaled electronic devices. Device behaviour depends on electrostatics, carrier transport and contact effects. A compact model is useful for exploring these dependencies without claiming the predictive accuracy of a calibrated device simulator.

### 2. Methodology
The oxide capacitance is calculated from dielectric permittivity and oxide thickness. A parabolic 2D conduction-band approximation is used to estimate the density of states and a constant quantum capacitance. These capacitances are combined in series to form an effective gate capacitance. Mobility varies with temperature according to a power law. Drain current is evaluated using a piecewise gradual-channel expression, with the intrinsic drain voltage reduced by the voltage drop across a lumped contact resistance. A damped fixed-point iteration solves the current-dependent contact drop.

### 3. Simulation plan
The simulation script generates:
- Transfer curves at 250 K, 300 K, 350 K and 400 K at a fixed drain bias.
- Output curves for several gate-bias values at 300 K.
- A contact-resistance sweep at a fixed gate and drain bias.

Each sweep is saved as a CSV file and a PNG figure in `results/`.

### 4. Discussion framework
The transfer curves allow comparison of the predicted gate control at different temperatures under the selected mobility law. The output curves show the model's linear-to-saturation transition. The contact-resistance sweep illustrates how a larger series resistance reduces the internal channel voltage and therefore the predicted drain current. These are consequences of the assumptions in this compact model, not proof of the behaviour of a particular fabricated MoS₂ transistor.

### 5. Assumptions
- Long-channel gradual-channel approximation.
- Parabolic 2D conduction band and constant 2D density of states.
- Constant degenerate-limit quantum capacitance approximation.
- Power-law temperature dependence of mobility.
- Lumped, symmetric series contact resistance represented by a single effective resistance.
- Illustrative device parameters.

### 6. Limitations
The model does not include subthreshold current, interface traps, hysteresis, detailed Schottky contacts, self-heating, ballistic transport, non-parabolicity, short-channel effects or spatially resolved electrostatics. It is not a Poisson–Schrödinger solver or calibrated TCAD model. The default parameters are not extracted from measurements.

### 7. Conclusion
The project provides a transparent Python workflow for exploring selected electrostatic and transport effects in a simplified monolayer MoS₂ FET. Its main value is the reproducible implementation, parameter sweeps and clear statement of assumptions. A future device-specific study should use documented literature or measured parameters and validate the model against an independent dataset.

### 8. Reproducibility
Install the packages listed in `requirements.txt` and run:

```bash
python src/run_simulation.py
```

The script regenerates the plots and CSV datasets in `results/`.
