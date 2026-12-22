Abstract
I built a simple analytical model of an n-type monolayer MoS₂ FET to see how temperature and contact resistance affect its current. Raising the temperature from 300 K to 400 K lowered the drain current by about 25% (V_GS = 2 V, V_DS = 0.1 V). Raising the contact resistance from 0 to 100 kΩ lowered it by about 43% (V_GS = 1.5 V, V_DS = 0.5 V). The parameters are assumed, not measured, so these numbers show trends only.
Why this project
MoS₂ is a candidate channel material for very small transistors. I wanted to understand which effects control its I–V behaviour, using a model simple enough to follow line by line.
Model
The oxide capacitance is combined in series with a constant quantum capacitance to give C_eff. Mobility follows μ(T) ∝ T^(−1.3). With V_ov = V_GS − V_th, the channel voltage is V = V_DS − I_D·R_c:
• Linear region (V < V_ov): I_D = μ C_eff (W/L) (V_ov·V − V²/2)
• Saturation (V ≥ V_ov): I_D = μ C_eff (W/L) V_ov²/2
• Below threshold (V_ov ≤ 0): I_D = 0
Since V depends on I_D, I solve it by damped iteration.
Parameter	Value
Threshold voltage V_th	0.5 V
Default contact resistance R_c	20 kΩ
μ C_eff W/L at 300 K	about 12.0 µA/V²
Mobility temperature exponent	1.3
Results
Temperature (transfer curves, V_DS = 0.1 V)
Current starts at V_th = 0.5 V and is lower at higher temperature, because mobility falls. At V_GS = 2 V:
Temperature	I_D (µA)
250 K	1.54
300 K	1.30
350 K	1.12
400 K	0.97
Output curves (300 K)
The saturation current rises from 0.54 µA at V_GS = 0.8 V to 10.15 µA at 1.8 V, following V_ov². Saturation also starts later than V_DS = V_ov (about 1.5 V instead of 1.3 V at V_GS = 1.8 V), because part of V_DS drops across R_c.
Contact resistance (V_GS = 1.5 V, V_DS = 0.5 V, 300 K)
R_c (kΩ)	I_D (µA)	Drop from R_c = 0
0	4.51	0%
10	4.24	5.9%
20	3.99	11.5%
50	3.34	26.0%
100	2.57	43.0%
The effect is small below about 10 kΩ and grows quickly after that. In the plot, the R_c = 0 point is drawn at 1 Ω because the axis is logarithmic.
Limitations
• R_c only reduces the drain voltage. Its source-side drop does not reduce V_GS, so saturation current is unaffected by R_c and the model is optimistic at high current.
• There is no subthreshold current, so I_D is exactly zero below 0.5 V.
• Traps, hysteresis, Schottky contacts, self-heating and short-channel effects are ignored.
• The model has not been checked against experimental data.

Conclusion
This small model shows how two things limit the current in a MoS₂ FET: mobility falling with temperature, and voltage lost across the contacts. Its main weakness is the way contact resistance is treated, so I would fix that before using it for anything more than trends.
Reproducibility
Install the packages with pip install -r requirements.txt, then run python src/run_simulation.py. The script saves the plots and CSV files in results/.
