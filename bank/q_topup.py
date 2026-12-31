"""Top-up practice questions (added 2026-12-10) for every topic with six or fewer questions.
Numbers computed in Python with data-booklet constants."""
from gen.model import Q, P, T, C

QUESTIONS = [
    # ================================================================ 3.1 measurements
    Q("UNI-06", "units", title="Homogeneity and the kilowatt-hour", parts=[
        P(r"Show that the equation $v=\sqrt{\frac{T}{\mu}}$ for a wave on a string is homogeneous, where $T$ is tension and $\mu$ is mass per unit length.", 2,
          [r"$\frac{T}{\mu}$ has units kg m s$^{-2}$ ÷ kg m$^{-1}$ = m$^2$ s$^{-2}$;", r"Square root gives m s$^{-1}$, the unit of $v$;"], d=2),
        P(r"Convert 1 kW h into joules.", 1, [r"3.6 × 10$^6$ J;"], d=1),
        P(r"Estimate the energy, in J, used by a 2 kW kettle that boils water for 3 minutes each day for a year. Give your answer to an appropriate number of significant figures.", 2,
          [r"2000 × 180 × 365;", r"≈ 1 × 10$^8$ J (1.3 × 10$^8$ J);"], d=2),
    ]),
    # ================================================================ 3.2 particles and radiation
    Q("PAR-07", "particles", title="Specific charge and nuclide notation", parts=[
        P(r"State what is meant by the specific charge of a particle.", 1, [r"Charge divided by mass / charge-to-mass ratio;"], d=1),
        P(r"Calculate the specific charge of an alpha particle. Mass of alpha particle = 6.64 × 10$^{-27}$ kg.", 2, [r"$\frac{2 \times 1.60\times10^{-19}}{6.64\times10^{-27}}$;", r"= 4.8 × 10$^7$ C kg$^{-1}$;"], d=2),
        P(r"An isotope of oxygen is $^{18}_{8}$O. State the number of neutrons and the specific charge of its nucleus relative to that of $^{16}_{8}$O.", 2,
          [r"10 neutrons;", r"Specific charge is smaller / 16/18 (= 0.89) of that of $^{16}$O since same charge, larger mass;"], d=3),
    ]),
    Q("WPD-01", "wave-particle", title="Electron diffraction and de Broglie", parts=[
        P(r"Electrons are accelerated through a potential difference of 3000 V. Calculate their de Broglie wavelength.", 3,
          [r"$p=\sqrt{2meV}$;", r"$\lambda=\frac{h}{p}$;", r"= 2.2 × 10$^{-11}$ m;"], d=3),
        P(r"Explain why electron diffraction is observed when these electrons pass through a thin film of graphite.", 2,
          [r"Wavelength is similar to the spacing between atoms (≈ 10$^{-10}$ m);", r"So electrons diffract, showing wave behaviour;"], d=2),
        P(r"State and explain what happens to the diffraction rings when the accelerating voltage is increased.", 2,
          [r"Rings become smaller / closer together;", r"Higher momentum so shorter wavelength so less diffraction;"], d=2),
    ]),
    # ================================================================ 3.3 waves
    Q("WAV-06", "progressive-waves", title="Phase difference and wave speed", parts=[
        P(r"A sound wave has frequency 250 Hz and wavelength 1.36 m. Calculate its speed.", 1, [r"340 m s$^{-1}$;"], d=1),
        P(r"Calculate the phase difference, in degrees, between two points 0.34 m apart along the direction of travel.", 2, [r"0.34 / 1.36 = 0.25 of a wavelength;", r"90°;"], d=2),
        P(r"Explain why sound waves cannot be polarised but light waves can.", 2, [r"Sound is longitudinal (oscillations parallel to direction of travel);", r"Only transverse waves can be polarised;"], d=1),
    ]),
    Q("STW-06", "stationary-waves", title="A guitar string", parts=[
        P(r"A guitar string of vibrating length 0.65 m has a fundamental frequency of 196 Hz. Calculate the speed of waves on the string.", 2, [r"$\lambda$ = 2 × 0.65 = 1.30 m;", r"$v$ = 255 m s$^{-1}$;"], d=2),
        P(r"The string has mass per unit length 4.0 × 10$^{-4}$ kg m$^{-1}$. Calculate the tension.", 2, [r"$T=\mu v^2$;", r"= 26 N;"], d=2),
        P(r"Explain how a stationary wave forms on the string.", 3,
          [r"Wave reflected at the fixed end;", r"Two waves of same frequency travelling in opposite directions superpose;", r"Nodes where they always cancel, antinodes where maximum amplitude;"], d=2),
        P(r"State the frequency of the third harmonic.", 1, [r"588 Hz;"], d=1),
    ]),
    Q("INT-07", "interference", title="Diffraction grating orders", parts=[
        P(r"Light of wavelength 589 nm is incident normally on a grating with 300 lines per mm. Calculate the angle of the second-order maximum.", 3,
          [r"$d$ = 1/300 000 = 3.33 × 10$^{-6}$ m;", r"$\sin\theta = \frac{2\lambda}{d}$;", r"$\theta$ = 20.7°;"], d=2),
        P(r"Calculate the highest order that can be observed.", 2, [r"$\frac{d}{\lambda}$ = 5.66;", r"Fifth order;"], d=3),
        P(r"Suggest one advantage of using a grating rather than a double slit to measure wavelength.", 1, [r"Maxima are brighter / sharper / larger angles, so smaller percentage uncertainty;"], d=2),
    ]),
    Q("REF-06", "refraction", title="Light entering glass and optical fibres", parts=[
        P(r"Light in air strikes glass of refractive index 1.52 at an angle of incidence of 40°. Calculate the angle of refraction.", 2, [r"$\sin r = \frac{\sin 40°}{1.52}$;", r"$r$ = 25°;"], d=1),
        P(r"An optical fibre has a core of refractive index 1.50 and cladding of refractive index 1.45. Calculate the critical angle at the core–cladding boundary.", 2, [r"$\sin\theta_c = \frac{1.45}{1.50}$;", r"$\theta_c$ = 75°;"], d=2),
        P(r"Explain why a cladding is used and how a narrow core reduces modal dispersion.", 3,
          [r"Cladding protects the core / prevents crossover of signals;", r"Narrow core: fewer possible paths / rays travel nearly parallel to axis;", r"So less difference in path length / time, less pulse broadening;"], d=3),
    ]),
    # ================================================================ 3.4 mechanics
    Q("VEC-06", "vectors-moments", title="Pulling a sledge", parts=[
        P(r"A sledge is pulled with a force of 50 N at 30° above the horizontal. Calculate the horizontal and vertical components of the force.", 2, [r"Horizontal: 43 N;", r"Vertical: 25 N;"], d=1),
        P(r"State the conditions for an object to be in equilibrium.", 2, [r"Resultant force is zero;", r"Resultant moment (about any point) is zero;"], d=1),
        P(r"A uniform 4.0 m plank of weight 200 N rests on supports at each end. A 600 N person stands 1.0 m from the left end. Calculate the force from the right-hand support.", 2,
          [r"Moments about left support: $F$ × 4.0 = 200 × 2.0 + 600 × 1.0;", r"$F$ = 250 N;"], d=2),
    ]),
    Q("MOT-07", "motion-projectiles", title="Ball thrown from a cliff", parts=[
        P(r"A ball is thrown horizontally at 15 m s$^{-1}$ from a cliff 20 m high. Calculate the time taken to reach the ground. Ignore air resistance.", 2, [r"$s=\frac{1}{2}gt^2$;", r"$t$ = 2.0 s;"], d=1),
        P(r"Calculate the horizontal distance travelled.", 1, [r"30 m;"], d=1),
        P(r"Calculate the speed of the ball as it reaches the ground.", 2, [r"Vertical velocity = 9.81 × 2.02 = 19.8 m s$^{-1}$;", r"Speed = 25 m s$^{-1}$;"], d=2),
        P(r"Describe how air resistance would change the path of the ball.", 2, [r"Lower horizontal speed so shorter range;", r"Path not parabolic / steeper descent / takes longer to fall;"], d=3),
    ]),
    # ================================================================ 3.5 electricity
    Q("CIR-07", "circuits", title="Thermistor in a potential divider", parts=[
        P(r"A 6.0 V supply is connected across a 4.0 kΩ resistor in series with a thermistor. At 20 °C the thermistor has resistance 2.0 kΩ. Calculate the pd across the thermistor.", 2,
          [r"$V=\frac{2.0}{6.0} \times 6.0$;", r"2.0 V;"], d=1),
        P(r"Explain what happens to the pd across the thermistor as the temperature rises.", 3,
          [r"Resistance of (NTC) thermistor decreases;", r"Thermistor takes a smaller share of the total resistance;", r"So pd across it decreases;"], d=2),
        P(r"State one advantage of using a potential divider with a variable resistor instead of a fixed resistor.", 1, [r"Threshold / switching temperature can be adjusted;"], d=2),
    ]),
    Q("EMF-07", "emf-internal-resistance", title="Lost volts", parts=[
        P(r"A cell of emf 1.5 V and internal resistance 0.50 Ω is connected to a 2.5 Ω resistor. Calculate the current and the terminal pd.", 2, [r"$I$ = 0.50 A;", r"$V$ = 1.25 V;"], d=1),
        P(r"Explain why the terminal pd is less than the emf.", 2, [r"Energy is transferred / work done against the internal resistance;", r"pd of $Ir$ ('lost volts') across internal resistance;"], d=2),
        P(r"Explain why a car battery must have a very low internal resistance.", 2, [r"Starter motor needs a very large current;", r"Large current with high $r$ would give large lost volts / heating;"], d=2),
    ]),
    # ================================================================ 3.7 fields
    Q("MAG-27", "magnetic-fields", title="A proton in a magnetic field", parts=[
        P(r"A proton travels at 2.0 × 10$^6$ m s$^{-1}$ perpendicular to a uniform magnetic field of flux density 0.40 T. Calculate the radius of its path.", 2, [r"$r=\frac{mv}{BQ}$;", r"= 0.052 m;"], d=2),
        P(r"Explain why the proton moves in a circle at constant speed.", 2, [r"Force is always perpendicular to velocity;", r"So no work is done / force provides centripetal acceleration;"], d=2),
        P(r"State and explain how the radius changes for an alpha particle with the same speed.", 2, [r"Radius doubles;", r"Mass ×4 and charge ×2 so $\frac{m}{Q}$ doubles;"], d=3),
    ]),
    # ================================================================ 3.8 nuclear
    Q("NUC-26", "nuclear-instability", title="Nuclear radius of iron", parts=[
        P(r"Use $R=R_0A^{1/3}$ with $R_0$ = 1.05 fm to calculate the radius of a $^{56}$Fe nucleus.", 1, [r"4.0 × 10$^{-15}$ m;"], d=1),
        P(r"Calculate the density of the nucleus. Mass of a nucleon = 1.66 × 10$^{-27}$ kg.", 3,
          [r"Mass = 56 × 1.66 × 10$^{-27}$ = 9.3 × 10$^{-26}$ kg;", r"Volume = $\frac{4}{3}\pi R^3$ = 2.7 × 10$^{-43}$ m$^3$;", r"Density = 3.4 × 10$^{17}$ kg m$^{-3}$;"], d=3),
        P(r"Explain what the result suggests about the nature of nuclear matter.", 1, [r"Nuclear density is constant / independent of A – nucleons packed closely;"], d=3),
    ]),
    Q("NUC-27", "nuclear-instability", title="Electron diffraction and nuclear size", parts=[
        P(r"Describe how high-energy electron diffraction is used to estimate the radius of a nucleus.", 3,
          [r"Beam of high-energy electrons directed at a thin target;", r"Intensity measured against angle; first minimum found;", r"$\sin\theta = \frac{1.22\lambda}{2R}$ gives $R$;"], d=3),
        P(r"Give two reasons why electrons are preferred to alpha particles for this measurement.", 2,
          [r"Electrons are leptons, not affected by the strong force;", r"Alpha particles do not get close to the nucleus / are repelled;", r"Electrons give more accurate result / can have shorter wavelength;"], d=3),
        P(r"Explain why the electrons must have very high energy.", 1, [r"So de Broglie wavelength is comparable to nuclear diameter (≈ 10$^{-15}$ m);"], d=3),
    ]),
    # ================================================================ Options: astrophysics
    Q("AST-29", "telescopes", title="Magnifying power and resolution", parts=[
        P(r"A refracting telescope has an objective of focal length 1.20 m and an eyepiece of focal length 40 mm. Calculate its angular magnification and length in normal adjustment.", 2, [r"$M$ = 30;", r"Length = 1.24 m;"], d=1),
        P(r"The objective has diameter 0.20 m. Calculate the minimum angular resolution for light of wavelength 550 nm.", 1, [r"$\theta \approx \frac{\lambda}{D}$ = 2.8 × 10$^{-6}$ rad;"], d=2),
        P(r"Give two reasons why large telescopes are reflectors rather than refractors.", 2,
          [r"No chromatic aberration;", r"Large mirrors can be supported from behind (large lenses sag);", r"Mirrors can be made thinner / lighter / segmented;"], d=2),
    ]),
    Q("AST-30", "telescopes", title="Space telescopes and CCDs", parts=[
        P(r"Explain why X-ray and ultraviolet telescopes are placed in orbit.", 2, [r"These wavelengths are absorbed by the atmosphere;", r"So cannot be observed from the ground;"], d=1),
        P(r"Compare the quantum efficiency of a CCD with that of the human eye.", 2, [r"CCD around 80% (or more);", r"Eye about 1% / much lower;"], d=2),
        P(r"State one advantage of a radio telescope array compared with a single dish.", 1, [r"Larger effective diameter / better resolution;"], d=2),
    ]),
    Q("AST-31", "stars", title="Distance from magnitudes", parts=[
        P(r"A star has apparent magnitude 2.0 and absolute magnitude −3.0. Calculate its distance in parsecs.", 2, [r"$m-M = 5\log\frac{d}{10}$;", r"$d$ = 100 pc;"], d=2),
        P(r"The peak wavelength in the spectrum of a star is 290 nm. Calculate its surface temperature.", 1, [r"1.0 × 10$^4$ K;"], d=1),
        P(r"State the spectral class of this star and explain why it shows strong Balmer lines.", 2, [r"Class A;", r"Temperature right for many hydrogen atoms with electrons in n = 2;"], d=3),
    ]),
    Q("AST-32", "cosmology", title="Hubble's law and the age of the Universe", parts=[
        P(r"A galaxy has a red shift of 0.050. Calculate its recession speed and distance using $H_0$ = 70 km s$^{-1}$ Mpc$^{-1}$.", 2, [r"$v$ = 1.5 × 10$^4$ km s$^{-1}$;", r"$d$ = 210 Mpc;"], d=2),
        P(r"Estimate the age of the Universe from $H_0$, in years.", 2, [r"$H_0$ = 2.3 × 10$^{-18}$ s$^{-1}$; $t = \frac{1}{H_0}$;", r"≈ 1.4 × 10$^{10}$ years;"], d=3),
        P(r"State two pieces of evidence for the Big Bang theory.", 2, [r"Cosmic microwave background radiation;", r"Relative abundance of hydrogen and helium;", r"Red shift of galaxies / expanding Universe;"], d=1),
    ]),
    # ================================================================ Options: medical physics
    Q("MED-28", "eye-ear", title="Sound intensity level and near point", parts=[
        P(r"Calculate the intensity level of a sound of intensity 1.0 × 10$^{-5}$ W m$^{-2}$. Threshold of hearing $I_0$ = 1.0 × 10$^{-12}$ W m$^{-2}$.", 1, [r"70 dB;"], d=1),
        P(r"Explain why the dBA scale is used rather than the dB scale.", 2, [r"Ear's sensitivity varies with frequency;", r"dBA adjusts / weights the scale to match the ear's response;"], d=2),
        P(r"A long-sighted person has a near point of 0.50 m. Calculate the power of the lens needed to bring it to 0.25 m.", 2, [r"$P = \frac{1}{0.25} - \frac{1}{0.50}$;", r"+2.0 D (converging);"], d=3),
    ]),
    Q("MED-29", "radionuclide-imaging", title="Effective half-life", parts=[
        P(r"Technetium-99m has a physical half-life of 6.0 h. In a patient its biological half-life is 24 h. Calculate the effective half-life.", 2, [r"$\frac{1}{T_E}=\frac{1}{6}+\frac{1}{24}$;", r"$T_E$ = 4.8 h;"], d=2),
        P(r"Give three reasons why technetium-99m is suitable for medical imaging.", 3,
          [r"Emits only gamma (no alpha / beta), less ionising damage;", r"Half-life long enough for the scan but short enough to limit dose;", r"Gamma energy (140 keV) easily detected / penetrates body;", r"Can be prepared on site / combined with pharmaceuticals;"], d=2),
    ]),
    Q("MED-30", "radionuclide-imaging", title="The gamma camera and PET", parts=[
        P(r"Describe the roles of the collimator and the scintillator in a gamma camera.", 2, [r"Collimator: lead tubes allow only gamma rays travelling parallel to them to pass;", r"Scintillator: converts each gamma photon into a flash of visible light;"], d=2),
        P(r"Explain how PET scanning locates the source of a positron emitter.", 3,
          [r"Positron annihilates with an electron;", r"Two gamma photons emitted in opposite directions;", r"Detected at the same time; difference in arrival time locates the point;"], d=3),
    ]),
    # ================================================================ Options: turning points
    Q("TUR-27", "discovery-electron", title="Thermionic emission and e/m", parts=[
        P(r"Describe how thermionic emission produces a beam of electrons.", 2, [r"Heated filament gives electrons enough energy to leave the metal;", r"Accelerated by pd between cathode and anode, passing through a hole in the anode;"], d=1),
        P(r"Electrons accelerated through 200 V move in a circle of radius 0.050 m in a magnetic field. Using $\frac{e}{m}$ = 1.76 × 10$^{11}$ C kg$^{-1}$, calculate the flux density.", 3,
          [r"$\frac{e}{m}=\frac{2V}{B^2r^2}$;", r"$B^2$ = 2 × 200 / (1.76 × 10$^{11}$ × 0.050$^2$);", r"$B$ = 9.5 × 10$^{-4}$ T;"], d=4),
        P(r"State why Thomson's measurement of $\frac{e}{m}$ was significant.", 1, [r"Much larger than for hydrogen ion – showed electrons are tiny / part of the atom;"], d=2),
    ]),
    Q("TUR-28", "relativity", title="Muons and time dilation", parts=[
        P(r"Muons travel at 0.98c. Their mean life at rest is 2.2 μs. Calculate their mean life measured by an observer on Earth.", 2, [r"$\gamma$ = 5.0;", r"$t$ = 11 μs;"], d=2),
        P(r"Calculate the mean distance travelled in the Earth's frame.", 1, [r"3.3 × 10$^3$ m (accept 3.2 × 10$^3$ m using 11 μs);"], d=2),
        P(r"State the two postulates of special relativity.", 2, [r"Laws of physics are the same in all inertial frames;", r"Speed of light in free space is the same for all observers;"], d=1),
    ]),
    # ================================================================ Options: electronics
    Q("ELC-26", "semiconductors-signals", title="Zener diode regulator", parts=[
        P(r"A 5.1 V Zener diode and a 220 Ω resistor are connected in series with a 9.0 V supply. Calculate the current in the resistor when there is no load.", 2, [r"pd across resistor = 3.9 V;", r"$I$ = 18 mA;"], d=2),
        P(r"Explain how the circuit keeps the output voltage constant.", 2, [r"Zener diode is reverse biased at its breakdown voltage;", r"Its pd stays almost constant over a wide range of current;"], d=3),
    ]),
    Q("ELC-27", "semiconductors-signals", title="Sensors and MOSFETs", parts=[
        P(r"State two properties of a MOSFET that make it useful as a switch.", 2, [r"Very high input resistance / draws almost no gate current;", r"Switches fully on above a threshold gate voltage;", r"Low resistance when on;"], d=2),
        P(r"Explain how a photodiode can be used as a light sensor in photoconductive mode.", 2, [r"Reverse biased;", r"Reverse current increases with light intensity;"], d=3),
    ]),
    Q("ELC-28", "op-amps", title="Inverting and non-inverting amplifiers", parts=[
        P(r"An inverting amplifier has $R_f$ = 47 kΩ and $R_{in}$ = 4.7 kΩ. Calculate the output for an input of 0.30 V.", 2, [r"Gain = −10;", r"$V_{out}$ = −3.0 V;"], d=1),
        P(r"A non-inverting amplifier uses $R_f$ = 39 kΩ and $R_1$ = 10 kΩ. Calculate its gain.", 1, [r"4.9;"], d=2),
        P(r"Explain why the output of an op-amp saturates.", 1, [r"Output cannot exceed (about) the supply voltage;"], d=2),
    ]),
    Q("ELC-29", "digital-communication", title="Bit rate of digital audio", parts=[
        P(r"Music is sampled at 44.1 kHz with 16 bits per sample on two channels. Calculate the bit rate.", 1, [r"1.4 × 10$^6$ bit s$^{-1}$;"], d=1),
        P(r"Explain why the sampling frequency must be at least twice the highest frequency in the signal.", 2, [r"Nyquist criterion;", r"Otherwise aliasing / false lower frequencies appear in the reconstruction;"], d=3),
        P(r"Give two advantages of digital transmission over analogue.", 2, [r"Noise can be removed by regeneration;", r"Error checking possible;", r"Data can be compressed / encrypted / multiplexed;"], d=1),
    ]),
]
