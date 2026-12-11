"""In-depth notes, part 1 (measurements, particles, waves, mechanics, materials, electricity):
fuller explanations, derivations and a worked exam answer for each topic, merged by build.py."""
from gen.model import Note


def D(topic, depth, ex=(), heading="In depth"):
    return Note(topic, [(heading, depth)], examples=list(ex))


NOTES = [
    D("practical", [
        r"Required practicals: know the apparatus, the independent, dependent and control variables, how to reduce uncertainty and how the result comes from a straight-line graph.",
        r"Linearising: plot the graph so that the gradient or intercept gives the quantity – e.g. for $T = 2\pi\sqrt{l/g}$ plot $T^2$ against $l$; gradient $= 4\pi^2/g$.",
        r"Gradient uncertainty: draw the line of best fit and the steepest/shallowest worst acceptable lines through the error bars; uncertainty = (max gradient − min gradient)/2.",
        r"Use a large triangle (at least half the line) to find gradients; read points that lie on the line, not data points off it.",
        r"Precise readings: use vernier calipers (±0.01 cm) or a micrometer (±0.01 mm) for small lengths; fiducial markers for oscillations; time 10 oscillations and divide; use a set square to read scales at eye level to avoid parallax.",
    ], [(r"Explain how to find $g$ using a simple pendulum, including how to minimise uncertainties (6)", [
        r"Measure length $l$ from the point of suspension to the centre of the bob with a metre rule; use a set square to avoid parallax.",
        r"Displace by a small angle (under 10°) so that the motion is simple harmonic.",
        r"Time 10 oscillations with a stopwatch, using a fiducial marker at the centre of the swing; repeat and average; divide by 10 to find $T$.",
        r"Repeat for at least 6 different lengths.",
        r"Plot $T^2$ against $l$: a straight line through the origin; $g = 4\pi^2/\text{gradient}$.",
        r"Mark-scheme tip: 6-mark questions are levelled; a coherent sequence covering method, measurement and analysis is needed for Level 3.",
    ])]),
    D("units", [
        r"SI base units: kg, m, s, A, K, mol (and cd). Derived units are written in base units – e.g. N = kg m s$^{-2}$, J = kg m$^2$ s$^{-2}$, V = kg m$^2$ s$^{-3}$ A$^{-1}$.",
        r"Homogeneity check: both sides of an equation must have the same base units; a dimensionless constant cannot be checked this way.",
        r"Prefixes from pico ($10^{-12}$) to tera ($10^{12}$). Convert before substituting: 5.0 mm$^2$ = $5.0 \times 10^{-6}$ m$^2$ (square the prefix).",
        r"Estimation: use sensible values (mass of a person 70 kg, height of a room 3 m, speed of a car 30 m s$^{-1}$) and give an order of magnitude.",
    ], [(r"Show that the unit of the Young modulus is kg m$^{-1}$ s$^{-2}$ (2)", [
        r"$E$ = stress/strain; strain has no units, so the unit is that of stress, N m$^{-2}$.",
        r"N = kg m s$^{-2}$, so N m$^{-2}$ = kg m$^{-1}$ s$^{-2}$.",
    ])]),
    D("uncertainty", [
        r"Random errors cause scatter (reduce by repeating and averaging); systematic errors shift all readings by the same amount (zero error, calibration) and are not reduced by repeating.",
        r"Absolute uncertainty: half the resolution for a single reading, or half the range for repeated readings. Percentage uncertainty = absolute/value × 100%.",
        r"Combining: add absolute uncertainties when adding or subtracting; add percentage uncertainties when multiplying or dividing; multiply the percentage uncertainty by $n$ for a power $x^n$.",
        r"Precision: how close repeated readings are; accuracy: how close to the true value; repeatability (same experimenter) and reproducibility (different methods or people).",
    ], [(r"The diameter of a wire is $0.50 \pm 0.01$ mm. Find the percentage uncertainty in its cross-sectional area (2)", [
        r"Percentage uncertainty in $d$ = 0.01/0.50 × 100 = 2%.",
        r"$A = \pi d^2/4$, so percentage uncertainty in $A$ = 2 × 2% = 4%.",
    ])]),
    D("particles", [
        r"Proton (charge $+1.60 \times 10^{-19}$ C, mass $1.67 \times 10^{-27}$ kg), neutron (0, $1.67 \times 10^{-27}$ kg), electron ($-1.60 \times 10^{-19}$ C, $9.11 \times 10^{-31}$ kg). Specific charge = charge/mass.",
        r"Strong nuclear force: attractive up to about 3 fm, repulsive below about 0.5 fm; balances electrostatic repulsion between protons.",
        r"Alpha decay: the nucleus loses 2 protons and 2 neutrons. Beta-minus decay: a neutron becomes a proton, emitting an electron and an electron antineutrino – the antineutrino was proposed to conserve energy because beta electrons have a range of energies.",
        r"Antiparticles have the same mass and rest energy but opposite charge. Pair production: a photon of energy at least $2m_0c^2$ produces a particle–antiparticle pair. Annihilation: a particle and its antiparticle produce two photons (to conserve momentum).",
    ], [(r"Find the minimum photon energy needed for electron–positron pair production (2)", [
        r"$E_{min} = 2m_0c^2 = 2 \times 9.11 \times 10^{-31} \times (3.00 \times 10^8)^2$.",
        r"$= 1.64 \times 10^{-13}$ J (1.02 MeV).",
    ])]),
    D("particle-interactions", [
        r"Four fundamental interactions: strong, weak, electromagnetic, gravity. Exchange particles: gluons/pions (strong), W$^{\pm}$ bosons (weak), virtual photons (electromagnetic).",
        r"Hadrons (feel the strong force): baryons (three quarks, baryon number +1 – proton uud, neutron udd) and mesons (quark–antiquark – pions, kaons). Leptons do not feel the strong force: electron, muon, neutrinos; lepton number conserved separately for electron and muon families.",
        r"Conservation in interactions: charge, baryon number and lepton number always; strangeness is conserved in strong interactions but can change by ±1 in weak interactions.",
        r"Feynman diagrams: beta-minus decay (d → u with W$^-$ → e$^-$ + $\bar\nu_e$), electron capture (p + e$^-$ → n + $\nu_e$ via W$^+$).",
    ], [(r"Show whether $p + p \to p + p + \pi^0$ is allowed (3)", [
        r"Charge: $+1 + 1 = +1 + 1 + 0$ – conserved.",
        r"Baryon number: $1 + 1 = 1 + 1 + 0$ – conserved.",
        r"Lepton number: 0 = 0 – conserved, so the interaction is allowed (given enough kinetic energy).",
    ])]),
    D("photoelectric", [
        r"Electrons are emitted from a metal surface when light above the threshold frequency shines on it. One photon interacts with one electron; $hf = \phi + E_{k(max)}$.",
        r"Wave theory failures: emission is instantaneous; a threshold frequency exists; intensity affects the number of electrons, not their maximum kinetic energy.",
        r"Stopping potential: $eV_s = E_{k(max)}$. Graph of $E_{k(max)}$ against $f$ is a straight line of gradient $h$ and intercept $-\phi$.",
        r"Electron volt: 1 eV = $1.60 \times 10^{-19}$ J.",
    ], [(r"Light of wavelength 400 nm falls on a metal with work function 2.3 eV. Find the maximum kinetic energy of the photoelectrons (3)", [
        r"$E = hc/\lambda = 6.63 \times 10^{-34} \times 3.00 \times 10^8/400 \times 10^{-9} = 4.97 \times 10^{-19}$ J.",
        r"$\phi = 2.3 \times 1.60 \times 10^{-19} = 3.68 \times 10^{-19}$ J.",
        r"$E_{k(max)} = 1.29 \times 10^{-19}$ J ≈ 0.81 eV.",
    ])]),
    D("energy-levels", [
        r"Electrons in atoms exist in discrete energy levels. Excitation: an electron moves up a level by absorbing exactly the right energy (photon or collision). Ionisation: removal of an electron.",
        r"De-excitation: photon emitted with $hf = E_1 - E_2$, giving line spectra. Fluorescent tubes: mercury atoms are excited by electrons, emit UV, which the phosphor coating absorbs and re-emits as visible light.",
        r"Wave–particle duality: electron diffraction shows electrons behave as waves; de Broglie wavelength $\lambda = h/mv$.",
    ], [(r"An electron moves from −3.4 eV to −13.6 eV. Find the wavelength of the photon emitted (3)", [
        r"$\Delta E = 10.2$ eV $= 1.63 \times 10^{-18}$ J.",
        r"$\lambda = hc/\Delta E = 1.99 \times 10^{-25}/1.63 \times 10^{-18}$.",
        r"$= 1.22 \times 10^{-7}$ m (122 nm, UV).",
    ])]),
    D("progressive-waves", [
        r"Transverse waves: oscillations perpendicular to the direction of energy transfer (EM waves); longitudinal: parallel (sound) with compressions and rarefactions.",
        r"Polarisation is evidence that a wave is transverse; applications: polaroid sunglasses reduce glare, aerials must be aligned with the plane of the transmitted wave.",
        r"Phase difference in radians: $2\pi d/\lambda$; in phase means a whole number of wavelengths apart.",
    ], []),
    D("stationary-waves", [
        r"Formed by the superposition of two progressive waves of the same frequency travelling in opposite directions. Nodes: zero amplitude; antinodes: maximum amplitude; node-to-node distance is $\lambda/2$.",
        r"Differences from progressive waves: no net energy transfer; points between adjacent nodes oscillate in phase; amplitude varies along the wave.",
        r"First harmonic on a string: $\lambda = 2l$, $f = \frac{1}{2l}\sqrt{T/\mu}$; harmonics are whole-number multiples.",
        r"Microwaves reflected from a metal plate and sound in pipes also form stationary waves.",
    ], []),
    D("interference", [
        r"Coherent sources: same frequency and constant phase difference. Path difference $n\lambda$ gives constructive interference; $(n + \tfrac12)\lambda$ gives destructive.",
        r"Young's double slit: $w = \lambda D/s$. Laser light is monochromatic and coherent; safety – never look into the beam.",
        r"White light: a central white fringe with coloured fringes either side.",
        r"Diffraction grating: $d\sin\theta = n\lambda$; maximum order when $\sin\theta = 1$. Used in spectroscopy.",
        r"Single-slit diffraction: central maximum twice the width of the others; narrower slit or longer wavelength gives a wider pattern.",
    ], [(r"A grating with 300 lines per mm is lit by 600 nm light. Find the highest order visible (2)", [
        r"$d = 1/300\,000 = 3.33 \times 10^{-6}$ m.",
        r"$n_{max} = d/\lambda = 3.33 \times 10^{-6}/600 \times 10^{-9} = 5.6$, so the highest order is 5.",
    ])]),
    D("refraction", [
        r"Refractive index $n = c/c_s$. Snell's law $n_1 \sin\theta_1 = n_2 \sin\theta_2$.",
        r"Total internal reflection: when the angle of incidence exceeds the critical angle, going from a higher to a lower refractive index.",
        r"Optical fibres: a core with higher $n$ than the cladding; cladding protects the core and prevents crossover. Material dispersion (different wavelengths travel at different speeds) and modal dispersion (different paths) cause pulse broadening; fixed by monochromatic light and narrow cores.",
    ], []),
    D("vectors-moments", [
        r"Resolve forces into perpendicular components: $F\cos\theta$ and $F\sin\theta$. Equilibrium: resultant force zero and resultant moment zero.",
        r"Moment = force × perpendicular distance from the pivot. Couple: a pair of equal, opposite, parallel forces; moment = force × perpendicular distance between them.",
        r"Centre of mass: the point where the weight acts; for a uniform object, at its geometric centre.",
    ], []),
    D("motion-projectiles", [
        r"SUVAT: $v = u + at$, $s = \frac{(u+v)}{2}t$, $s = ut + \tfrac12at^2$, $v^2 = u^2 + 2as$ – only for uniform acceleration.",
        r"Graphs: gradient of displacement–time is velocity; gradient of velocity–time is acceleration; area under velocity–time is displacement.",
        r"Projectiles: horizontal and vertical motion are independent; horizontal velocity constant (no air resistance); vertical acceleration $g$.",
        r"Air resistance: reduces range and maximum height; the path is no longer symmetrical.",
        r"Terminal velocity: drag increases with speed until it equals weight; resultant force zero.",
    ], [(r"A ball is kicked at 20 m s$^{-1}$ at 30° to the horizontal. Find its range on level ground (4)", [
        r"Vertical: $u_v = 20\sin 30° = 10$ m s$^{-1}$; time of flight $t = 2u_v/g = 2.04$ s.",
        r"Horizontal: $u_h = 20\cos 30° = 17.3$ m s$^{-1}$.",
        r"Range $= 17.3 \times 2.04 = 35$ m.",
    ])]),
    D("newtons-laws", [
        r"Newton's first law: no resultant force means constant velocity; second law: $F = ma$ (or $F = \Delta(mv)/\Delta t$); third law: equal and opposite forces on different bodies, of the same type.",
        r"Momentum is conserved in all collisions when no external forces act; kinetic energy is conserved only in elastic collisions.",
        r"Impulse $= F\Delta t = \Delta(mv)$ = area under a force–time graph. Safety features (crumple zones, airbags) increase contact time to reduce force.",
    ], [(r"A 0.15 kg ball at 20 m s$^{-1}$ is hit back at 30 m s$^{-1}$. Contact time 5.0 ms. Find the average force (3)", [
        r"$\Delta p = 0.15 \times (30 - (-20)) = 7.5$ kg m s$^{-1}$.",
        r"$F = \Delta p/\Delta t = 7.5/5.0 \times 10^{-3}$.",
        r"$= 1500$ N.",
    ])]),
    D("work-energy", [
        r"Work done = $Fs\cos\theta$; power = work/time = $Fv$; efficiency = useful output/input.",
        r"Conservation of energy: $mg\Delta h = \tfrac12mv^2$ when no energy is lost.",
    ], []),
    D("materials", [
        r"Density $\rho = m/V$. Hooke's law $F = k\Delta L$ up to the limit of proportionality. Elastic strain energy = area under force–extension graph $= \tfrac12F\Delta L$.",
        r"Stress = $F/A$; strain = $\Delta L/L$; Young modulus $E$ = stress/strain. Breaking stress; brittle and ductile materials; plastic deformation.",
        r"Loading and unloading curves: rubber shows hysteresis; metals stretched beyond the elastic limit show permanent extension.",
        r"Determining the Young modulus: long thin wire, micrometer for diameter at several points, add masses, measure extension with a vernier scale; plot stress against strain.",
    ], []),
    D("current-resistance", [
        r"Current $I = \Delta Q/\Delta t$; p.d. $V = W/Q$; resistance $R = V/I$. Ohm's law: $I \propto V$ at constant temperature.",
        r"I–V characteristics: ohmic conductor (straight line), filament lamp (curve – resistance rises with temperature), semiconductor diode (conducts in forward bias above about 0.6 V).",
        r"Resistivity $\rho = RA/L$. Thermistor (NTC): resistance falls as temperature rises. LDR: resistance falls as light intensity rises. Superconductors: zero resistance below the critical temperature; used in power cables and strong magnets.",
    ], []),
    D("circuits", [
        r"Series: same current; p.d.s add; $R_T = R_1 + R_2 + \ldots$. Parallel: same p.d.; currents add; $1/R_T = 1/R_1 + 1/R_2 + \ldots$.",
        r"Kirchhoff's laws: current law (conservation of charge) and voltage law (conservation of energy).",
        r"Potential dividers: $V_{out} = V_{in} \times R_2/(R_1 + R_2)$; with a thermistor or LDR the output changes with temperature or light.",
    ], []),
    D("emf-internal-resistance", [
        r"EMF $\varepsilon$ = energy transferred per coulomb by the source; terminal p.d. $V = \varepsilon - Ir$; $\varepsilon = I(R + r)$.",
        r"Graph of $V$ against $I$: gradient $-r$, intercept $\varepsilon$.",
        r"Lost volts $= Ir$ increase with current; a high internal resistance is a safety feature for high-voltage supplies.",
    ], [(r"A cell of EMF 1.5 V and internal resistance 0.50 Ω drives a current through a 2.5 Ω resistor. Find the terminal p.d. (3)", [
        r"$I = \varepsilon/(R + r) = 1.5/3.0 = 0.50$ A.",
        r"Terminal p.d. $V = IR = 0.50 \times 2.5$.",
        r"$= 1.25$ V.",
    ])]),
]
