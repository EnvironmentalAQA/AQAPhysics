"""Paper 2: thermal physics (3.6.2); fields (3.7); nuclear physics (3.8).
G = 6.67 × 10⁻¹¹, M_Earth = 5.97 × 10²⁴ kg, R_Earth = 6.37 × 10⁶ m, k = 1.38 × 10⁻²³ J K⁻¹, R = 8.31 J mol⁻¹ K⁻¹, 1/4πε₀ = 8.99 × 10⁹."""
from gen.model import Q, P, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ thermal energy
    Q("THE-01", "thermal-energy", title="Heating and boiling water", parts=[
        P(r"A 2.0 kW kettle heats 1.2 kg of water from 15 °C to 100 °C. The specific heat capacity of water is 4200 J kg$^{-1}$ K$^{-1}$. Calculate the minimum time taken.", 3,
          [r"210 s (214 s);", r"Energy = $mc\Delta\theta$ = 4.3 × 10$^5$ J;", r"Time = energy / power;"], d=1, answer="210 s", unit="s"),
        P(r"The kettle is left on and 0.10 kg of water boils away. The specific latent heat of vaporisation is 2.26 × 10$^6$ J kg$^{-1}$. Calculate the time taken.", 2,
          [r"110 s (113 s);", r"Energy = $ml$ = 2.3 × 10$^5$ J;"], d=1, answer="110 s", unit="s"),
        P(r"Suggest why the actual time is longer than calculated.", 1, [r"Energy is lost to the surroundings / used to heat the kettle itself;"], d=1),
    ]),
    Q("THE-02", "thermal-energy", title="Mixing water", parts=[
        P(r"0.20 kg of water at 80 °C is mixed with 0.30 kg of water at 20 °C. Calculate the final temperature, assuming no energy is lost.", 3,
          [r"44 °C;", r"Energy lost by hot water = energy gained by cold water;", r"0.20 × (80 − $\theta$) = 0.30 × ($\theta$ − 20);"], d=2, answer="44 °C", unit="°C"),
        P(r"State what is meant by internal energy.", 1, [r"The sum of the random kinetic and potential energies of the molecules;"], d=1),
        P(r"Explain why the temperature of ice stays constant while it melts.", 2, [r"Energy supplied increases the potential energy of the molecules (breaking bonds);", r"Not their kinetic energy, so temperature is constant;"], d=2),
    ]),
    Q("THE-03", "thermal-energy", title="Method of mixtures", kind="prac", parts=[
        P(r"A 0.50 kg metal block at 100 °C is placed in 0.40 kg of water at 18 °C. The final temperature is 27 °C. Calculate the specific heat capacity of the metal.", 3,
          [r"410 J kg$^{-1}$ K$^{-1}$;", r"Energy gained by water = 0.40 × 4200 × 9 = 1.5 × 10$^4$ J;", r"Equated to 0.50 × $c$ × 73;"], d=2,
          answer=r"410 J kg$^{-1}$ K$^{-1}$", unit=r"J kg$^{-1}$ K$^{-1}$"),
        P(r"Suggest two reasons why the value obtained is likely to be too low, and how to reduce their effect.", 2,
          [r"Block cools while being transferred / energy lost to surroundings – transfer quickly, insulate / use a lid;", r"Energy absorbed by the container is ignored – include it or use a polystyrene cup;"], d=3),
    ]),
    # ------------------------------------------------------------------ ideal gases
    Q("GAS-01", "ideal-gases", title="A gas cylinder", parts=[
        P(r"A cylinder of volume 0.050 m$^3$ contains gas at 2.0 × 10$^5$ Pa and 300 K. Calculate the number of moles and the number of molecules.", 3,
          [r"$n$ = 4.0 mol;", r"Use of $pV=nRT$;", r"$N$ = 2.4 × 10$^{24}$;"], d=1),
        P(r"The gas is heated to 450 K at constant volume. Calculate the new pressure.", 1, [r"3.0 × 10$^5$ Pa;"], d=1),
        P(r"Calculate the mean kinetic energy of a molecule at 300 K.", 2, [r"6.2 × 10$^{-21}$ J;", r"Use of $\frac{3}{2}kT$;"], d=2, answer=r"6.2 × 10$^{-21}$ J", unit="J"),
    ]),
    Q("GAS-02", "ideal-gases", title="Kinetic theory", parts=[
        P(r"State three assumptions of the kinetic theory model of an ideal gas.", 3,
          [r"Molecules are in random motion;", r"Collisions are elastic;", r"Volume of molecules negligible compared with the container / no forces between molecules except in collisions / collision time negligible;"], d=1),
        P(r"Explain how the molecules of a gas exert a pressure on the walls of a container.", 3,
          [r"Molecules collide with the walls and rebound, changing momentum;", r"A force acts on each molecule (rate of change of momentum) so an equal and opposite force acts on the wall;",
           r"Many collisions per second over an area give a steady pressure (force / area);"], d=2),
    ]),
    Q("GAS-03", "ideal-gases", title="Required practical 8: Boyle's and Charles's laws", kind="prac", parts=[
        P(r"Describe how to investigate the relationship between pressure and volume of a fixed mass of air at constant temperature.", 3,
          [r"Air trapped in a sealed tube / syringe connected to a pressure gauge (or Bourdon gauge);", r"Change pressure with a pump / plunger and read volume from the scale;",
           r"Wait between readings for the temperature to return to room temperature;"], d=2),
        P(r"State the graph that should be plotted to show Boyle's law and its expected shape.", 1, [r"$p$ against $\frac{1}{V}$: a straight line through the origin;"], d=1),
        P(r"In a Charles's law experiment, explain how absolute zero can be estimated.", 2, [r"Plot volume against temperature in °C;", r"Extrapolate to zero volume: intercept on the temperature axis ≈ −273 °C;"], d=2),
    ]),
    Q("GAS-04", "ideal-gases", title="Molecular speeds and work done by a gas", parts=[
        P(r"Oxygen has a molar mass of 0.032 kg mol$^{-1}$. Calculate the root mean square speed of oxygen molecules at 290 K.", 3,
          [r"480 m s$^{-1}$ (475);", r"Mass of a molecule = $\frac{0.032}{6.02 \times 10^{23}}$ = 5.3 × 10$^{-26}$ kg;", r"$\frac{1}{2}mc_{rms}^2=\frac{3}{2}kT$;"], d=3,
          answer=r"480 m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"A gas expands at a constant pressure of 1.0 × 10$^5$ Pa from 2.0 litres to 2.5 litres. Calculate the work done by the gas.", 1, [r"50 J;"], d=2),
        P(r"Explain how Brownian motion provides evidence for the existence of molecules.", 2, [r"Smoke particles are seen moving randomly;", r"Caused by collisions with fast-moving, invisible air molecules;"], d=1),
    ]),
    # ------------------------------------------------------------------ gravitational fields
    Q("GRA-01", "gravitational-fields", title="Field strength, potential and escape", parts=[
        P(r"Show that the gravitational field strength at the Earth's surface is about 9.8 N kg$^{-1}$.", 1, [r"$g=\frac{GM}{R^2}$ = 9.81 N kg$^{-1}$;"], d=1),
        P(r"Calculate the gravitational field strength at a height of 400 km above the surface.", 2, [r"8.7 N kg$^{-1}$;", r"$r$ = 6.77 × 10$^6$ m;"], d=2, answer=r"8.7 N kg$^{-1}$", unit=r"N kg$^{-1}$"),
        P(r"Calculate the gravitational potential at the Earth's surface.", 1, [r"−6.3 × 10$^7$ J kg$^{-1}$;"], d=2),
        P(r"Calculate the escape velocity from the Earth's surface.", 2, [r"1.1 × 10$^4$ m s$^{-1}$;", r"$\frac{1}{2}v^2=\frac{GM}{R}$;"], d=3, answer=r"1.1 × 10$^4$ m s$^{-1}$", unit=r"m s$^{-1}$"),
    ]),
    Q("GRA-02", "gravitational-fields", title="Geostationary satellites", parts=[
        P(r"Show that the radius of a geostationary orbit is about 4.2 × 10$^7$ m.", 3,
          [r"$\frac{GMm}{r^2}=m\omega^2r$ (or $T^2=\frac{4\pi^2}{GM}r^3$);", r"$T$ = 24 h = 8.64 × 10$^4$ s;", r"$r$ = 4.22 × 10$^7$ m;"], d=3),
        P(r"State two features of a geostationary orbit.", 2, [r"Period 24 hours, orbiting in the same direction as the Earth rotates;", r"Above the equator;"], d=1),
        P(r"Calculate the minimum energy needed to move a 1000 kg satellite from the Earth's surface to this orbit (ignore its kinetic energy).", 2,
          [r"5.3 × 10$^{10}$ J;", r"$\Delta V$ = $-\frac{GM}{r}+\frac{GM}{R}$ = 5.3 × 10$^7$ J kg$^{-1}$;"], d=4, answer=r"5.3 × 10$^{10}$ J", unit="J"),
    ]),
    Q("GRA-03", "gravitational-fields", title="Between the Earth and the Moon", parts=[
        P(r"The Moon has mass 7.35 × 10$^{22}$ kg and is 3.84 × 10$^8$ m from the Earth. Calculate the gravitational force between them.", 2,
          [r"2.0 × 10$^{20}$ N;", r"Use of $F=\frac{GMm}{r^2}$;"], d=1, answer=r"2.0 × 10$^{20}$ N", unit="N"),
        P(r"Calculate the distance from the Earth of the point between the Earth and Moon where the resultant field strength is zero.", 3,
          [r"$\frac{GM_E}{x^2}=\frac{GM_M}{(d-x)^2}$;", r"$\frac{x}{d-x}=\sqrt{\frac{M_E}{M_M}}$ = 9.0;", r"$x$ = 3.5 × 10$^8$ m;"], d=4),
        P(r"State what is meant by an equipotential surface.", 1, [r"A surface on which the potential is the same everywhere (no work done moving along it);"], d=1),
    ]),
    # ------------------------------------------------------------------ electric fields
    Q("ELF-01", "electric-fields", title="Coulomb's law", parts=[
        P(r"Point charges of +4.0 nC and −6.0 nC are 3.0 cm apart. Calculate the force between them.", 2, [r"2.4 × 10$^{-4}$ N (attractive);", r"$F=\frac{Q_1Q_2}{4\pi\varepsilon_0r^2}$;"], d=1,
          answer=r"2.4 × 10$^{-4}$ N", unit="N"),
        P(r"Calculate the electric field strength midway between the charges.", 3,
          [r"Field from each: 1.6 × 10$^5$ and 2.4 × 10$^5$ N C$^{-1}$;", r"Both point towards the negative charge, so they add;", r"4.0 × 10$^5$ N C$^{-1}$;"], d=3),
    ]),
    Q("ELF-02", "electric-fields", title="An electron between parallel plates", parts=[
        P(r"Two parallel plates 2.0 cm apart have a pd of 500 V. Calculate the field strength and the force on an electron between them.", 2,
          [r"$E$ = 2.5 × 10$^4$ V m$^{-1}$;", r"$F$ = 4.0 × 10$^{-15}$ N;"], d=1),
        P(r"An electron enters the field at right angles at 3.0 × 10$^7$ m s$^{-1}$. The plates are 5.0 cm long. Calculate the vertical deflection as it leaves the plates.", 3,
          [r"6.1 mm;", r"Time in field = $\frac{0.050}{3.0 \times 10^7}$ = 1.7 × 10$^{-9}$ s;", r"$a=\frac{F}{m}$ = 4.4 × 10$^{15}$ m s$^{-2}$ and $s=\frac{1}{2}at^2$;"], d=4,
          answer="6.1 mm", unit="mm"),
        P(r"Describe the shape of its path between the plates.", 1, [r"Parabolic;"], d=2),
    ]),
    Q("ELF-03", "electric-fields", title="Electric potential", parts=[
        P(r"Calculate the potential 0.10 m from a point charge of +2.0 μC.", 1, [r"1.8 × 10$^5$ V;"], d=1),
        P(r"Calculate the work done moving a +1.0 nC charge from 0.20 m to 0.10 m from the point charge.", 2, [r"9.0 × 10$^{-5}$ J;", r"$\Delta V$ = 1.8 × 10$^5$ − 9.0 × 10$^4$ V;"], d=3,
          answer=r"9.0 × 10$^{-5}$ J", unit="J"),
        P(r"State one similarity and one difference between gravitational and electric fields.", 2,
          [r"Similarity: both inverse-square fields for point masses / charges;", r"Difference: gravitational forces are always attractive; electric forces can attract or repel;"], d=2),
    ]),
    # ------------------------------------------------------------------ capacitors
    Q("CAP-01", "capacitors", title="Discharging a capacitor", parts=[
        P(r"A 470 μF capacitor is charged to 12 V. Calculate the charge and the energy stored.", 2, [r"$Q$ = 5.6 × 10$^{-3}$ C;", r"$E$ = 0.034 J;"], d=1),
        P(r"It discharges through a 10 kΩ resistor. Calculate the charge remaining after 10 s.", 3,
          [r"6.7 × 10$^{-4}$ C;", r"Time constant = $RC$ = 4.7 s;", r"$Q=Q_0e^{-t/RC}$;"], d=3, answer=r"6.7 × 10$^{-4}$ C", unit="C"),
        P(r"Calculate the time for the charge to halve.", 1, [r"3.3 s (0.69 $RC$; accept 3.2);"], d=2),
    ]),
    Q("CAP-02", "capacitors", title="Required practical 9", kind="prac", parts=[
        P(r"A capacitor discharges through a 100 kΩ resistor. A graph of $\ln V$ against $t$ is a straight line with gradient −0.20 s$^{-1}$. Determine the capacitance.", 3,
          [r"50 μF;", r"$\ln V=\ln V_0-\frac{t}{RC}$, so gradient = $-\frac{1}{RC}$;", r"$C=\frac{1}{0.20 \times 1.0 \times 10^5}$;"], d=3, answer=r"5.0 × 10$^{-5}$ F", unit="F"),
        P(r"Explain why plotting $\ln V$ against $t$ is better than plotting $V$ against $t$.", 1, [r"Gives a straight line, so the time constant can be found from the gradient;"], d=2),
        P(r"Suggest why a data logger is useful when $RC$ is small.", 1, [r"The discharge is too fast to take readings by hand;"], d=1),
    ]),
    Q("CAP-03", "capacitors", title="Parallel-plate capacitors and dielectrics", parts=[
        P(r"Two plates of area 0.040 m$^2$ are separated by 0.50 mm of air. Calculate the capacitance.", 2, [r"7.1 × 10$^{-10}$ F;", r"$C=\frac{A\varepsilon_0}{d}$;"], d=2,
          answer=r"7.1 × 10$^{-10}$ F", unit="F"),
        P(r"A dielectric of relative permittivity 4.0 fills the gap. Explain why the capacitance increases.", 3,
          [r"Polar molecules in the dielectric align with the field;", r"They produce an opposing field, reducing the overall field / pd for the same charge;",
           r"So more charge is stored per volt (capacitance 4 times larger);"], d=3),
    ]),
    # ------------------------------------------------------------------ magnetic fields
    Q("MAG-01", "magnetic-fields", title="Force on a current", parts=[
        P(r"A wire of length 0.15 m carrying 3.0 A is at right angles to a field of flux density 0.20 T. Calculate the force on it.", 1, [r"0.090 N;"], d=1),
        P(r"State the rule used to find the direction of the force.", 1, [r"Fleming's left-hand rule;"], d=1),
        P(r"Describe how a top pan balance can be used to investigate how this force depends on the current.", 3,
          [r"Magnets on the balance with the wire fixed between the poles, at right angles to the field;", r"Zero the balance with no current, then record the reading for several currents;",
           r"Force = change in mass reading × $g$; plot force against current (straight line through origin);"], d=3),
    ]),
    Q("MAG-02", "magnetic-fields", title="A proton in a magnetic field", parts=[
        P(r"A proton moves at 2.0 × 10$^6$ m s$^{-1}$ at right angles to a field of 0.50 T. Calculate the radius of its path.", 2,
          [r"0.042 m;", r"$BQv=\frac{mv^2}{r}$, so $r=\frac{mv}{BQ}$;"], d=2, answer="0.042 m", unit="m"),
        P(r"Explain why the proton's speed is constant.", 2, [r"The force is always perpendicular to the velocity;", r"So no work is done on the proton / no change in kinetic energy;"], d=2),
        P(r"Calculate the frequency of the proton's orbit, as used in a cyclotron.", 2, [r"7.6 × 10$^6$ Hz;", r"$f=\frac{BQ}{2\pi m}$;"], d=3, answer=r"7.6 × 10$^6$ Hz", unit="Hz"),
    ]),
    # ------------------------------------------------------------------ induction and transformers
    Q("IND-01", "electromagnetic-induction", title="Transformers", parts=[
        P(r"A transformer steps 240 V down to 12 V. The primary coil has 2000 turns. Calculate the number of turns on the secondary.", 1, [r"100;"], d=1),
        P(r"The transformer is 90% efficient and the secondary current is 2.0 A. Calculate the primary current.", 2, [r"0.11 A;", r"Input power = $\frac{24}{0.90}$ = 26.7 W;"], d=2,
          answer="0.11 A", unit="A"),
        P(r"Explain why electricity is transmitted at a high voltage.", 2, [r"For the same power, the current is smaller;", r"So less energy is lost as heat in the cables ($I^2R$);"], d=1),
        P(r"Explain why transformer cores are laminated.", 2, [r"Changing flux induces eddy currents in the core;", r"Laminations (insulated layers) reduce eddy currents and so energy losses;"], d=2),
    ]),
    Q("IND-02", "electromagnetic-induction", title="Faraday's law", parts=[
        P(r"A 200-turn coil of area 4.0 × 10$^{-4}$ m$^2$ is at right angles to a field of 0.30 T. It is pulled out of the field in 0.050 s. Calculate the average induced emf.", 3,
          [r"0.48 V;", r"Change of flux linkage = 200 × 0.30 × 4.0 × 10$^{-4}$ = 0.024 Wb turns;", r"emf = $\frac{\Delta(N\Phi)}{\Delta t}$;"], d=2, answer="0.48 V", unit="V"),
        P(r"State Lenz's law.", 1, [r"The induced current (emf) is in a direction to oppose the change that produces it;"], d=1),
        P(r"Explain why work must be done to pull the coil out of the field.", 1, [r"The induced current produces a force opposing the motion (energy is conserved);"], d=3),
    ]),
    Q("IND-03", "electromagnetic-induction", title="Generators and search coils", parts=[
        P(r"A 50-turn coil of area 0.010 m$^2$ rotates at 50 Hz in a field of 0.20 T. Calculate the peak emf and the rms emf.", 3,
          [r"Peak emf = $BAN\omega$;", r"= 31 V;", r"rms = 22 V;"], d=2),
        P(r"A search coil connected to an oscilloscope is placed near a coil carrying alternating current. Describe how the induced emf varies as the angle between the plane of the search coil and the field changes.", 2,
          [r"Emf is maximum when the field is perpendicular to the plane of the coil (normal parallel to field);", r"Zero when the field is parallel to the plane – varies with the cosine of the angle between the field and the normal to the coil (the sine of the angle between the field and its plane);"], d=3),
    ]),
    # ------------------------------------------------------------------ radioactivity
    Q("RAD-01", "radioactivity", title="Half-life and activity", parts=[
        P(r"A sample has an activity of 800 Bq and a half-life of 6.0 hours. Calculate the decay constant in s$^{-1}$.", 2, [r"3.2 × 10$^{-5}$ s$^{-1}$;", r"$\lambda=\frac{\ln 2}{T_{1/2}}$ with $T$ in seconds;"], d=1,
          answer=r"3.2 × 10$^{-5}$ s$^{-1}$", unit=r"s$^{-1}$"),
        P(r"State the activity after 24 hours.", 1, [r"50 Bq;"], d=1),
        P(r"Calculate the number of undecayed nuclei at the start.", 1, [r"2.5 × 10$^7$;"], d=2),
        P(r"Explain why the background count must be measured and subtracted.", 1, [r"Counts include radiation from other sources, which would make the measured activity too high;"], d=1),
    ]),
    Q("RAD-02", "radioactivity", title="Properties of radiation", parts=[
        P(r"Compare the penetration and ionising ability of α, β and γ radiation.", 3,
          [r"α: most ionising, stopped by paper / a few cm of air;", r"β: moderately ionising, stopped by a few mm of aluminium;", r"γ: least ionising, reduced by several cm of lead;"], d=1),
        P(r"Explain why an α source is used in a smoke alarm.", 2, [r"α particles ionise the air, so a current flows;", r"Smoke absorbs the α particles, reducing the current and triggering the alarm (α has short range so is safe);"], d=2),
        P(r"The count rate from a γ source is 400 counts per minute at 0.10 m (background removed). Predict the count rate at 0.20 m.", 1, [r"100 counts per minute;"], d=2),
    ]),
    Q("RAD-03", "radioactivity", title="Rutherford scattering and dating", parts=[
        P(r"Describe the results of the Rutherford alpha-scattering experiment and what they showed about the atom.", 4,
          [r"Most α particles passed straight through: atom is mostly empty space;", r"Some were deflected through small angles: nucleus is positive;",
           r"Very few were deflected by more than 90°: nucleus is very small;", r"and contains most of the mass;"], d=2),
        P(r"A sample of wood has a carbon-14 activity 25% of that of living wood. The half-life of carbon-14 is 5730 years. Determine its age.", 2,
          [r"Two half-lives;", r"11 000 years (11 460);"], d=2),
    ]),
    Q("RAD-04", "radioactivity", title="Required practical 12: inverse-square law", kind="prac", parts=[
        P(r"Describe how to verify the inverse-square law for γ radiation.", 3,
          [r"Measure background count rate first;", r"Measure count rate at a range of distances $d$ from the source with a GM tube, using long counting times;", r"Correct for background and plot a suitable graph, e.g. $\frac{1}{\sqrt{C}}$ against $d$;"], d=3),
        P(r"Explain why a graph of $\frac{1}{\sqrt{C}}$ against $d$ is useful.", 2,
          [r"It should be a straight line if $C \propto \frac{1}{(d+e)^2}$;", r"The intercept gives the unknown offset $e$ (source inside its holder);"], d=4),
        P(r"State one safety precaution.", 1, [r"Handle the source with tongs / keep it at arm's length / return it to its lead box;"], d=1),
    ]),
    # ------------------------------------------------------------------ nuclear instability and radius
    Q("NUC-01", "nuclear-instability", title="Nuclear radius and density", parts=[
        P(r"Calculate the radius of a gold-197 nucleus, given $R=R_0A^{1/3}$ with $R_0$ = 1.2 fm.", 1, [r"7.0 × 10$^{-15}$ m;"], d=1),
        P(r"Calculate the density of the gold nucleus.", 3,
          [r"2.3 × 10$^{17}$ kg m$^{-3}$;", r"Mass = 197 × 1.66 × 10$^{-27}$ kg;", r"Volume = $\frac{4}{3}\pi R^3$;"], d=3, answer=r"2.3 × 10$^{17}$ kg m$^{-3}$", unit=r"kg m$^{-3}$"),
        P(r"An α particle of kinetic energy 5.0 MeV approaches a gold nucleus ($Z$ = 79) head-on. Calculate its distance of closest approach.", 2,
          [r"4.5 × 10$^{-14}$ m;", r"$E_k=\frac{Q_1Q_2}{4\pi\varepsilon_0 r}$ with $E_k$ in J;"], d=3, answer=r"4.5 × 10$^{-14}$ m", unit="m"),
    ]),
    Q("NUC-02", "nuclear-instability", title="Stable and unstable nuclei", parts=[
        P(r"Describe a graph of neutron number $N$ against proton number $Z$ for stable nuclei, and state which decay is likely for nuclei above and below the line.", 3,
          [r"Stable nuclei follow a band with $N$ = $Z$ for light nuclei, curving to $N$ > $Z$ for heavier nuclei;", r"Above the line (neutron-rich): β$^-$ decay;",
           r"Below the line (proton-rich): β$^+$ decay / electron capture; heavy nuclei: α decay;"], d=2),
        P(r"Explain why a nucleus may emit a γ photon after α or β decay.", 2, [r"The daughter nucleus is left in an excited state;", r"It loses energy by emitting a γ photon;"], d=2),
    ]),
    # ------------------------------------------------------------------ mass and energy
    Q("MEN-01", "mass-energy", title="Binding energy of helium-4", parts=[
        P(r"Masses: proton 1.00728 u, neutron 1.00867 u, helium-4 nucleus 4.00151 u. Calculate the binding energy per nucleon of helium-4 in MeV (1 u = 931.5 MeV).", 3,
          [r"7.1 MeV per nucleon;", r"Mass defect = 0.0304 u;", r"Binding energy = 28.3 MeV, divided by 4;"], d=2, answer="7.1 MeV", unit="MeV"),
        P(r"Use the binding energy per nucleon curve to explain why fusion of light nuclei releases energy.", 2,
          [r"Product nuclei have a higher binding energy per nucleon;", r"So the total binding energy increases and the difference is released (mass decreases);"], d=3),
    ]),
    Q("MEN-02", "mass-energy", title="A thermal nuclear reactor", parts=[
        P(r"Explain the roles of the moderator, the control rods and the coolant in a thermal reactor.", 3,
          [r"Moderator slows neutrons (by elastic collisions) to thermal speeds so they can cause fission;", r"Control rods absorb neutrons to control the rate of fission;",
           r"Coolant removes thermal energy from the core to the heat exchanger;"], d=2),
        P(r"State what is meant by critical mass.", 1, [r"The minimum mass of fuel for a chain reaction to be self-sustaining;"], d=1),
        P(r"Each fission releases 200 MeV. Calculate the number of fissions per second in a reactor producing 1.0 GW of thermal power.", 2,
          [r"3.1 × 10$^{19}$ s$^{-1}$;", r"200 MeV = 3.2 × 10$^{-11}$ J;"], d=2, answer=r"3.1 × 10$^{19}$", unit=r"s$^{-1}$"),
    ]),
    Q("MEN-03", "mass-energy", title="Mass and energy in the Sun", parts=[
        P(r"The Sun radiates 3.8 × 10$^{26}$ W. Calculate the mass it loses each second.", 2, [r"4.2 × 10$^9$ kg;", r"$m=\frac{E}{c^2}$;"], d=2, answer=r"4.2 × 10$^9$ kg", unit="kg"),
        P(r"Explain why fusion needs a very high temperature and density.", 2,
          [r"High temperature: nuclei need enough kinetic energy to overcome electrostatic repulsion;", r"High density: so collisions are frequent enough;"], d=2),
        P(r"Define the binding energy of a nucleus.", 1, [r"The energy needed to separate a nucleus completely into its individual nucleons;"], d=1),
    ]),
]
