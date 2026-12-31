"""More Paper 2 practice questions (added 2026-12-09): sections 3.6-3.8. Numbers computed in Python with data-booklet
values (G = 6.67 × 10⁻¹¹ N m² kg⁻², Earth mass 5.97 × 10²⁴ kg, radius 6.37 × 10⁶ m, k = 8.99 × 10⁹ N m² C⁻², ε₀ = 8.85 × 10⁻¹² F m⁻¹,
R = 8.31 J mol⁻¹ K⁻¹, k_B = 1.38 × 10⁻²³ J K⁻¹, N_A = 6.02 × 10²³ mol⁻¹, 1 u = 1.661 × 10⁻²⁷ kg = 931.5 MeV)."""
from gen.model import Q, P, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 3.6.1 periodic motion
    Q("CRM-24", "circular-motion", title="Mass on a string", parts=[
        P(r"A 0.15 kg mass on a string of length 0.80 m is whirled in a horizontal circle at 3.0 revolutions per second. Calculate its angular speed.", 1, [r"$\omega$ = 2π × 3.0 = 18.8 rad s$^{-1}$;"], d=1),
        P(r"Calculate the tension needed to provide the centripetal force. Ignore gravity.", 2, [r"$F=m\omega^2r$;", r"= 43 N;"], d=2, answer="43 N", unit="N"),
        P(r"Explain why an object moving in a circle at constant speed is accelerating.", 2, [r"Its direction (and so velocity) is continually changing;", r"Acceleration is a change in velocity; it is directed towards the centre;"], d=1),
    ]),
    Q("CRM-25", "circular-motion", title="Car over a hump", parts=[
        P(r"A car drives over a hump-backed bridge with a radius of curvature of 20 m. Show that the maximum speed at which the car stays in contact with the road is about 14 m s$^{-1}$.", 3,
          [r"At the top, $mg-R=\frac{mv^2}{r}$;", r"Contact lost when $R$ = 0, so $v=\sqrt{gr}$;", r"$v=\sqrt{9.81 \times 20}$ = 14.0 m s$^{-1}$;"], d=3),
        P(r"Explain why a passenger feels 'lighter' as the car passes over the top.", 2, [r"The reaction force from the seat is less than the weight;", r"Because part of the weight provides the centripetal force;"], d=2),
    ]),
    Q("CRM-26", "circular-motion", title="Vertical loop", parts=[
        P(r"A roller coaster car goes round a vertical loop of radius 4.0 m. Calculate the minimum speed at the top for the car to stay on the track.", 2, [r"$mg=\frac{mv^2}{r}$;", r"$v$ = 6.3 m s$^{-1}$;"], d=2),
        P(r"Explain why the reaction force on a rider is greatest at the bottom of the loop.", 2, [r"At the bottom $R-mg=\frac{mv^2}{r}$ so $R=mg+\frac{mv^2}{r}$;", r"Speed is also greatest at the bottom, so $R$ is greatest;"], d=3),
    ]),
    Q("SHM-24", "shm", title="Mass–spring system", parts=[
        P(r"A 0.40 kg mass oscillates on a spring of stiffness 25 N m$^{-1}$. Calculate the period.", 2, [r"$T=2\pi\sqrt{\frac{m}{k}}$;", r"= 0.79 s;"], d=1, answer="0.79 s", unit="s"),
        P(r"The amplitude is 5.0 cm. Calculate the maximum speed and maximum acceleration.", 3, [r"$\omega=\frac{2\pi}{T}$ = 7.9 rad s$^{-1}$;", r"$v_{max}=\omega A$ = 0.40 m s$^{-1}$;", r"$a_{max}=\omega^2A$ = 3.1 m s$^{-2}$;"], d=2),
        P(r"State the defining equation of simple harmonic motion and explain what it means.", 2, [r"$a=-\omega^2x$;", r"Acceleration is proportional to displacement and directed towards the equilibrium position (opposite to displacement);"], d=1),
    ]),
    Q("SHM-25", "shm", title="Energy in SHM", parts=[
        P(r"Sketch graphs of kinetic energy, potential energy and total energy against displacement for an undamped oscillator.", 3,
          [r"KE: inverted parabola, maximum at $x$ = 0, zero at ±A;", r"PE: parabola, zero at $x$ = 0, maximum at ±A;", r"Total energy: horizontal line;"], d=2, draw=1),
        P(r"Explain what is meant by critical damping and give an example.", 2, [r"The system returns to equilibrium in the shortest time without oscillating;", r"e.g. car suspension;"], d=2),
    ]),
    Q("SHM-26", "shm", title="Resonance", parts=[
        P(r"Explain what is meant by resonance.", 2, [r"When the driving frequency equals the natural frequency of the system;", r"The amplitude of oscillation becomes a maximum (energy transfer is most efficient);"], d=1),
        P(r"Sketch amplitude–frequency curves for a lightly damped and a heavily damped oscillator on the same axes.", 3,
          [r"Both peak near the natural frequency;", r"Heavier damping gives a lower, broader peak;", r"Heavier damping peak shifted slightly to a lower frequency;"], d=3, draw=1),
        P(r"A simple pendulum has length 1.2 m. Calculate its period.", 1, [r"2.2 s;"], d=1),
    ]),
    # ------------------------------------------------------------------ 3.6.2 thermal physics
    Q("THE-24", "thermal-energy", title="Heating water", parts=[
        P(r"A 2.2 kW kettle heats 1.5 kg of water from 15 °C to 100 °C. Calculate the time taken, assuming no energy losses. Specific heat capacity of water = 4200 J kg$^{-1}$ K$^{-1}$.", 3,
          [r"$Q=mc\Delta\theta$ = 1.5 × 4200 × 85;", r"= 5.36 × 10$^5$ J;", r"$t$ = 240 s;"], d=1, answer="240 s", unit="s"),
        P(r"Explain why the actual time is longer.", 1, [r"Energy is lost to the surroundings / to heat the kettle itself;"], d=1),
        P(r"Calculate the energy needed to melt 0.20 kg of ice at 0 °C and warm the water to 20 °C. Specific latent heat of fusion of ice = 3.34 × 10$^5$ J kg$^{-1}$.", 2,
          [r"Melting: 0.20 × 3.34 × 10$^5$ = 6.68 × 10$^4$ J;", r"Total = 6.68 × 10$^4$ + 0.20 × 4200 × 20 = 8.4 × 10$^4$ J;"], d=2),
    ]),
    Q("THE-25", "thermal-energy", title="Mixtures", parts=[
        P(r"0.30 kg of water at 80 °C is mixed with 0.20 kg of water at 20 °C. Calculate the final temperature, assuming no energy is lost.", 2,
          [r"Energy lost by hot water = energy gained by cold: 0.30($80-\theta$) = 0.20($\theta-20$);", r"$\theta$ = 56 °C;"], d=2),
        P(r"Explain, in terms of molecules, why the temperature stays constant while a substance melts.", 2,
          [r"Energy supplied increases the potential energy of the molecules (breaking bonds);", r"Not the kinetic energy, so the temperature does not rise;"], d=2),
        P(r"Explain what is meant by internal energy.", 2, [r"The sum of the randomly distributed kinetic and potential energies of the molecules;", r"in a system;"], d=1),
    ]),
    Q("THE-26", "thermal-energy", title="Specific heat capacity by an electrical method", also=["practical"], parts=[
        P(r"A 1.0 kg aluminium block is heated by a 12 V heater carrying 3.5 A for 600 s. Its temperature rises by 28 K. Calculate the specific heat capacity of aluminium.", 3,
          [r"Energy = $VIt$ = 2.52 × 10$^4$ J;", r"$c=\frac{Q}{m\Delta\theta}$;", r"= 900 J kg$^{-1}$ K$^{-1}$;"], d=2, answer=r"900 J kg$^{-1}$ K$^{-1}$"),
        P(r"State two ways of improving the accuracy of this experiment.", 2, [r"Insulate the block (lagging);", r"Put oil in the thermometer hole for good thermal contact / record the maximum temperature after switching off;"], d=2),
    ]),
    Q("GAS-24", "ideal-gases", title="Ideal gas equation", parts=[
        P(r"A container of volume 0.050 m$^3$ holds air at 1.0 × 10$^5$ Pa and 290 K. Calculate the number of moles of gas.", 2, [r"$n=\frac{pV}{RT}$;", r"= 2.1 mol;"], d=1, answer="2.1 mol"),
        P(r"Calculate the number of molecules.", 1, [r"1.2 × 10$^{24}$;"], d=1),
        P(r"State three assumptions of the kinetic theory model of an ideal gas.", 3,
          [r"Molecules have negligible volume compared with the container;", r"Collisions are elastic;", r"No intermolecular forces except during collisions / motion is random / time of collision negligible;"], d=1),
    ]),
    Q("GAS-25", "ideal-gases", title="Molecular speeds", parts=[
        P(r"Calculate the mean kinetic energy of a molecule of a gas at 300 K.", 1, [r"$\frac{3}{2}kT$ = 6.2 × 10$^{-21}$ J;"], d=1),
        P(r"A nitrogen molecule has mass 4.65 × 10$^{-26}$ kg. Calculate its rms speed at 300 K.", 2, [r"$\frac{1}{2}m(c_{rms})^2=\frac{3}{2}kT$;", r"$c_{rms}$ = 520 m s$^{-1}$;"], d=2),
        P(r"Explain what is meant by Brownian motion and how it provides evidence for the existence of atoms.", 3,
          [r"Random, jerky motion of small particles (e.g. smoke) seen in a fluid;", r"Caused by collisions with fast-moving, invisible molecules;", r"So the fluid must consist of moving particles;"], d=2),
    ]),
    Q("GAS-26", "ideal-gases", title="Gas laws", parts=[
        P(r"A gas at 2.0 × 10$^5$ Pa occupies 3.0 litres. It expands at constant temperature to 5.0 litres. Calculate the new pressure.", 1, [r"1.2 × 10$^5$ Pa;"], d=1),
        P(r"A tyre has a pressure of 2.4 × 10$^5$ Pa at 280 K. Calculate the pressure at 310 K, assuming the volume is constant.", 2, [r"$\frac{p_1}{T_1}=\frac{p_2}{T_2}$;", r"$p_2$ = 2.7 × 10$^5$ Pa;"], d=1),
        P(r"Describe how absolute zero could be found using the pressure of a fixed mass of gas.", 4,
          [r"Gas in a flask at constant volume connected to a pressure gauge;", r"Flask in a water bath; record pressure at a range of temperatures (heat and stir);",
           r"Plot pressure against temperature in °C;", r"Extrapolate the straight line to zero pressure: intercept at about −273 °C;"], d=3),
        P(r"Explain why the work done by a gas expanding at constant pressure is $p\Delta V$.", 2, [r"Work = force × distance = $pA \times \Delta x$;", r"$A\Delta x=\Delta V$;"], d=3),
    ]),
    # ------------------------------------------------------------------ 3.7 fields
    Q("GRA-24", "gravitational-fields", title="Satellites", parts=[
        P(r"Show that the radius of orbit of a geostationary satellite is about 4.2 × 10$^7$ m.", 3,
          [r"$\frac{GMm}{r^2}=m\omega^2r$ (or $T^2=\frac{4\pi^2}{GM}r^3$);", r"$T$ = 24 h = 8.64 × 10$^4$ s;", r"$r$ = 4.22 × 10$^7$ m;"], d=3),
        P(r"State two features of a geostationary orbit other than its period.", 2, [r"Above the equator;", r"Moves in the same direction as the Earth rotates (west to east);"], d=1),
        P(r"Calculate the orbital speed of a satellite 400 km above the Earth's surface.", 2, [r"$v=\sqrt{\frac{GM}{r}}$ with $r$ = 6.77 × 10$^6$ m;", r"= 7.7 × 10$^3$ m s$^{-1}$;"], d=2),
    ]),
    Q("GRA-25", "gravitational-fields", title="Gravitational potential", parts=[
        P(r"Explain what is meant by gravitational potential at a point.", 2, [r"Work done per unit mass;", r"to move a small mass from infinity to that point;"], d=1),
        P(r"Calculate the work needed to lift a 1000 kg satellite from the Earth's surface to a height of 400 km.", 3,
          [r"$\Delta V=GM\left(\frac{1}{R}-\frac{1}{R+h}\right)$;", r"= 3.69 × 10$^6$ J kg$^{-1}$;", r"Work = 3.7 × 10$^9$ J;"], d=3),
        P(r"Calculate the escape velocity from the Earth's surface.", 2, [r"$v=\sqrt{\frac{2GM}{R}}$;", r"= 1.1 × 10$^4$ m s$^{-1}$;"], d=2),
    ]),
    Q("GRA-26", "gravitational-fields", title="Field strength", parts=[
        P(r"The Moon has mass 7.35 × 10$^{22}$ kg and radius 1.74 × 10$^6$ m. Calculate the gravitational field strength at its surface.", 2, [r"$g=\frac{GM}{r^2}$;", r"= 1.6 N kg$^{-1}$;"], d=1),
        P(r"Sketch a graph of gravitational field strength against distance from the centre of a planet, from the surface outwards.", 2, [r"Curve starting at $g_s$ at $R$;", r"Falling as $\frac{1}{r^2}$ (quarter at 2R);"], d=2, draw=1),
        P(r"Explain what the gradient of a graph of gravitational potential against distance represents.", 1, [r"(Minus) the gravitational field strength;"], d=3),
    ]),
    Q("ELF-24", "electric-fields", title="Coulomb's law", parts=[
        P(r"Calculate the electrostatic force between the proton and electron in a hydrogen atom, 5.3 × 10$^{-11}$ m apart.", 2, [r"$F=\frac{Qq}{4\pi\varepsilon_0r^2}$;", r"= 8.2 × 10$^{-8}$ N;"], d=2),
        P(r"The gravitational force between them is 3.6 × 10$^{-47}$ N. Comment on the relative sizes of the two forces.", 1, [r"The electrostatic force is about 10$^{39}$ times larger, so gravity is negligible at atomic scales;"], d=2),
        P(r"Calculate the field strength and potential 0.20 m from a point charge of +4.0 nC.", 2, [r"$E$ = 900 N C$^{-1}$;", r"$V$ = 180 V;"], d=2),
    ]),
    Q("ELF-25", "electric-fields", title="Uniform fields", parts=[
        P(r"Two parallel plates 5.0 cm apart have a pd of 2.0 kV between them. Calculate the electric field strength and the force on an electron between them.", 2, [r"$E$ = 4.0 × 10$^4$ V m$^{-1}$;", r"$F$ = 6.4 × 10$^{-15}$ N;"], d=1),
        P(r"An electron enters the field close to the negative plate at 2.5 × 10$^7$ m s$^{-1}$ at right angles to it. The plates are 8.0 cm long. Calculate the vertical deflection of the electron as it leaves the plates.", 4,
          [r"Time between plates = 3.2 × 10$^{-9}$ s;", r"Acceleration = $\frac{eE}{m}$ = 7.0 × 10$^{15}$ m s$^{-2}$;", r"$s=\frac{1}{2}at^2$;", r"= 0.036 m;"], d=4),
        P(r"Describe the path of the electron between the plates and afterwards.", 2, [r"Parabolic between the plates (towards the positive plate);", r"Straight line after leaving the field;"], d=2),
    ]),
    Q("ELF-26", "electric-fields", title="Equipotentials", parts=[
        P(r"Sketch the field lines and equipotentials around an isolated positive point charge.", 3, [r"Radial field lines pointing outwards;", r"Equipotentials as concentric circles;", r"Equipotentials getting further apart with distance (for equal steps in $V$);"], d=2, draw=1),
        P(r"Explain why no work is done when a charge moves along an equipotential.", 1, [r"There is no change in potential, so $W=Q\Delta V$ = 0;"], d=1),
        P(r"State two similarities and one difference between gravitational and electric fields.", 3,
          [r"Both are inverse-square laws for point sources;", r"Field strength is force per unit mass / charge in each (potential defined similarly);", r"Gravitational forces are always attractive, electric forces can repel;"], d=2),
    ]),
    Q("CAP-24", "capacitors", title="Charging and energy", parts=[
        P(r"A 470 μF capacitor is charged to 12 V. Calculate the charge stored and the energy stored.", 2, [r"$Q$ = 5.6 × 10$^{-3}$ C;", r"$E$ = 0.034 J;"], d=1),
        P(r"Sketch a graph of charge against pd for a capacitor and state what the area under it represents.", 2, [r"Straight line through the origin;", r"Area = energy stored;"], d=1),
        P(r"Calculate the capacitance of an air-filled parallel-plate capacitor with plates of area 0.040 m$^2$ and separation 1.0 mm.", 1, [r"$C=\frac{\varepsilon_0A}{d}$ = 3.5 × 10$^{-10}$ F;"], d=2),
        P(r"Explain how a dielectric increases the capacitance.", 2, [r"Polar molecules in the dielectric align with the field (rotate);", r"They produce an opposing field, reducing the pd for the same charge, so $C=\frac{Q}{V}$ increases;"], d=3),
    ]),
    Q("CAP-25", "capacitors", title="Discharge", parts=[
        P(r"The 470 μF capacitor charged to 12 V discharges through a 22 kΩ resistor. Calculate the time constant.", 1, [r"10 s;"], d=1),
        P(r"Calculate the pd across the capacitor after 20 s.", 2, [r"$V=V_0e^{-t/RC}$;", r"= 1.7 V;"], d=2, answer="1.7 V", unit="V"),
        P(r"Calculate the time for the charge to halve.", 1, [r"0.69RC = 7.1 s (accept 6.9–7.2);"], d=2),
        P(r"Explain how a graph of $\ln V$ against $t$ can be used to find the time constant.", 2, [r"$\ln V=\ln V_0-\frac{t}{RC}$: a straight line;", r"Gradient = $-\frac{1}{RC}$;"], d=3),
    ]),
    Q("CAP-26", "capacitors", title="Capacitors in practice", also=["practical"], parts=[
        P(r"Describe an experiment to investigate how the pd across a capacitor changes as it discharges through a resistor.", 6,
          [r"Circuit: power supply, two-way switch, capacitor, resistor and voltmeter (or data logger) across the capacitor;", r"Charge the capacitor fully, then switch to discharge through the resistor;",
           r"Start the stopwatch at the moment of switching;", r"Record pd at regular time intervals (e.g. every 5 s) or use a data logger for fast discharges;",
           r"Choose $R$ and $C$ so the time constant is long (e.g. tens of seconds); repeat for means;", r"Plot $\ln V$ against $t$; gradient = $-\frac{1}{RC}$;"], d=3, ext=True),
    ]),
    Q("MAG-24", "magnetic-fields", title="Force on a conductor", parts=[
        P(r"A wire of length 5.0 cm carrying 3.0 A is placed at right angles to a magnetic field of 0.20 T. Calculate the force on it.", 1, [r"0.030 N;"], d=1),
        P(r"State Fleming's left-hand rule.", 2, [r"First finger: field; second finger: current;", r"Thumb: force (motion); all at right angles;"], d=1),
        P(r"Define the tesla.", 2, [r"The magnetic flux density that produces a force of 1 N;", r"on a 1 m length of wire carrying 1 A perpendicular to the field;"], d=2),
    ]),
    Q("MAG-25", "magnetic-fields", title="Charges in magnetic fields", parts=[
        P(r"An electron moving at 3.0 × 10$^7$ m s$^{-1}$ enters a uniform magnetic field of 2.0 mT at right angles. Calculate the radius of its path.", 2, [r"$r=\frac{mv}{BQ}$;", r"= 0.085 m;"], d=2),
        P(r"Explain why the speed of the electron does not change.", 2, [r"The force is always perpendicular to the velocity;", r"So no work is done on the electron (kinetic energy constant);"], d=2),
        P(r"Calculate the frequency at which a proton orbits in a cyclotron with a field of 1.5 T.", 2, [r"$f=\frac{BQ}{2\pi m}$;", r"= 2.3 × 10$^7$ Hz;"], d=3),
    ]),
    Q("IND-24", "electromagnetic-induction", title="Faraday's law", parts=[
        P(r"A coil of 200 turns and area 4.0 × 10$^{-4}$ m$^2$ is in a field of 0.30 T normal to the coil. The field falls to zero in 0.050 s. Calculate the mean emf induced.", 2,
          [r"Change in flux linkage = 200 × 4.0 × 10$^{-4}$ × 0.30 = 0.024 Wb turns;", r"emf = 0.48 V;"], d=2),
        P(r"State Lenz's law.", 1, [r"The induced current (emf) is in a direction that opposes the change producing it;"], d=1),
        P(r"A metal rod 0.25 m long moves at 4.0 m s$^{-1}$ perpendicular to a field of 0.60 T. Calculate the emf across its ends.", 1, [r"$\varepsilon=BLv$ = 0.60 V;"], d=1),
    ]),
    Q("IND-25", "electromagnetic-induction", title="Alternating current and generators", parts=[
        P(r"A mains supply has a peak voltage of 325 V. Calculate the rms voltage.", 1, [r"230 V;"], d=1),
        P(r"A coil of 50 turns and area 0.010 m$^2$ rotates at 25 revolutions per second in a field of 0.40 T. Calculate the peak emf.", 2, [r"$\varepsilon_0=BAN\omega$ with $\omega$ = 157 rad s$^{-1}$;", r"= 31 V;"], d=2),
        P(r"Explain how an oscilloscope could be used to measure the frequency of an alternating pd.", 2, [r"Measure the number of divisions for one cycle and multiply by the time-base setting to get the period;", r"$f=\frac{1}{T}$;"], d=2),
    ]),
    Q("IND-26", "electromagnetic-induction", title="Transformers and the National Grid", parts=[
        P(r"A transformer steps 230 V down to 12 V. The primary has 1150 turns. Calculate the number of secondary turns.", 1, [r"60;"], d=1),
        P(r"Explain two causes of energy loss in a transformer and how each is reduced.", 4,
          [r"Eddy currents in the core heat it;", r"Reduced by a laminated core;", r"Resistance of the coils heats them;", r"Reduced by using low-resistance (thick copper) wire;"], d=2),
        P(r"Explain why electricity is transmitted at very high voltage.", 2, [r"For the same power, the current is smaller;", r"Power loss in cables = $I^2R$, so much less energy is wasted;"], d=1),
    ]),
    # ------------------------------------------------------------------ 3.8 nuclear physics
    Q("RAD-24", "radioactivity", title="Activity and decay constant", parts=[
        P(r"Cobalt-60 has a half-life of 5.27 years. Calculate its decay constant in s$^{-1}$. (1 year = 3.16 × 10$^7$ s)", 2, [r"$\lambda=\frac{\ln 2}{T_{1/2}}$;", r"= 4.2 × 10$^{-9}$ s$^{-1}$;"], d=2),
        P(r"Calculate the activity of 1.0 μg of cobalt-60.", 2, [r"Number of nuclei = $\frac{1.0 \times 10^{-9}}{60 \times 1.661 \times 10^{-27}}$ = 1.0 × 10$^{16}$;", r"$A=\lambda N$ = 4.2 × 10$^7$ Bq;"], d=3),
        P(r"Explain why it is not possible to predict when a particular nucleus will decay.", 1, [r"Decay is random / spontaneous: each nucleus has a constant probability of decay per unit time;"], d=1),
    ]),
    Q("RAD-25", "radioactivity", title="Radiocarbon dating", parts=[
        P(r"The activity of carbon-14 in an ancient wooden bowl is 0.30 of that in living wood. Carbon-14 has a half-life of 5730 years. Calculate the age of the bowl.", 3,
          [r"$\frac{A}{A_0}=e^{-\lambda t}$;", r"$t=\frac{\ln(1/0.30)}{\ln 2}$ × 5730;", r"= 1.0 × 10$^4$ years;"], d=3),
        P(r"State two reasons why radiocarbon dating can be unreliable for very old samples.", 2, [r"The activity is very low, close to background;", r"The proportion of carbon-14 in the atmosphere may not have been constant;"], d=2),
    ]),
    Q("RAD-26", "radioactivity", title="Inverse-square law for gamma", also=["practical"], parts=[
        P(r"A gamma source gives a count rate of 480 counts per minute at 0.10 m from a detector. The background count is 20 counts per minute. Predict the count rate at 0.20 m.", 3,
          [r"Corrected count = 460;", r"Inverse square: divide by 4 = 115;", r"Measured count = 115 + 20 = 135 counts per minute;"], d=3),
        P(r"Explain why the distance $d$ measured is often not the true distance to the source, and how this can be dealt with.", 2,
          [r"The source is inside its holder, so the true distance is $d+c$ (unknown $c$);", r"Plot $\frac{1}{\sqrt{C}}$ against $d$: the intercept gives $c$;"], d=4),
        P(r"State two safety precautions when handling radioactive sources.", 2, [r"Use long-handled tongs;", r"Store in a lead-lined box / minimise time of exposure / keep the source pointing away from people;"], d=1),
    ]),
    Q("NUC-24", "nuclear-instability", title="Nuclear radius", parts=[
        P(r"Calculate the radius of a gold-197 nucleus. Take $R_0$ = 1.05 fm.", 2, [r"$R=R_0A^{1/3}$;", r"= 6.1 × 10$^{-15}$ m;"], d=2),
        P(r"Show that the density of the gold nucleus is about 3 × 10$^{17}$ kg m$^{-3}$.", 2, [r"Mass = 197 × 1.661 × 10$^{-27}$ = 3.27 × 10$^{-25}$ kg;", r"Density = mass / $\frac{4}{3}\pi R^3$ = 3.4 × 10$^{17}$ kg m$^{-3}$;"], d=3),
        P(r"An alpha particle of energy 5.0 MeV is fired at a gold nucleus (Z = 79). Calculate its distance of closest approach.", 2, [r"$E_k=\frac{(2e)(79e)}{4\pi\varepsilon_0d}$;", r"$d$ = 4.5 × 10$^{-14}$ m;"], d=3),
    ]),
    Q("NUC-25", "nuclear-instability", title="Decay modes and the N–Z graph", parts=[
        P(r"Sketch the N–Z graph for stable nuclei and mark the regions where β$^-$, β$^+$ and α decay occur.", 3,
          [r"Stable line starting along N = Z and curving above it for large Z;", r"β$^-$ emitters above the line (neutron-rich), β$^+$ below it (proton-rich);", r"α emitters at the top end (Z > 82);"], d=2, draw=1),
        P(r"Explain why gamma radiation is often emitted after alpha or beta decay.", 2, [r"The daughter nucleus is left in an excited state;", r"It loses energy by emitting a gamma photon;"], d=2),
        P(r"State why technetium-99m is suitable for medical diagnosis.", 2, [r"Emits only gamma (not α or β), which passes out of the body;", r"Short half-life (6 hours) so low dose / easily prepared on site;"], d=2),
    ]),
    Q("MEN-24", "mass-energy", title="Binding energy of helium", parts=[
        P(r"Calculate the binding energy per nucleon of a helium-4 nucleus. Mass of proton = 1.00728 u, neutron = 1.00867 u, helium-4 nucleus = 4.00151 u.", 3,
          [r"Mass defect = 2(1.00728) + 2(1.00867) − 4.00151 = 0.03039 u;", r"Binding energy = 0.03039 × 931.5 = 28.3 MeV;", r"Per nucleon = 7.08 MeV;"], d=2),
        P(r"Sketch a graph of binding energy per nucleon against nucleon number and use it to explain why both fission and fusion release energy.", 4,
          [r"Rises steeply, peaks at about 8.8 MeV near A = 56 (iron), then falls slowly;", r"Fusion of light nuclei moves up the curve;", r"Fission of heavy nuclei also moves up the curve;",
           r"Products have greater binding energy per nucleon, so energy is released (mass decreases);"], d=3, draw=1),
    ]),
    Q("MEN-25", "mass-energy", title="Fission reactors", parts=[
        P(r"A nuclear power station has a thermal output of 1.0 GW. Each fission releases 200 MeV. Calculate the number of fissions per second.", 2, [r"200 MeV = 3.2 × 10$^{-11}$ J;", r"Fissions per second = 3.1 × 10$^{19}$;"], d=2),
        P(r"Calculate the mass of uranium-235 used per day.", 2, [r"Fissions per day = 2.7 × 10$^{24}$;", r"Mass = 2.7 × 10$^{24}$ × 235 × 1.661 × 10$^{-27}$ = 1.1 kg;"], d=3),
        P(r"Explain the roles of the moderator and the control rods.", 4,
          [r"Moderator slows neutrons down (by elastic collisions with light nuclei);", r"Slow (thermal) neutrons are more likely to cause fission of U-235;",
           r"Control rods absorb neutrons;", r"So that on average one neutron per fission causes another fission (steady chain reaction);"], d=2),
    ]),
    Q("MEN-26", "mass-energy", title="Fusion", parts=[
        P(r"Explain why fusion requires very high temperatures.", 2, [r"Nuclei are positively charged and repel each other;", r"They need very high kinetic energy to get close enough for the strong force to act;"], d=2),
        P(r"State one advantage of fusion over fission as an energy source.", 1, [r"Less long-lived radioactive waste / abundant fuel (deuterium from water) / no risk of runaway chain reaction;"], d=1),
        P(r"Explain why spent fuel rods are highly radioactive and how they are handled.", 3, [r"Fission products are neutron-rich so are β$^-$ emitters / have high activity;", r"Removed by remote handling and cooled in ponds;", r"Then vitrified and stored in sealed containers deep underground;"], d=2),
    ]),
]
