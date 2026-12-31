"""More Paper 3 practice questions (added 2026-12-09): Section A practical skills and data analysis (kind="prac") and
Section B options 3.9-3.13. Data tables were generated in Python from the stated relationships (with realistic rounding)."""
from gen.model import Q, P, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ Section A: practical skills and data analysis
    Q("PRA-21", "practical", title="Resistivity of constantan", kind="prac", also=["current-resistance"],
      figs=[T(["$L$ / m", "0.200", "0.400", "0.600", "0.800", "1.000"], [["$R$ / Ω", "1.52", "2.74", "3.96", "5.17", "6.39"]], caption="Table 1")],
      parts=[
          P(r"A student measures the resistance $R$ of different lengths $L$ of constantan wire of diameter 0.32 mm. Plot a graph of $R$ against $L$ and determine its gradient.", 3,
            [r"Points plotted correctly with a straight line of best fit;", r"Large triangle used for the gradient;", r"Gradient = 6.1 Ω m$^{-1}$ (6.0–6.2);"], d=2, draw=1),
          P(r"Use your gradient to determine the resistivity of constantan.", 2, [r"Area = $\pi(0.16 \times 10^{-3})^2$ = 8.04 × 10$^{-8}$ m$^2$;", r"$\rho$ = gradient × $A$ = 4.9 × 10$^{-7}$ Ω m;"], d=2),
          P(r"The line does not pass through the origin. Suggest a reason.", 1, [r"Resistance of the contacts / connecting leads (a systematic error, about 0.3 Ω);"], d=2),
          P(r"Explain why the student should not use large currents in this experiment.", 2, [r"Large currents heat the wire;", r"Increasing its resistance (temperature must stay constant);"], d=2),
      ]),
    Q("PRA-22", "practical", title="Capacitor discharge analysis", kind="prac", also=["capacitors"],
      figs=[T(["$t$ / s", "0", "5.0", "10.0", "15.0", "20.0", "25.0"], [["$V$ / V", "6.00", "3.64", "2.21", "1.34", "0.81", "0.49"], ["$\\ln(V/\\mathrm{V})$", "1.792", "", "", "", "", "−0.713"]], caption="Table 2", blank=True)],
      parts=[
          P(r"Complete Table 2.", 1, [r"1.292, 0.793, 0.293, −0.211;"], d=1),
          P(r"Use the data to determine the time constant of the circuit.", 3, [r"Plot $\ln V$ against $t$: straight line;", r"Gradient = −0.100 s$^{-1}$;", r"$RC$ = 10 s;"], d=3),
          P(r"The resistor has a resistance of 22 kΩ. Determine the capacitance.", 1, [r"450 μF (accept 450–460 μF);"], d=2),
          P(r"Explain why the readings at large $t$ have a larger percentage uncertainty.", 2, [r"The voltmeter resolution / absolute uncertainty stays the same;", r"But the readings are smaller, so the percentage uncertainty is larger;"], d=3),
      ]),
    Q("PRA-23", "practical", title="Boyle's law", kind="prac", also=["ideal-gases"],
      figs=[T(["$V$ / cm$^3$", "20", "25", "30", "40", "50"], [["$p$ / kPa", "150", "120", "100", "75", "60"]], caption="Table 3")],
      parts=[
          P(r"Explain why a graph of $p$ against $\frac{1}{V}$ is used to test Boyle's law.", 2, [r"Boyle's law: $p \propto \frac{1}{V}$ (at constant temperature);", r"So the graph should be a straight line through the origin;"], d=2),
          P(r"Use the data to show that the gas obeys Boyle's law.", 2, [r"$pV$ calculated for each pair = 3000 kPa cm$^3$ (3.0 J);", r"$pV$ is constant (or straight line through origin);"], d=2),
          P(r"Explain why the gas should be compressed slowly.", 2, [r"Compressing does work on the gas, raising its temperature;", r"Slowly allows heat to escape so temperature stays constant;"], d=3),
          P(r"The temperature is 293 K. Calculate the number of moles of gas.", 2, [r"$n=\frac{pV}{RT}$ = $\frac{3.0}{8.31 \times 293}$;", r"= 1.2 × 10$^{-3}$ mol;"], d=3),
      ]),
    Q("PRA-24", "practical", title="Free fall with light gates", kind="prac", also=["motion-projectiles"],
      figs=[T(["$s$ / m", "0.200", "0.400", "0.600", "0.800", "1.000"], [["$t$ / s", "0.202", "0.286", "0.350", "0.404", "0.452"]], caption="Table 4")],
      parts=[
          P(r"An electromagnet releases a steel ball, which falls a distance $s$ to a light gate in time $t$. Show that a graph of $s$ against $t^2$ should be a straight line, and state its gradient.", 2,
            [r"$s=\frac{1}{2}gt^2$ (starting from rest);", r"Gradient = $\frac{g}{2}$;"], d=2),
          P(r"Use the data in Table 4 to determine $g$.", 3, [r"$t^2$ values calculated (0.0408 … 0.2043);", r"Gradient = 4.9 m s$^{-2}$;", r"$g$ = 9.8 m s$^{-2}$;"], d=3),
          P(r"The electromagnet takes a short time to release the ball after the timer starts. State and explain the effect on the graph.", 2, [r"All the times are too large by a constant amount;", r"The line no longer passes through the origin (and is curved slightly on an $s$–$t^2$ graph) / $g$ underestimated;"], d=4),
      ]),
    Q("PRA-25", "practical", title="Mass–spring oscillations", kind="prac", also=["shm"],
      figs=[T(["$m$ / kg", "0.100", "0.200", "0.300", "0.400", "0.500"], [["time for 20 oscillations / s", "8.9", "12.6", "15.4", "17.8", "19.9"]], caption="Table 5")],
      parts=[
          P(r"Explain how the student should measure the period accurately.", 3, [r"Time many (20) oscillations and divide by 20;", r"Use a fiducial marker at the equilibrium position;", r"Repeat and average; small amplitude, vertical oscillations only;"], d=2),
          P(r"Determine the spring constant using a graph of $T^2$ against $m$.", 4,
            [r"$T$ values: 0.445, 0.630, 0.770, 0.890, 0.995 s;", r"$T^2$ values calculated and plotted, straight line through origin;", r"Gradient = 1.98 s$^2$ kg$^{-1}$ = $\frac{4\pi^2}{k}$;", r"$k$ = 20 N m$^{-1}$;"], d=3),
          P(r"State one reason why the graph might not pass exactly through the origin.", 1, [r"The mass of the spring (and hanger) also oscillates;"], d=3),
      ]),
    Q("PRA-26", "practical", title="Inverse-square law for gamma radiation", kind="prac", also=["radioactivity"],
      figs=[T(["$d$ / m", "0.100", "0.150", "0.200", "0.250", "0.300"], [["corrected count rate $C$ / min$^{-1}$", "3189", "1524", "890", "583", "411"]], caption="Table 6")],
      parts=[
          P(r"Explain why the count rate must be corrected for background radiation, and how this is done.", 2, [r"Background radiation adds to every reading;", r"Measure the count with the source absent (long time) and subtract it;"], d=1),
          P(r"The source is a distance $c$ inside its holder, so $C=\frac{k}{(d+c)^2}$. Explain why a graph of $\frac{1}{\sqrt{C}}$ against $d$ is a straight line.", 2,
            [r"$\frac{1}{\sqrt{C}}=\frac{d}{\sqrt{k}}+\frac{c}{\sqrt{k}}$;", r"Form $y=mx+c$ with gradient $\frac{1}{\sqrt{k}}$;"], d=4),
          P(r"Use the data to determine $c$.", 3, [r"$\frac{1}{\sqrt{C}}$: 0.0177, 0.0256, 0.0335, 0.0414, 0.0493;", r"Gradient = 0.158;", r"Intercept on $d$ axis = −0.012 m, so $c$ = 12 mm;"], d=4),
      ]),
    Q("PRA-27", "practical", title="Wavelength from a diffraction grating", kind="prac", also=["interference"], parts=[
        P(r"A student uses a grating with 600 lines per mm and a green laser. The first-order maxima are 0.693 m apart on a screen 1.000 m from the grating. Calculate the angle of the first-order maximum.", 2,
          [r"$\tan\theta=\frac{0.3465}{1.000}$;", r"$\theta$ = 19.1°;"], d=2),
        P(r"Calculate the wavelength of the light.", 2, [r"$d$ = 1.67 × 10$^{-6}$ m;", r"$\lambda=d\sin\theta$ = 5.46 × 10$^{-7}$ m;"], d=2),
        P(r"Explain why measuring the distance between the two first-order maxima, rather than from the centre to one maximum, gives a more accurate result.", 2,
          [r"The centre of the pattern is hard to locate exactly;", r"Measuring a larger distance reduces the percentage uncertainty;"], d=3),
        P(r"Suggest why using the second-order maxima would reduce the uncertainty further.", 1, [r"Larger angle/distance measured for the same absolute uncertainty;"], d=3),
    ]),
    Q("PRA-28", "practical", title="Stationary waves: frequency and tension", kind="prac", also=["stationary-waves"],
      figs=[T(["$T$ / N", "1.96", "3.92", "5.89", "7.85", "9.81"], [["$f$ / Hz", "30.1", "42.6", "52.2", "60.3", "67.4"]], caption="Table 7")],
      parts=[
          P(r"A string of vibrating length 0.600 m vibrates at its first harmonic. The frequency $f$ is measured for different tensions $T$. Explain how to identify the first harmonic.", 2,
            [r"Increase the signal-generator frequency slowly from zero;", r"First harmonic: the lowest frequency at which a single large loop (antinode at the centre) appears;"], d=2),
          P(r"Use the data to determine the mass per unit length of the string, given $f=\frac{1}{2l}\sqrt{\frac{T}{\mu}}$.", 4,
            [r"Plot $f$ against $\sqrt{T}$: straight line through origin;", r"Gradient = 21.5 Hz N$^{-1/2}$;", r"Gradient = $\frac{1}{2l\sqrt{\mu}}$;", r"$\mu$ = 1.5 × 10$^{-3}$ kg m$^{-1}$;"], d=4),
      ]),
    Q("PRA-29", "practical", title="Planning: speed of a trolley down a ramp", kind="prac", also=["work-energy"], parts=[
        P(r"Plan an experiment to test whether the speed $v$ of a trolley at the bottom of a ramp is proportional to $\sqrt{h}$, where $h$ is the height from which it is released. "
          r"Include how you would make the measurements and analyse the results.", 6,
          [r"Measure $h$ vertically with a metre rule (set square to ensure vertical) from the bench to the trolley's starting point;", r"Light gate at the bottom with an interrupt card of known length (measured with vernier callipers) to find $v$;",
           r"Release from rest (no push) from at least 6 heights; repeat each three times and average;", r"Keep the trolley, ramp angle/surface and the position of the light gate the same;",
           r"Plot $v$ against $\sqrt{h}$ (or $v^2$ against $h$);", r"Straight line through the origin confirms the relationship; discuss friction causing an intercept;"], d=4, ext=True),
    ]),
    Q("PRA-30", "practical", title="Percentage uncertainty and significant figures", kind="prac", also=["uncertainty"], parts=[
        P(r"A student records the diameter of a ball bearing as 12.5 mm using a ruler with 1 mm divisions and 12.47 mm using a micrometer. State the absolute uncertainty in each reading.", 2,
          [r"Ruler: ±0.5 mm (or ±1 mm if two readings);", r"Micrometer: ±0.01 mm;"], d=1),
        P(r"Calculate the percentage uncertainty in the volume of the ball when its diameter is measured with the micrometer.", 2, [r"Percentage uncertainty in $d$ = 0.080%;", r"Volume ∝ $d^3$: 0.24%;"], d=2),
        P(r"The student calculates the volume as 1015.315 mm$^3$. Explain why this is not appropriate and state the volume to an appropriate number of significant figures.", 2,
          [r"The data are only given to 4 significant figures;", r"1015 mm$^3$ (1.015 × 10$^3$ mm$^3$);"], d=2),
    ]),
    # ------------------------------------------------------------------ Option A: Astrophysics
    Q("AST-21", "telescopes", title="Refracting telescopes", parts=[
        P(r"Draw a ray diagram for an astronomical refracting telescope in normal adjustment, showing three non-axial rays from a distant object.", 3,
          [r"Two converging lenses separated by $f_o+f_e$;", r"Parallel non-axial rays converge to a point in the common focal plane;", r"Emerge parallel from the eyepiece at a larger angle;"], d=3, draw=1),
        P(r"A telescope has an objective of focal length 1.20 m and an eyepiece of focal length 40 mm. Calculate its angular magnification.", 1, [r"30;"], d=1),
        P(r"State two disadvantages of refracting telescopes compared with reflecting telescopes.", 2, [r"Chromatic aberration;", r"Large lenses are heavy, sag and are hard to make free of bubbles / absorb some light;"], d=2),
    ]),
    Q("AST-22", "telescopes", title="Resolving power and CCDs", parts=[
        P(r"Calculate the minimum angular resolution of a 76 m radio telescope observing at 21 cm, and compare it with a 0.10 m optical telescope at 500 nm.", 3,
          [r"Radio: $\theta=\frac{\lambda}{D}$ = 2.8 × 10$^{-3}$ rad;", r"Optical: 5.0 × 10$^{-6}$ rad;", r"The optical telescope resolves finer detail despite its size;"], d=2),
        P(r"Calculate the ratio of the collecting powers of an 8.2 m telescope and a 0.20 m telescope.", 1, [r"$\left(\frac{8.2}{0.20}\right)^2$ = 1700;"], d=1),
        P(r"State two advantages of a CCD over the human eye for astronomy.", 2, [r"Higher quantum efficiency (about 80% vs 1%);", r"Can store images / long exposures / detects a wider range of wavelengths;"], d=1),
    ]),
    Q("AST-23", "stars", title="Magnitudes and distances", parts=[
        P(r"A star has an apparent magnitude of 10.5 and an absolute magnitude of −0.5. Calculate its distance in parsecs.", 2, [r"$m-M=5\log\frac{d}{10}$;", r"$d$ = 1.6 × 10$^3$ pc;"], d=2),
        P(r"Define the parsec.", 2, [r"The distance at which 1 AU subtends an angle of 1 arcsecond;", r"(about 3.08 × 10$^{16}$ m);"], d=1),
        P(r"Explain why a star of apparent magnitude 2 appears brighter than one of apparent magnitude 4, and by how much.", 2, [r"Lower magnitude means brighter;", r"Intensity ratio = 2.51$^2$ ≈ 6.3;"], d=2),
    ]),
    Q("AST-24", "stars", title="Black-body radiation", parts=[
        P(r"A star's spectrum peaks at 500 nm. Use Wien's law to calculate its surface temperature.", 1, [r"5.8 × 10$^3$ K;"], d=1),
        P(r"Calculate the luminosity of the Sun: radius 6.96 × 10$^8$ m, surface temperature 5800 K.", 2, [r"$P=\sigma AT^4$ with $A=4\pi r^2$;", r"= 3.9 × 10$^{26}$ W;"], d=2),
        P(r"Star X has twice the surface temperature and half the radius of star Y. Calculate the ratio of their luminosities.", 2, [r"$P \propto r^2T^4$;", r"$\frac{P_X}{P_Y}$ = 0.25 × 16 = 4;"], d=3),
    ]),
    Q("AST-25", "stars", title="Spectral classes and the HR diagram", parts=[
        P(r"Explain the origin of the Balmer absorption lines in a stellar spectrum and why they are strongest in A-type stars.", 3,
          [r"Hydrogen atoms in the n = 2 state absorb photons, exciting electrons to higher levels;", r"A stars (about 10 000 K) have the most hydrogen in n = 2;",
           r"Cooler stars have too few atoms in n = 2; hotter stars ionise the hydrogen;"], d=4),
        P(r"Sketch an HR diagram showing the main sequence, red giants and white dwarfs. Label the axes with suitable scales.", 3,
          [r"Absolute magnitude (−10 to +15) on y-axis, temperature decreasing from left (50 000 K) to right (2500 K);", r"Main sequence diagonal band from top left to bottom right;", r"Giants top right; white dwarfs bottom left;"], d=2, draw=1),
        P(r"Calculate the Schwarzschild radius of a black hole of 10 solar masses (solar mass = 1.99 × 10$^{30}$ kg).", 1, [r"$R_s=\frac{2GM}{c^2}$ = 2.95 × 10$^4$ m (accept 2.9 or 3.0 × 10$^4$ m);"], d=2),
    ]),
    Q("AST-26", "cosmology", title="Red shift and Hubble's law", parts=[
        P(r"The hydrogen-alpha line, wavelength 656.3 nm in the laboratory, is observed at 662.9 nm in a galaxy's spectrum. Calculate the recession speed.", 2, [r"$z=\frac{\Delta\lambda}{\lambda}$ = 0.0101;", r"$v=zc$ = 3.0 × 10$^6$ m s$^{-1}$;"], d=2),
        P(r"Use $H_0$ = 65 km s$^{-1}$ Mpc$^{-1}$ to find the distance to the galaxy.", 1, [r"$d=\frac{v}{H_0}$ = 46 Mpc;"], d=2),
        P(r"Estimate the age of the Universe from $H_0$ = 65 km s$^{-1}$ Mpc$^{-1}$, in years. (1 Mpc = 3.09 × 10$^{22}$ m)", 2, [r"$H_0$ = 2.1 × 10$^{-18}$ s$^{-1}$;", r"Age ≈ $\frac{1}{H_0}$ = 1.5 × 10$^{10}$ years;"], d=3),
    ]),
    Q("AST-27", "cosmology", title="Evidence for the Big Bang", parts=[
        P(r"Explain how cosmic microwave background radiation supports the Big Bang theory.", 3,
          [r"Black-body radiation corresponding to about 2.7 K, the same in all directions;", r"Produced when the Universe became transparent (radiation decoupled from matter);", r"Expansion has stretched its wavelength into the microwave region;"], d=2),
        P(r"State one other piece of evidence for the Big Bang.", 1, [r"Relative abundance of hydrogen and helium (about 3:1 by mass) / red shift of distant galaxies (Hubble's law);"], d=1),
        P(r"Explain how type Ia supernovae have provided evidence for dark energy.", 3, [r"Type Ia supernovae have a known peak absolute magnitude (standard candles);", r"Distant ones were fainter than expected from their red shift;", r"So expansion is accelerating, attributed to dark energy;"], d=4),
    ]),
    Q("AST-28", "cosmology", title="Exoplanets and quasars", parts=[
        P(r"Describe two methods of detecting exoplanets.", 4, [r"Radial velocity: the star wobbles about the common centre of mass;", r"Periodic Doppler shift in the star's spectrum;",
           r"Transit: the planet passes in front of the star;", r"Periodic small dip in the star's apparent brightness;"], d=2),
        P(r"State two properties of quasars.", 2, [r"Very large red shift (very distant);", r"Extremely luminous / powered by supermassive black holes / strong radio sources;"], d=2),
    ]),
    # ------------------------------------------------------------------ Option B: Medical physics
    Q("MED-21", "eye-ear", title="Correcting vision", parts=[
        P(r"A long-sighted person has a near point of 40 cm. Calculate the power of the lens needed to read at 25 cm.", 2, [r"$P=\frac{1}{u}+\frac{1}{v}$ with $u$ = 0.25 m, $v$ = −0.40 m;", r"$P$ = +1.5 D;"], d=2),
        P(r"State what is meant by astigmatism and how it is corrected.", 2, [r"The cornea/lens has different curvature (focal lengths) in different planes;", r"Corrected with a cylindrical lens at the correct axis;"], d=2),
        P(r"Explain why we have poor colour vision in dim light.", 2, [r"Only rods respond in dim light;", r"There is only one type of rod (cones need more light), so colours cannot be distinguished;"], d=2),
    ]),
    Q("MED-22", "eye-ear", title="Sound intensity", parts=[
        P(r"Calculate the intensity level in dB of a sound of intensity 1.0 × 10$^{-5}$ W m$^{-2}$. Threshold intensity = 1.0 × 10$^{-12}$ W m$^{-2}$.", 1, [r"70 dB;"], d=1),
        P(r"Explain why the dBA scale is used to measure noise.", 2, [r"The ear's sensitivity varies with frequency;", r"dBA weights the scale to match the ear's response (equal loudness);"], d=2),
        P(r"Describe the effect of age and of excessive noise on a person's hearing, as shown on an equal-loudness curve.", 2, [r"Age: loss of hearing at high frequencies (threshold rises);", r"Noise: increased threshold, often with a peak loss around 4 kHz;"], d=2),
    ]),
    Q("MED-23", "medical-imaging", title="Ultrasound", parts=[
        P(r"Calculate the fraction of ultrasound intensity reflected at a fat–muscle boundary. Acoustic impedances: fat 1.34 × 10$^6$, muscle 1.71 × 10$^6$ kg m$^{-2}$ s$^{-1}$.", 2,
          [r"$\frac{I_r}{I_i}=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2$;", r"= 0.015;"], d=2),
        P(r"Explain why a coupling gel is used.", 2, [r"Air and skin have very different acoustic impedances so almost all ultrasound is reflected;", r"Gel has impedance close to skin, so most ultrasound is transmitted;"], d=2),
        P(r"In an A-scan an echo returns 65 μs after the pulse is sent. The speed of ultrasound in tissue is 1540 m s$^{-1}$. Calculate the depth of the boundary.", 2, [r"Distance travelled = 1540 × 65 × 10$^{-6}$ = 0.100 m;", r"Depth = 0.050 m;"], d=2),
    ]),
    Q("MED-24", "medical-imaging", title="X-ray imaging", parts=[
        P(r"An X-ray tube operates at 100 kV and 20 mA. Calculate the minimum wavelength of the X-rays and the power input.", 2, [r"$\lambda=\frac{hc}{eV}$ = 1.2 × 10$^{-11}$ m;", r"Power = 2.0 kW;"], d=2),
        P(r"Bone has an attenuation coefficient of 0.35 cm$^{-1}$ for these X-rays. Calculate the fraction transmitted through 2.0 cm and the half-value thickness.", 3, [r"$\frac{I}{I_0}=e^{-0.70}$;", r"= 0.50;", r"Half-value thickness = $\frac{\ln 2}{0.35}$ = 2.0 cm;"], d=3),
        P(r"Explain how a contrast medium such as barium improves an image of the digestive system.", 2, [r"Barium has a high atomic number so absorbs X-rays strongly (high attenuation coefficient);", r"The gut then shows up clearly against surrounding soft tissue;"], d=2),
    ]),
    Q("MED-25", "medical-imaging", title="Comparing imaging methods", parts=[
        P(r"Compare CT scanning and MRI in terms of image quality, hazards, cost and the tissues best imaged.", 6,
          [r"CT: uses X-rays, ionising radiation dose (risk of cancer);", r"MRI: no ionising radiation, but strong magnets (metal implants a hazard), noisy, claustrophobic;",
           r"MRI gives better soft-tissue contrast (e.g. brain, ligaments);", r"CT good for bone and quick scans (e.g. trauma);",
           r"MRI more expensive and slower; CT cheaper and faster;", r"Both give 3D images / slices with good resolution;"], d=3, ext=True),
    ]),
    Q("MED-26", "radionuclide-imaging", title="Gamma cameras and half-life", parts=[
        P(r"Technetium-99m has a physical half-life of 6.0 h and a biological half-life of 24 h. Calculate its effective half-life.", 2, [r"$\frac{1}{T_E}=\frac{1}{T_B}+\frac{1}{T_P}$;", r"$T_E$ = 4.8 h;"], d=2),
        P(r"Describe the function of the collimator, scintillator and photomultiplier tubes in a gamma camera.", 3,
          [r"Collimator: lead tubes only let through gamma rays travelling parallel to them, giving a clear image;", r"Scintillator (NaI crystal): converts each gamma photon into many visible photons;",
           r"Photomultiplier tubes: convert the light into electrical pulses (and amplify), positions found by a computer;"], d=2),
        P(r"State one advantage of PET scanning over a gamma camera.", 1, [r"Better resolution / shows metabolic activity (e.g. glucose uptake) in 3D;"], d=2),
    ]),
    Q("MED-27", "radionuclide-imaging", title="Endoscopes", parts=[
        P(r"Explain the difference between the coherent and the non-coherent fibre bundles in an endoscope.", 3, [r"Coherent bundle: fibres keep their relative positions at both ends;", r"So it carries an image back to the viewer;", r"Non-coherent bundle carries light into the body for illumination;"], d=2),
        P(r"State one use of an endoscope in keyhole surgery.", 1, [r"To view inside the body during surgery / carry a laser to cut or cauterise / take a biopsy;"], d=1),
    ]),
    # ------------------------------------------------------------------ Option C: Engineering physics
    Q("ENG-21", "rotational-dynamics", title="Flywheels", parts=[
        P(r"A flywheel with moment of inertia 0.50 kg m$^2$ spins at 120 rad s$^{-1}$. Calculate its rotational kinetic energy.", 1, [r"3.6 × 10$^3$ J;"], d=1),
        P(r"It is brought to rest uniformly in 8.0 s. Calculate the braking torque and the number of revolutions made while stopping.", 3, [r"$\alpha$ = 15 rad s$^{-2}$, torque = $I\alpha$ = 7.5 N m;", r"Angle = ½ × 120 × 8.0 = 480 rad;", r"= 76 revolutions;"], d=3),
        P(r"Explain why flywheels are designed with most of their mass at the rim.", 2, [r"This gives a large moment of inertia for a given mass ($I=\Sigma mr^2$);", r"So more energy stored for a given angular speed;"], d=2),
    ]),
    Q("ENG-22", "rotational-dynamics", title="Angular momentum", parts=[
        P(r"An ice skater spins at 3.0 rad s$^{-1}$ with moment of inertia 4.0 kg m$^2$. She pulls in her arms, reducing her moment of inertia to 1.6 kg m$^2$. Calculate her new angular speed.", 2,
          [r"Angular momentum is conserved: $I_1\omega_1=I_2\omega_2$;", r"$\omega_2$ = 7.5 rad s$^{-1}$;"], d=2),
        P(r"Show that her kinetic energy increases and explain where the extra energy comes from.", 3, [r"KE before = 18 J;", r"KE after = 45 J;", r"Work done by her muscles pulling her arms in;"], d=3),
    ]),
    Q("ENG-23", "rotational-dynamics", title="Torque and power", parts=[
        P(r"An engine produces a torque of 150 N m at 3000 revolutions per minute. Calculate its power output.", 2, [r"$\omega$ = 314 rad s$^{-1}$;", r"$P=T\omega$ = 4.7 × 10$^4$ W;"], d=2),
        P(r"A wheel of moment of inertia 2.4 kg m$^2$ starts from rest with a torque of 6.0 N m. Calculate its angular speed after 8.0 s, ignoring friction.", 2, [r"$\alpha$ = 2.5 rad s$^{-2}$;", r"$\omega$ = 20 rad s$^{-1}$;"], d=2),
        P(r"A uniform disc of mass 2.0 kg and radius 0.15 m spins at 300 revolutions per minute. Calculate its kinetic energy. ($I=\frac{1}{2}MR^2$)", 2, [r"$I$ = 0.0225 kg m$^2$, $\omega$ = 31.4 rad s$^{-1}$;", r"KE = 11 J;"], d=2),
    ]),
    Q("ENG-24", "thermodynamics-engines", title="First law and p–V diagrams", parts=[
        P(r"State the first law of thermodynamics and define each term.", 2, [r"$Q=\Delta U+W$;", r"$Q$: energy transferred to the system by heating; $\Delta U$: increase in internal energy; $W$: work done by the system;"], d=1),
        P(r"0.10 mol of an ideal gas at 300 K expands isothermally to twice its volume. Calculate the work done by the gas and the heat supplied.", 3, [r"$W=nRT\ln\frac{V_2}{V_1}$;", r"= 170 J;", r"$\Delta U$ = 0 so $Q$ = 170 J;"], d=3),
        P(r"Air at 1.0 × 10$^5$ Pa and 290 K is compressed adiabatically from 4.0 × 10$^{-4}$ m$^3$ to 5.0 × 10$^{-5}$ m$^3$. Calculate the final pressure and temperature. ($\gamma$ = 1.4)", 3,
          [r"$p_2=p_1\left(\frac{V_1}{V_2}\right)^{\gamma}$;", r"= 1.8 × 10$^6$ Pa;", r"$T_2=T_1\left(\frac{V_1}{V_2}\right)^{\gamma-1}$ = 670 K;"], d=4),
    ]),
    Q("ENG-25", "thermodynamics-engines", title="Engines, heat pumps and refrigerators", parts=[
        P(r"Calculate the maximum theoretical efficiency of a heat engine working between 800 K and 300 K.", 1, [r"0.625 (63%);"], d=1),
        P(r"A four-cylinder, four-stroke engine runs at 3000 rpm. The area of the indicator diagram represents 450 J per cycle per cylinder. Calculate the indicated power.", 2,
          [r"Cycles per second per cylinder = 25 (one power stroke every two revolutions);", r"Indicated power = 450 × 25 × 4 = 4.5 × 10$^4$ W;"], d=3),
        P(r"Calculate the maximum coefficient of performance of a heat pump working between 268 K and 298 K, and explain why it can exceed 1.", 3,
          [r"COP$_{hp}=\frac{T_H}{T_H-T_C}$;", r"= 9.9;", r"The heat delivered includes energy extracted from the cold reservoir, not just the work input;"], d=3),
    ]),
    # ------------------------------------------------------------------ Option D: Turning points in physics
    Q("TUR-21", "discovery-electron", title="Specific charge of the electron", parts=[
        P(r"In a fine-beam tube electrons accelerated through 250 V move in a circle of radius 5.0 cm in a field of 1.07 mT. Show that $\frac{e}{m}=\frac{2V}{B^2r^2}$ and calculate it.", 3,
          [r"$eV=\frac{1}{2}mv^2$ and $Bev=\frac{mv^2}{r}$;", r"Eliminating $v$ gives $\frac{e}{m}=\frac{2V}{B^2r^2}$;", r"= 1.7 × 10$^{11}$ C kg$^{-1}$;"], d=3),
        P(r"Explain why Thomson's result was significant.", 2, [r"The specific charge was about 1800 times larger than that of the hydrogen ion;", r"So the electron must be much smaller in mass (a sub-atomic particle);"], d=2),
        P(r"Explain how thermionic emission produces electrons.", 2, [r"A heated metal filament gives electrons enough energy to leave the surface;", r"They are then accelerated by the anode pd;"], d=1),
    ]),
    Q("TUR-22", "discovery-electron", title="Millikan's oil drop experiment", parts=[
        P(r"An oil drop of mass 4.9 × 10$^{-15}$ kg is held stationary between plates 1.2 cm apart with a pd of 900 V. Calculate its charge and state it as a multiple of $e$.", 3,
          [r"$\frac{QV}{d}=mg$;", r"$Q$ = 6.4 × 10$^{-19}$ C;", r"= 4$e$;"], d=3),
        P(r"With the field off, the drop falls at a terminal speed. Explain how this is used to find its mass.", 3,
          [r"At terminal speed, weight = Stokes' drag: $\frac{4}{3}\pi r^3\rho g=6\pi\eta rv$;", r"Measure $v$ and so calculate $r$;", r"Mass = $\frac{4}{3}\pi r^3\rho$;"], d=3),
        P(r"State the significance of Millikan's results.", 1, [r"Charge is quantised, in multiples of $e$ = 1.6 × 10$^{-19}$ C;"], d=1),
    ]),
    Q("TUR-23", "wave-particle", title="Newton versus Huygens", parts=[
        P(r"Explain why Newton's corpuscular theory of light was accepted for more than 100 years over Huygens' wave theory.", 2, [r"Newton's reputation;", r"There was no experimental evidence able to decide (interference not observed until Young);"], d=2),
        P(r"Explain how Young's double-slit experiment supported the wave theory.", 2, [r"Interference fringes were observed;", r"Corpuscular theory predicted only two bright bands, not a series of fringes;"], d=2),
        P(r"Explain why the wave theory predicts that light travels more slowly in glass, while Newton's theory predicts faster.", 2, [r"Newton: corpuscles attracted towards the denser medium, so speed increases;", r"Huygens: wavelets travel more slowly in glass, causing refraction towards the normal; Fizeau/Foucault confirmed slower;"], d=4),
    ]),
    Q("TUR-24", "wave-particle", title="Electromagnetic waves and electron microscopes", parts=[
        P(r"Describe how Hertz produced and detected radio waves.", 3, [r"Spark gap connected to an induction coil produced oscillating charges, emitting radio waves;", r"Detector: a wire loop with a small gap;", r"Sparks across the detector gap showed waves were received; standing waves gave wavelength;"], d=3),
        P(r"State the expression for the speed of electromagnetic waves derived by Maxwell and calculate it.", 2, [r"$c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}$;", r"= 3.0 × 10$^8$ m s$^{-1}$;"], d=2),
        P(r"Explain why a transmission electron microscope can resolve smaller detail than an optical microscope.", 2, [r"Electrons accelerated through high voltages have very short de Broglie wavelengths;", r"Resolution is limited by wavelength (diffraction);"], d=2),
    ]),
    Q("TUR-25", "relativity", title="Time dilation of muons", parts=[
        P(r"Muons have a mean lifetime of 2.2 μs in their rest frame. Calculate their mean lifetime as measured on Earth when they travel at 0.98$c$.", 2, [r"$\gamma=\frac{1}{\sqrt{1-0.98^2}}$ = 5.0;", r"$t$ = 11 μs;"], d=2),
        P(r"Calculate the mean distance travelled in the Earth's frame.", 1, [r"3.3 × 10$^3$ m (accept 3.2 × 10$^3$ m using 11 μs);"], d=2),
        P(r"State the two postulates of Einstein's theory of special relativity.", 2, [r"The laws of physics are the same in all inertial frames;", r"The speed of light in free space is invariant (the same for all observers);"], d=1),
        P(r"A spacecraft 100 m long in its rest frame moves at 0.80$c$. Calculate its length to an observer at rest.", 1, [r"60 m;"], d=2),
    ]),
    Q("TUR-26", "relativity", title="Relativistic energy", parts=[
        P(r"Calculate the total energy of an electron moving at 0.90$c$, in MeV. (Rest energy 0.511 MeV)", 2, [r"$\gamma$ = 2.29;", r"$E$ = 1.17 MeV;"], d=2),
        P(r"Explain the significance of the null result of the Michelson–Morley experiment.", 2, [r"No shift in fringes when the apparatus was rotated;", r"Showed no ether exists / speed of light is the same in all directions (invariant);"], d=2),
    ]),
    # ------------------------------------------------------------------ Option E: Electronics
    Q("ELC-21", "op-amps", title="Inverting and non-inverting amplifiers", parts=[
        P(r"An inverting amplifier has $R_f$ = 100 kΩ and $R_{in}$ = 10 kΩ. Calculate the output for an input of 0.30 V.", 2, [r"Gain = $-\frac{R_f}{R_{in}}$ = −10;", r"$V_{out}$ = −3.0 V;"], d=1),
        P(r"Calculate the voltage gain of a non-inverting amplifier with $R_f$ = 47 kΩ and $R_1$ = 4.7 kΩ.", 1, [r"11;"], d=1),
        P(r"State two properties of an ideal op-amp.", 2, [r"Infinite open-loop gain;", r"Infinite input resistance / zero output resistance / infinite bandwidth;"], d=1),
    ]),
    Q("ELC-22", "op-amps", title="Summing amplifier and DAC", parts=[
        P(r"A summing amplifier has $R_f$ = 10 kΩ and inputs through 10 kΩ, 20 kΩ and 40 kΩ resistors. Calculate the output when inputs of 1.0 V are applied to all three.", 2,
          [r"$V_{out}=-R_f\left(\frac{V_1}{R_1}+\frac{V_2}{R_2}+\frac{V_3}{R_3}\right)$;", r"= −1.75 V;"], d=2),
        P(r"Explain how this circuit can be used as a digital-to-analogue converter.", 2, [r"Each input represents one bit, with resistor values weighted by powers of 2;", r"The output is proportional to the binary number;"], d=3),
    ]),
    Q("ELC-23", "semiconductors-signals", title="MOSFETs and sensors", parts=[
        P(r"State two advantages of a MOSFET as a switch.", 2, [r"Very high input resistance (draws almost no current from the input circuit);", r"Fast switching / low drain–source resistance when on;"], d=2),
        P(r"An LC circuit has $L$ = 2.5 mH and $C$ = 100 nF. Calculate its resonant frequency.", 1, [r"$f=\frac{1}{2\pi\sqrt{LC}}$ = 1.0 × 10$^4$ Hz;"], d=2),
        P(r"Explain how a Hall effect sensor detects a magnetic field.", 2, [r"Current through a semiconductor slice in a field: charge carriers are deflected to one side;", r"A Hall pd develops across the slice, proportional to $B$;"], d=3),
    ]),
    Q("ELC-24", "digital-communication", title="Sampling and bit rate", parts=[
        P(r"CD audio is sampled at 44.1 kHz with 16 bits per sample in stereo. Calculate the bit rate.", 2, [r"44.1 × 10$^3$ × 16 × 2;", r"= 1.41 × 10$^6$ bit s$^{-1}$;"], d=2),
        P(r"State the minimum sampling rate needed for a signal containing frequencies up to 20 kHz and explain why.", 2, [r"40 kHz;", r"The sampling rate must be at least twice the highest frequency (Nyquist) to avoid aliasing;"], d=2),
        P(r"An 8-bit ADC covers 0–5.0 V. Calculate the resolution.", 1, [r"$\frac{5.0}{256}$ = 0.020 V;"], d=2),
    ]),
    Q("ELC-25", "digital-communication", title="Logic gates", parts=[
        P(r"Write the truth table for a NAND gate and explain why NAND gates are called universal gates.", 3, [r"00→1, 01→1, 10→1, 11→0;", r"Any other logic gate can be made from combinations of NAND gates;", r"e.g. NOT = NAND with inputs joined;"], d=2),
        P(r"Write a Boolean expression for an alarm that sounds (Z = 1) when a door is open (A = 1) and the system is armed (B = 1), or when a panic button is pressed (C = 1).", 2, [r"$Z = A \cdot B + C$;", r"Correct use of AND and OR;"], d=2),
    ]),
]
