"""More practice questions (added 2026-12-09): synoptic questions and six-mark extended responses across 3.1-3.8.
Numbers computed in Python with data-booklet constants."""
from gen.model import Q, P, T, C

QUESTIONS = [
    Q("SYN-01", "photoelectric", title="Solar cells", also=["work-energy"], parts=[
        P(r"Solar radiation of intensity 1.0 kW m$^{-2}$ falls on a panel of area 1.6 m$^2$ with an efficiency of 20%. Calculate the electrical power output.", 1, [r"320 W;"], d=1),
        P(r"Explain, in terms of photons, why solar cells do not respond to infrared radiation below a certain frequency.", 2, [r"Each photon gives its energy to one electron;", r"Below a threshold frequency the photon energy is less than that needed to free an electron;"], d=3),
        P(r"Discuss the factors that affect the energy produced by a solar panel during a day.", 6,
          [r"Intensity of sunlight varies with time of day / cloud cover / season;", r"Angle of the panel to the Sun's rays (maximum when perpendicular);", r"Area of the panel;",
           r"Efficiency of the cells (depends on material and temperature – hotter cells less efficient);", r"Dust or shading on the panel reduces input;", r"Energy = average power × time of exposure;"], d=3, ext=True),
    ]),
    Q("SYN-02", "energy-levels", title="Line spectra", also=["interference"], parts=[
        P(r"Describe how a diffraction grating and a discharge tube can be used to show that atoms have discrete energy levels.", 6,
          [r"Gas in a discharge tube is excited by a high voltage and emits light;", r"Light passes through a diffraction grating (spectrometer) and is viewed at angles;",
           r"A line spectrum is seen: only certain discrete wavelengths;", r"Each line corresponds to a photon of energy $hf=\frac{hc}{\lambda}$;",
           r"Photons are emitted when electrons fall between levels, $\Delta E=hf$;", r"Discrete lines mean discrete energy differences, so the levels are discrete;"], d=3, ext=True),
        P(r"An X-ray photon has an energy of 30 keV. Calculate its momentum.", 2, [r"$p=\frac{E}{c}$;", r"= 1.6 × 10$^{-23}$ kg m s$^{-1}$;"], d=3),
    ]),
    Q("SYN-03", "newtons-laws", title="Collisions on ice", also=["work-energy"], parts=[
        P(r"A 60 kg skater moving at 4.0 m s$^{-1}$ collides with an 80 kg skater moving at 2.5 m s$^{-1}$ in the opposite direction. They hold on to each other. Calculate their velocity afterwards.", 3,
          [r"Momentum: 60 × 4.0 − 80 × 2.5 = 40 kg m s$^{-1}$;", r"Total mass 140 kg;", r"$v$ = 0.29 m s$^{-1}$ in the original direction of the 60 kg skater;"], d=2),
        P(r"Rockets expel gas at 1500 m s$^{-1}$ at a rate of 2.0 kg s$^{-1}$. Calculate the thrust.", 2, [r"Force = rate of change of momentum = 2.0 × 1500;", r"= 3.0 × 10$^3$ N;"], d=2),
        P(r"State Newton's second law in terms of momentum.", 1, [r"The resultant force is proportional to (equal to) the rate of change of momentum;"], d=1),
    ]),
    Q("SYN-04", "work-energy", title="Pendulum energy", also=["shm"], parts=[
        P(r"A pendulum of length 0.80 m is released from 25° to the vertical. Calculate its speed at the lowest point.", 3, [r"Height fallen = 0.80(1 − cos 25°) = 0.075 m;", r"$v=\sqrt{2gh}$;", r"= 1.2 m s$^{-1}$;"], d=2),
        P(r"Explain why the motion is only approximately simple harmonic.", 2, [r"The restoring force is proportional to $\sin\theta$, not $\theta$;", r"$\sin\theta\approx\theta$ only for small angles (below about 10°);"], d=3),
    ]),
    Q("SYN-05", "work-energy", title="Cable car", parts=[
        P(r"A 4.0 kW motor pulls a 900 kg cable car up a slope at 12° to the horizontal at constant speed. Calculate the maximum speed, ignoring friction.", 3,
          [r"Force needed = $mg\sin 12°$ = 1.84 × 10$^3$ N;", r"$P=Fv$;", r"$v$ = 2.2 m s$^{-1}$;"], d=3),
        P(r"Explain why the actual speed is lower.", 1, [r"Some power is used to overcome friction / air resistance / losses in the motor;"], d=1),
    ]),
    Q("SYN-06", "current-resistance", title="Designing a heater", parts=[
        P(r"A 1.0 kW heater runs on 230 V. Calculate the resistance of the element.", 1, [r"53 Ω;"], d=1),
        P(r"The element is nichrome wire of cross-sectional area 1.0 × 10$^{-7}$ m$^2$ (resistivity 1.1 × 10$^{-6}$ Ω m). Calculate the length needed.", 2, [r"$L=\frac{RA}{\rho}$;", r"= 4.8 m;"], d=2),
        P(r"Explain why the element is coiled and why the current at switch-on is higher than in normal use.", 2, [r"Coiling fits a long wire in a small space;", r"The cold wire has lower resistance, so the initial current is larger;"], d=2),
    ]),
    Q("SYN-07", "electric-fields", title="Electron gun", also=["particles"], parts=[
        P(r"Electrons are accelerated from rest through 2.0 kV. Calculate their final speed.", 2, [r"$eV=\frac{1}{2}mv^2$;", r"$v$ = 2.7 × 10$^7$ m s$^{-1}$;"], d=2),
        P(r"A velocity selector uses crossed electric and magnetic fields. With $E$ = 2.0 × 10$^4$ V m$^{-1}$ and $B$ = 0.10 T, calculate the speed of the undeflected particles.", 2, [r"$eE=Bev$;", r"$v=\frac{E}{B}$ = 2.0 × 10$^5$ m s$^{-1}$;"], d=3),
        P(r"Explain why the undeflected speed does not depend on the charge or mass of the particle.", 1, [r"Both forces are proportional to $Q$, so $Q$ cancels; mass does not appear in the balance of forces;"], d=3),
    ]),
    Q("SYN-08", "gravitational-fields", title="Kepler's third law", parts=[
        P(r"Show that, for a circular orbit, $T^2 \propto r^3$.", 3, [r"Gravitational force provides centripetal force: $\frac{GMm}{r^2}=\frac{mv^2}{r}$;", r"$v=\frac{2\pi r}{T}$;", r"$T^2=\frac{4\pi^2}{GM}r^3$;"], d=3),
        P(r"Jupiter orbits the Sun at 7.78 × 10$^{11}$ m; the Earth at 1.50 × 10$^{11}$ m. Calculate Jupiter's orbital period in years.", 2, [r"$T_J=\left(\frac{7.78}{1.50}\right)^{3/2}$ × 1 year;", r"= 11.8 years;"], d=2),
    ]),
    Q("SYN-09", "capacitors", title="Defibrillator", parts=[
        P(r"A defibrillator capacitor of 32 μF is charged to 5.0 kV. Calculate the energy stored.", 1, [r"400 J;"], d=1),
        P(r"The capacitor discharges through the patient (resistance 50 Ω). Calculate the time constant and the time for 90% of the charge to flow.", 3, [r"$RC$ = 1.6 × 10$^{-3}$ s;", r"10% remains: $0.10=e^{-t/RC}$;", r"$t$ = 3.7 × 10$^{-3}$ s;"], d=4),
        P(r"Explain why the pd falls more quickly at the start of the discharge.", 2, [r"The current is greatest when the pd is greatest;", r"So charge leaves fastest at the start ($\frac{dQ}{dt}\propto Q$);"], d=3),
    ]),
    Q("SYN-10", "electromagnetic-induction", title="Power transmission losses", parts=[
        P(r"A power station sends 500 MW along cables of total resistance 5.0 Ω. Calculate the power lost if it is transmitted at 400 kV.", 2, [r"$I=\frac{P}{V}$ = 1250 A;", r"Loss = $I^2R$ = 7.8 × 10$^6$ W;"], d=2),
        P(r"Calculate the fraction of the power lost and comment on what would happen at 25 kV.", 2, [r"Fraction = 1.6%;", r"At 25 kV the current is 20 000 A and the loss ($2 \times 10^9$ W) would exceed the power sent;"], d=3),
    ]),
    Q("SYN-11", "materials", title="Bungee jumping", also=["work-energy"], parts=[
        P(r"Discuss the energy changes during a bungee jump, from the jumper leaving the platform to the lowest point, and explain why the jumper eventually comes to rest.", 6,
          [r"Free fall: gravitational potential energy to kinetic energy;", r"Once the cord is taut, GPE and KE convert to elastic strain energy;", r"Speed is maximum where tension equals weight (not when the cord becomes taut);",
           r"At the lowest point KE is zero and elastic energy is maximum;", r"Energy is dissipated by air resistance and in the cord (hysteresis, heating);", r"So each bounce is smaller until the jumper hangs at rest in equilibrium (oscillations damped);"], d=3, ext=True),
    ]),
    Q("SYN-12", "ideal-gases", title="Kinetic theory and pressure", parts=[
        P(r"Explain, using kinetic theory, why the pressure of a gas in a sealed container increases when the gas is heated.", 6,
          [r"Molecules move randomly and collide with the container walls;", r"Each collision involves a change in momentum, so a force on the wall;", r"Heating increases the mean kinetic energy (speed) of the molecules;",
           r"Molecules hit the walls more often;", r"and with a greater change of momentum per collision;", r"Greater force per unit area, so greater pressure (volume constant);"], d=2, ext=True),
    ]),
    Q("SYN-13", "radioactivity", title="Choosing a radioisotope", parts=[
        P(r"A factory uses a radioactive source to monitor the thickness of aluminium sheet. Discuss the choice of source, considering the type of radiation and the half-life.", 6,
          [r"Beta radiation is suitable;", r"Alpha would be completely absorbed by the sheet;", r"Gamma would pass through almost unaffected, so small thickness changes would not be detected;",
           r"Beta count rate changes measurably with small changes in thickness;", r"Half-life should be long (years);", r"So the count rate does not fall noticeably during use and the source need not be replaced often;"], d=3, ext=True),
    ]),
    Q("SYN-14", "progressive-waves", title="Seismic waves", parts=[
        P(r"P-waves travel at 8.0 km s$^{-1}$ and S-waves at 4.5 km s$^{-1}$. A seismometer records the S-waves 120 s after the P-waves. Calculate the distance to the earthquake.", 3,
          [r"$\frac{d}{4.5}-\frac{d}{8.0}=120$;", r"$d\left(0.2222-0.125\right)=120$;", r"$d$ = 1.2 × 10$^3$ km;"], d=4),
        P(r"Explain why only P-waves are detected on the opposite side of the Earth.", 2, [r"S-waves are transverse and cannot travel through liquid;", r"The outer core is liquid, so it blocks the S-waves;"], d=2),
    ]),
    Q("SYN-15", "particle-interactions", title="Particle detectors and cosmic rays", parts=[
        P(r"A cosmic ray collision produces a K$^-$ meson, which decays to $\mu^- + \bar{\nu}_\mu$. Show that charge, baryon number and lepton number are conserved.", 3,
          [r"Charge: −1 → −1 + 0;", r"Baryon number: 0 → 0 + 0;", r"Muon lepton number: 0 → +1 + (−1) = 0;"], d=2),
        P(r"Explain why this decay must be a weak interaction.", 2, [r"Strangeness changes from −1 to 0;", r"Strangeness is only allowed to change in weak interactions / leptons involved;"], d=2),
        P(r"State the quark structure of the K$^-$.", 1, [r"s$\bar{\mathrm{u}}$;"], d=1),
    ]),
    Q("SYN-16", "magnetic-fields", title="The mass spectrometer", parts=[
        P(r"Explain how a mass spectrometer separates ions of different mass.", 6,
          [r"Atoms are ionised and accelerated by an electric field;", r"A velocity selector (crossed E and B fields) lets through only ions with $v=\frac{E}{B}$;",
           r"Ions then enter a uniform magnetic field at right angles and move in circles;", r"The magnetic force provides the centripetal force: $r=\frac{mv}{BQ}$;",
           r"For the same speed and charge, $r \propto m$;", r"Ions of different mass hit the detector at different positions;"], d=4, ext=True),
    ]),
    Q("SYN-17", "thermal-energy", title="Cooling and evaporation", parts=[
        P(r"A 0.25 kg drink at 30 °C is cooled by adding ice at 0 °C. Calculate the mass of ice needed to cool the drink to 10 °C. Specific heat capacity of drink = 4200 J kg$^{-1}$ K$^{-1}$; specific latent heat of fusion = 3.34 × 10$^5$ J kg$^{-1}$.", 3,
          [r"Energy lost by drink = 0.25 × 4200 × 20 = 2.1 × 10$^4$ J;", r"Energy gained by ice = $m$(3.34 × 10$^5$ + 4200 × 10) = $m$ × 3.76 × 10$^5$;", r"$m$ = 0.056 kg;"], d=3),
        P(r"Explain why sweating cools the body.", 2, [r"The fastest-moving molecules escape from the liquid as it evaporates;", r"The mean kinetic energy (temperature) of those remaining falls; energy for evaporation (latent heat) comes from the skin;"], d=2),
    ]),
    Q("SYN-18", "circular-motion", title="Banked tracks", also=["vectors-moments"], parts=[
        P(r"A car travels round a banked track with no friction needed. Show that $\tan\theta=\frac{v^2}{rg}$, where $\theta$ is the angle of banking.", 3,
          [r"Vertical: $R\cos\theta=mg$;", r"Horizontal: $R\sin\theta=\frac{mv^2}{r}$;", r"Dividing gives $\tan\theta=\frac{v^2}{rg}$;"], d=4),
        P(r"Calculate the banking angle for a speed of 25 m s$^{-1}$ on a curve of radius 150 m.", 1, [r"23°;"], d=2),
    ]),
    Q("SYN-19", "stationary-waves", title="Musical instruments", parts=[
        P(r"Explain how a guitar string produces notes of different pitch when the player presses it against different frets, and why plucking it harder makes the note louder but not higher.", 6,
          [r"Plucking sets up a stationary wave with nodes at the fixed ends;", r"First harmonic: $\lambda=2l$ and $f=\frac{v}{2l}$;", r"Pressing at a fret shortens the vibrating length;",
           r"Shorter length gives shorter wavelength and so higher frequency (wave speed unchanged, set by tension and $\mu$);", r"Plucking harder increases the amplitude, so more energy and a louder sound;",
           r"Frequency depends on $l$, $T$ and $\mu$, not amplitude, so pitch is unchanged;"], d=3, ext=True),
    ]),
    Q("SYN-20", "refraction", title="Measuring refractive index", also=["practical"], parts=[
        P(r"Describe how to measure the refractive index of a glass block using a ray box. Include how you would use a graph to obtain a value.", 6,
          [r"Place the block on paper and draw round it; draw a normal at the point of incidence;", r"Shine a narrow ray at a measured angle of incidence $i$ (protractor);",
           r"Mark the emergent ray with crosses, remove the block and join to find the refracted ray;", r"Measure the angle of refraction $r$;",
           r"Repeat for a range of angles (e.g. 10° to 70°);", r"Plot $\sin i$ against $\sin r$: gradient = refractive index;"], d=2, ext=True),
    ]),
    Q("SYN-21", "uncertainty", title="Evaluating an experiment", also=["practical"], parts=[
        P(r"Two students measure $g$. Student A obtains (9.6 ± 0.1) m s$^{-2}$ and student B (9.9 ± 0.5) m s$^{-2}$. Compare the accuracy and precision of their results. Take $g$ = 9.81 m s$^{-2}$.", 3,
          [r"A is more precise (smaller uncertainty);", r"B is more accurate (closer to 9.81) / B's range includes the accepted value;", r"A's range (9.5–9.7) does not include 9.81, suggesting a systematic error;"], d=3),
        P(r"Calculate the percentage difference between student A's value and the accepted value.", 1, [r"2.1%;"], d=1),
    ]),
    Q("SYN-22", "mass-energy", title="Energy from the Sun", also=["stars"], parts=[
        P(r"The Sun radiates 3.9 × 10$^{26}$ W. Calculate the mass it loses each second.", 2, [r"$\Delta m=\frac{E}{c^2}$;", r"= 4.3 × 10$^9$ kg;"], d=2),
        P(r"State the process that produces the Sun's energy and explain why it needs a very high core temperature and density.", 3,
          [r"Nuclear fusion of hydrogen into helium;", r"High temperature gives nuclei enough kinetic energy to overcome electrostatic repulsion;", r"High density makes collisions frequent enough;"], d=2),
    ]),
]
