"""Paper 1: electricity (3.5); periodic motion (3.6.1).  g = 9.81 m s⁻²."""
from gen.model import Q, P, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ current and resistance
    Q("ELE-01", "current-resistance", title="Charge, resistivity and I–V curves", parts=[
        P(r"A current of 0.25 A flows for 2.0 minutes. Calculate the charge that passes and the number of electrons this represents.", 2,
          [r"30 C;", r"1.9 × 10$^{20}$ electrons;"], d=1),
        P(r"A nichrome wire of length 1.5 m and diameter 0.30 mm has a resistance of 22 Ω. Calculate the resistivity of nichrome.", 3,
          [r"1.0 × 10$^{-6}$ Ω m;", r"Area = π(0.15 × 10$^{-3}$)$^2$ = 7.1 × 10$^{-8}$ m$^2$;", r"Use of $\rho=\frac{RA}{L}$;"], d=2, answer=r"1.0 × 10$^{-6}$ Ω m", unit="Ω m"),
        P(r"Explain the shape of the I–V characteristic of a filament lamp.", 2,
          [r"As current increases the filament gets hotter;", r"Resistance increases (ions vibrate more), so the gradient of the I–V graph decreases;"], d=2),
    ]),
    Q("ELE-02", "current-resistance", title="Diodes and superconductors", parts=[
        P(r"Describe the I–V characteristic of a semiconductor diode.", 2, [r"Very high resistance / almost no current in reverse bias;", r"Current rises steeply in forward bias above about 0.6 V (threshold);"], d=1),
        P(r"State what is meant by a superconductor and by its critical temperature.", 2,
          [r"A material with zero resistivity;", r"Critical temperature: the temperature at or below which it becomes superconducting;"], d=1),
        P(r"Give one use of superconductors.", 1, [r"Strong electromagnets (MRI, particle accelerators) / power cables with no energy loss;"], d=1),
    ]),
    Q("ELE-03", "current-resistance", title="Required practical 5: resistivity", kind="prac", parts=[
        P(r"Describe how to determine the resistivity of a metal wire by measuring resistance for several lengths, and how to use a graph to find the resistivity.", 4,
          [r"Measure the diameter with a micrometer at several points and find the mean, then the area;", r"Measure $V$ and $I$ for several lengths (crocodile clip on wire, metre rule) and calculate $R$;",
           r"Plot $R$ against $L$;", r"Gradient = $\frac{\rho}{A}$, so $\rho$ = gradient × $A$;"], d=3),
        P(r"Explain why a small current is used.", 1, [r"Prevents the wire heating up, which would change its resistance;"], d=2),
        P(r"The graph of $R$ against $L$ does not pass through the origin. Suggest a reason.", 1, [r"Contact resistance at the clips / zero error on the metre rule;"], d=3),
    ]),
    # ------------------------------------------------------------------ circuits
    Q("CIR-01", "circuits", title="A thermistor potential divider", parts=[
        P(r"A 2.2 kΩ resistor and a thermistor are connected in series across a 9.0 V supply. At 20 °C the thermistor's resistance is 4.7 kΩ. Calculate the pd across the thermistor.", 2,
          [r"6.1 V;", r"$V=9.0 \times \frac{4.7}{6.9}$;"], d=1, answer="6.1 V", unit="V"),
        P(r"Explain what happens to this pd as the temperature rises.", 2, [r"Resistance of the (NTC) thermistor decreases;", r"It takes a smaller share of the supply pd, so the pd falls;"], d=2),
        P(r"A voltmeter of resistance 10 kΩ is connected across the thermistor at 20 °C. Calculate the reading.", 3,
          [r"5.3 V;", r"Parallel combination = 3.2 kΩ;", r"$V=9.0 \times \frac{3.2}{5.4}$;"], d=4, answer="5.3 V", unit="V"),
    ]),
    Q("CIR-02", "circuits", title="Series and parallel resistors", parts=[
        P(r"A 6.0 Ω resistor is in series with a parallel pair of 4.0 Ω and 12 Ω resistors, across a 12 V supply of negligible internal resistance. Calculate the current in the 12 Ω resistor.", 4,
          [r"0.33 A;", r"Parallel pair = 3.0 Ω, total 9.0 Ω;", r"Supply current 1.33 A;", r"pd across parallel pair 4.0 V;"], d=2, answer="0.33 A", unit="A"),
        P(r"Calculate the power dissipated in the 6.0 Ω resistor.", 1, [r"11 W (10.7 W);"], d=1),
    ]),
    Q("CIR-03", "circuits", title="Conservation laws in circuits", parts=[
        P(r"State the conservation law that applies at a junction in a circuit.", 1, [r"Conservation of charge: current in = current out;"], d=1),
        P(r"State the conservation law that applies around a closed loop.", 1, [r"Conservation of energy: sum of emfs = sum of pds;"], d=1),
        P(r"Explain how a light-dependent resistor (LDR) in a potential divider can be used to switch on a lamp when it gets dark.", 2,
          [r"In the dark the LDR's resistance increases;", r"So the pd across it increases and can be used to trigger the switching circuit;"], d=2),
        P(r"Calculate the energy delivered when 200 C of charge passes through a 1.5 V cell.", 1, [r"300 J;"], d=1),
    ]),
    # ------------------------------------------------------------------ emf and internal resistance
    Q("EMF-01", "emf-internal-resistance", title="Internal resistance of a cell", parts=[
        P(r"A cell of emf 1.5 V drives a current of 0.60 A through a 2.0 Ω resistor. Calculate the terminal pd and the internal resistance.", 3,
          [r"Terminal pd = 1.2 V;", r"Lost volts = 0.3 V;", r"$r$ = 0.50 Ω;"], d=2),
        P(r"State the value of the external resistance for which the power delivered to it is a maximum.", 1, [r"Equal to the internal resistance (0.50 Ω);"], d=3),
        P(r"Explain what is meant by lost volts.", 1, [r"The pd across the internal resistance, i.e. energy per coulomb dissipated inside the cell;"], d=1),
    ]),
    Q("EMF-02", "emf-internal-resistance", title="Required practical 6", kind="prac",
      figs=[C("Current $I$ / A", "Terminal pd $V$ / V", {"": [(0.0, 4.5), (0.5, 3.9), (1.0, 3.3), (1.5, 2.7), (2.0, 2.1), (2.5, 1.5)]}, style="points", xlim=(0, 3), ylim=(0, 5))],
      parts=[
          P(r"The graph shows terminal pd against current for a battery. Determine the emf and the internal resistance.", 2, [r"emf = 4.5 V (intercept);", r"$r$ = 1.2 Ω (−gradient);"], d=2),
          P(r"Calculate the current if the battery is short-circuited.", 1, [r"3.75 A (= emf / $r$);"], d=2),
          P(r"Explain why the switch should be opened between readings.", 1, [r"Prevents the battery heating up, which would change its internal resistance;"], d=2),
          P(r"Suggest why a protective resistor is included in series with the battery.", 1, [r"Limits the maximum current (protects the battery / ammeter);"], d=2),
      ]),
    Q("EMF-03", "emf-internal-resistance", title="Starting a car", parts=[
        P(r"A 12 V car battery has an internal resistance of 0.020 Ω. When the starter motor is switched on it draws 150 A. Calculate the terminal pd.", 2,
          [r"9.0 V;", r"Lost volts = 150 × 0.020 = 3.0 V;"], d=2, answer="9.0 V", unit="V"),
        P(r"Explain why the headlights dim when the starter motor is switched on.", 2, [r"Large current gives large lost volts;", r"So the terminal pd across the lights falls and their power decreases;"], d=2),
    ]),
    # ------------------------------------------------------------------ circular motion
    Q("CRM-01", "circular-motion", title="A car on a bend", parts=[
        P(r"A car of mass 1200 kg travels round a bend of radius 50 m at 15 m s$^{-1}$. Calculate the centripetal force.", 2, [r"5400 N;", r"$a=\frac{v^2}{r}$ = 4.5 m s$^{-2}$;"], d=1,
          answer="5400 N", unit="N"),
        P(r"State what provides this force.", 1, [r"Friction between the tyres and the road;"], d=1),
        P(r"Calculate the angular speed of the car.", 1, [r"0.30 rad s$^{-1}$;"], d=1),
        P(r"Explain why the car is accelerating even though its speed is constant.", 2, [r"Its direction (and so velocity) is changing;", r"Acceleration is towards the centre of the circle;"], d=2),
    ]),
    Q("CRM-02", "circular-motion", title="A vertical circle", parts=[
        P(r"A 0.20 kg mass on a string is whirled in a vertical circle of radius 0.60 m. Calculate the minimum speed at the top for the string to stay taut.", 2,
          [r"2.4 m s$^{-1}$;", r"$mg=\frac{mv^2}{r}$ so $v=\sqrt{gr}$;"], d=3, answer=r"2.4 m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"Calculate the tension at the bottom of the circle when the speed there is 5.0 m s$^{-1}$.", 2, [r"10 N;", r"$T=mg+\frac{mv^2}{r}$;"], d=3, answer="10 N", unit="N"),
        P(r"Explain why the tension is greatest at the bottom.", 1, [r"Tension must both balance the weight and provide the centripetal force (and the speed is greatest there);"], d=3),
    ]),
    Q("CRM-03", "circular-motion", title="A spinning disc", parts=[
        P(r"A disc of diameter 0.12 m spins at 500 revolutions per minute. Calculate its angular speed, the speed of a point on its edge and the centripetal acceleration there.", 3,
          [r"$\omega$ = 52 rad s$^{-1}$;", r"$v$ = 3.1 m s$^{-1}$;", r"$a$ = 160 m s$^{-2}$;"], d=2),
        P(r"State the relationship between the radian and the degree.", 1, [r"2π rad = 360° (1 rad ≈ 57.3°);"], d=1),
    ]),
    # ------------------------------------------------------------------ SHM
    Q("SHM-01", "shm", title="A mass–spring oscillator", parts=[
        P(r"A 0.50 kg mass oscillates on a spring of stiffness 20 N m$^{-1}$. Calculate the period.", 2, [r"0.99 s;", r"$T=2\pi\sqrt{\frac{m}{k}}$;"], d=1, answer="0.99 s", unit="s"),
        P(r"The amplitude is 4.0 cm. Calculate the maximum speed.", 2, [r"0.25 m s$^{-1}$;", r"$v_{max}=\omega A$ with $\omega=\frac{2\pi}{T}$;"], d=2, answer=r"0.25 m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"Calculate the maximum acceleration.", 1, [r"1.6 m s$^{-2}$;"], d=2),
        P(r"Calculate the total energy of the oscillation.", 1, [r"0.016 J;"], d=2),
    ]),
    Q("SHM-02", "shm", title="Defining SHM; a pendulum on the Moon", parts=[
        P(r"State the conditions for simple harmonic motion.", 2, [r"Acceleration proportional to displacement;", r"And directed towards the equilibrium position (opposite to displacement);"], d=1),
        P(r"A pendulum has a period of 2.0 s on Earth. Calculate its period on the Moon, where $g$ = 1.62 m s$^{-2}$.", 2, [r"4.9 s;", r"$T \propto \frac{1}{\sqrt{g}}$;"], d=2,
          answer="4.9 s", unit="s"),
        P(r"State the velocity of an oscillator at maximum displacement.", 1, [r"Zero;"], d=1),
    ]),
    Q("SHM-03", "shm", title="Forced vibrations and resonance", parts=[
        P(r"Explain what is meant by resonance.", 2, [r"When the driving frequency equals the natural frequency;", r"Maximum amplitude / maximum energy transfer to the oscillator;"], d=1),
        P(r"Describe the effect of increased damping on a resonance curve.", 2, [r"Lower peak amplitude;", r"Broader peak (and slightly lower resonant frequency);"], d=2),
        P(r"Give one example where resonance is a problem and one where it is useful.", 1, [r"e.g. bridges/buildings in wind; useful: microwave ovens, musical instruments, radio tuning;"], d=1),
        P(r"State what is meant by critical damping and why it is used in car suspension.", 1, [r"Returns to equilibrium in the shortest time without oscillating – so the car does not bounce;"], d=2),
    ]),
    Q("SHM-04", "shm", title="Required practical 7: mass–spring system", kind="prac", parts=[
        P(r"A student measures the period $T$ for several masses $m$ on a spring and plots $T^2$ against $m$. The gradient is 0.80 s$^2$ kg$^{-1}$. Determine the spring constant.", 3,
          [r"49 N m$^{-1}$;", r"$T^2=\frac{4\pi^2}{k}m$, so gradient = $\frac{4\pi^2}{k}$;", r"$k=\frac{4\pi^2}{0.80}$;"], d=3, answer=r"49 N m$^{-1}$", unit=r"N m$^{-1}$"),
        P(r"Explain why the student timed 10 oscillations rather than one.", 1, [r"Reduces the percentage uncertainty in $T$ (reaction time is a smaller fraction);"], d=1),
        P(r"State the purpose of a fiducial marker.", 1, [r"Marks the equilibrium position, where timing starts and stops (the mass moves fastest there);"], d=2),
    ]),
]
