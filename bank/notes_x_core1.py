"""Fuller revision notes for 7408 sections 1–4 (measurements, particles, waves, mechanics and materials).

build.py merges these after notes_phys.py.  'How to word it for the marks' follows AQA mark schemes and
examiners' reports: definitions word for word, every calculation with the equation, substitution,
answer to the right significant figures and a unit, and explanations that link cause to effect.
"""
from gen.model import Note

W = "How to word it for the marks"
N = Note

NOTES = [
    N("practical", [
        (W, [
            r"Describe a method as numbered steps: what you measure, with which instrument, how you vary the independent variable, how you keep control variables constant, how many readings and repeats.",
            r"Improve precision by reading over a larger range or timing many oscillations; improve accuracy by removing systematic errors (zero errors, calibration, parallax – read at eye level).",
            r"When asked how a graph tests a relationship: 'if $T^2 \propto l$, the graph of $T^2$ against $l$ is a <b>straight line through the origin</b>'. Both 'straight line' and 'through the origin' are needed for proportionality.",
            r"Gradient from a graph: draw a <b>large triangle</b> (at least half the line), show the readings, and give units of $y$-unit / $x$-unit.",
            r"The 12 required practicals are assessed in Paper 3A and throughout: know the apparatus and the graph for each (e.g. $g$ by free fall, Young modulus, resistivity, emf and internal resistance, $c$ for water, Boyle's law, capacitor discharge, force on a wire, search coil, inverse-square law for gamma).",
        ]),
    ], mistakes=[r"Saying an improvement is 'repeat readings' when a systematic error is the problem.", r"Stating a relationship is proportional when the line does not go through the origin."]),

    N("units", [
        (W, [
            r"Show the working of a unit derivation: write each quantity in base units then simplify, e.g. $\mathrm{J} = \mathrm{N\,m} = \mathrm{kg\,m^2\,s^{-2}}$.",
            r"Estimations: state each assumption with a value, then give the answer to one significant figure or as an order of magnitude.",
            r"Don't confuse N m (moment) with J (energy) when the question asks for a unit of torque or energy – both reduce to kg m$^2$ s$^{-2}$, so read the context.",
        ]),
    ], examples=[(r"Estimate the kinetic energy of a running person.", [r"Assume $m = 70$ kg, $v = 5$ m s$^{-1}$.", r"$E_k = \frac{1}{2}mv^2 = 0.5 \times 70 \times 25 \approx 900$ J ≈ 10$^3$ J."])],
       mistakes=[r"Using N m as the unit for energy (examiners note confusion with moments)."]),

    N("uncertainty", [
        (W, [
            r"Quote the uncertainty in a reading as ± half the resolution for a single reading, or ± half the range for repeated readings.",
            r"Final answers: same number of significant figures as the least precise data (often 2 or 3); the absolute uncertainty to 1 s.f., and the value rounded to the same decimal place.",
            r"Percentage difference from an accepted value tells you about accuracy; compare it with the percentage uncertainty to judge whether the result agrees.",
        ]),
    ], examples=[(r"$d = 0.40 \pm 0.01$ mm. Find the percentage uncertainty in the cross-sectional area $A = \pi d^2/4$.",
                  [r"% uncertainty in $d$ = 0.01/0.40 × 100 = 2.5%.", r"Area depends on $d^2$, so % uncertainty = 2 × 2.5 = 5%."])]),

    N("particles", [
        ("Exam detail", [
            r"Strong nuclear force: attractive up to about 3 fm and repulsive below about 0.5 fm; it acts between nucleons and holds the nucleus together against electrostatic repulsion.",
            r"Unstable nuclei: too many neutrons → β$^-$ decay; too many nucleons → α decay. Evidence for the neutrino: the continuous spread of β particle energies (energy and momentum must be conserved).",
            r"Pair production and annihilation: minimum photon energy for pair production = $2E_0$ (rest energy of the particle); in annihilation two photons are produced moving in opposite directions to conserve momentum.",
        ]),
        (W, [
            r"Specific charge: 'charge ÷ mass', in C kg$^{-1}$ – show $Q$ and $m$ values.",
            r"Neutrino evidence: 'the energy of β particles has a <b>range</b> of values up to a maximum, so another particle (the antineutrino) must carry the remaining energy'.",
            r"Explain nuclear instability in terms of the balance of the strong force and electrostatic repulsion – not orbiting electrons.",
        ]),
    ], examples=[(r"Minimum energy of a photon to produce an electron–positron pair.", [r"$E = 2E_0 = 2 \times 0.511$ MeV = 1.022 MeV.", r"In joules: $1.022 \times 10^6 \times 1.60 \times 10^{-19} = 1.64 \times 10^{-13}$ J."])],
       mistakes=[r"Saying the nucleus is unstable because of electrons.", r"Forgetting that two photons are produced in annihilation."]),

    N("particle-interactions", [
        ("Exam detail", [
            r"Four fundamental interactions: strong, weak, electromagnetic, gravity. Exchange particles: gluon (strong; not required), W$^\pm$ (weak), virtual photon (electromagnetic).",
            r"Classification: <b>hadrons</b> (feel the strong force) – <b>baryons</b> (qqq; proton is the only stable baryon) and <b>mesons</b> (q$\bar{q}$; pions, kaons); <b>leptons</b> (electron, muon, neutrinos – do not feel the strong force).",
            r"Conservation laws: charge, baryon number, lepton number (electron and muon separately), energy and momentum always; strangeness conserved in strong interactions but can change by 0 or ±1 in weak interactions.",
            r"Quarks: up (+2/3), down (−1/3), strange (−1/3, strangeness −1). Proton uud, neutron udd. β$^-$ decay: d → u + e$^-$ + $\bar{\nu}_e$.",
            r"Kaons are produced by the strong interaction and decay by the weak interaction (so they have a relatively long lifetime). Kaons decay into pions; pions are the exchange particle of the strong force between nucleons.",
        ]),
        (W, [
            r"To show whether an interaction is possible, check <b>each</b> conservation law in turn and state which one fails.",
            r"Feynman diagrams: arrows for particles in and out, W boson as a wavy line, time upwards; label every particle.",
            r"Electron capture: p + e$^-$ → n + $\nu_e$ via W$^+$; electron–proton collision via W$^-$.",
        ]),
    ], keys=[(r"Baryon number", r"+1 for baryons, −1 for antibaryons, 0 for mesons and leptons; quarks +1/3.")],
       mistakes=[r"Calling the muon a hadron.", r"Forgetting strangeness can change in weak interactions."]),

    N("photoelectric", [
        ("Exam detail", [
            r"Photons of frequency $f$ have energy $hf$. One photon is absorbed by one electron. If $hf \ge \phi$ (work function), the electron can be emitted; $E_{k(max)} = hf - \phi$.",
            r"Threshold frequency $f_0 = \phi / h$: below it no electrons are emitted however intense the light, because each photon has too little energy.",
            r"Intensity affects the <b>number</b> of photons per second and so the number of electrons per second, not their maximum kinetic energy.",
            r"Stopping potential $V_s$: $eV_s = E_{k(max)}$. Graph of $E_{k(max)}$ against $f$: gradient $h$, $x$-intercept $f_0$, $y$-intercept $-\phi$.",
            r"Wave theory fails because it predicts emission at any frequency with enough intensity and a time delay.",
        ]),
        (W, [
            r"'Each photon transfers <b>all</b> its energy to <b>one</b> electron' – the one-to-one interaction is a common marking point.",
            r"Threshold frequency explanation: 'below $f_0$ the photon energy is less than the work function, so no electrons are emitted <b>regardless of intensity</b>'.",
            r"Work function: 'the <b>minimum</b> energy needed to remove an electron from the <b>surface</b> of the metal'.",
        ]),
    ], examples=[(r"Light of wavelength 400 nm hits a metal with $\phi$ = 2.3 eV. Find $E_{k(max)}$.",
                  [r"$hf = hc/\lambda = (6.63 \times 10^{-34} \times 3.00 \times 10^8)/(400 \times 10^{-9}) = 4.97 \times 10^{-19}$ J.", r"$\phi = 2.3 \times 1.60 \times 10^{-19} = 3.68 \times 10^{-19}$ J.", r"$E_{k(max)} = 1.29 \times 10^{-19}$ J."])],
       mistakes=[r"Confusing stopping potential with work function.", r"Mentioning threshold frequency without explaining it."]),

    N("energy-levels", [
        ("Exam detail", [
            r"Electrons in atoms occupy discrete energy levels. <b>Excitation</b>: an electron moves to a higher level by absorbing a photon of <b>exactly</b> the energy difference, or by collision with an electron of at least that energy (the incoming electron keeps the excess). <b>Ionisation</b>: electron removed completely.",
            r"De-excitation: the electron moves down and emits a photon with $hf = E_1 - E_2$; discrete energies give a <b>line spectrum</b>.",
            r"Fluorescent tube: high-voltage electrons collide with mercury atoms, exciting them; mercury emits UV photons on de-excitation; the phosphor coating absorbs UV and re-emits visible light in smaller steps.",
            r"Electron volt: energy gained by an electron accelerated through 1 V; 1 eV = 1.60 × 10$^{-19}$ J.",
            r"Wave–particle duality: electron diffraction shows electrons behave as waves; de Broglie wavelength $\lambda = h/mv$.",
        ]),
        (W, [
            r"Line spectra: 'each line corresponds to a photon of a <b>specific energy</b>, equal to the <b>difference between two energy levels</b>'.",
            r"For photon absorption stress the exact energy; for electron collision stress 'at least'.",
            r"Electron diffraction is evidence for wave behaviour because diffraction is a wave property; the rings appear because electrons with a de Broglie wavelength comparable to the atomic spacing diffract.",
        ]),
    ], mistakes=[r"Explaining how excitation happens when the question asks about emission.", r"Saying a photon can be partly absorbed."]),

    N("progressive-waves", [
        ("Exam detail", [
            r"Wave speed $c = f\lambda$; frequency $f = 1/T$. Phase difference = $2\pi d / \lambda$ radians (or 360° × $d/\lambda$).",
            r"Transverse waves: oscillation perpendicular to the direction of energy transfer (EM waves, waves on strings). Longitudinal: parallel (sound) – compressions and rarefactions.",
            r"Polarisation: only transverse waves can be polarised; evidence that light is transverse. Applications: polaroid sunglasses reduce glare; TV and radio aerials are aligned with the transmitter's plane of polarisation.",
        ]),
        (W, [
            r"Polarisation: 'oscillations are restricted to <b>one plane</b> containing the direction of travel'.",
            r"Malus-type questions: as one polaroid rotates, intensity varies from maximum to zero every 90°.",
        ]),
    ], keys=[(r"Phase difference", r"$\Delta\phi = \frac{2\pi d}{\lambda}$")]),

    N("stationary-waves", [
        ("Exam detail", [
            r"A stationary wave forms by <b>superposition</b> of two progressive waves of the same frequency (and similar amplitude) travelling in <b>opposite directions</b>.",
            r"Nodes: zero amplitude (destructive interference). Antinodes: maximum amplitude. Adjacent nodes are $\lambda/2$ apart. No energy is transferred along a stationary wave.",
            r"First harmonic on a string: $f = \frac{1}{2l}\sqrt{\frac{T}{\mu}}$. Increasing tension increases frequency; heavier string (larger $\mu$) decreases it.",
            r"Points between adjacent nodes oscillate in phase; points in adjacent loops are in antiphase.",
        ]),
        (W, [
            r"Formation: 'the wave <b>reflects</b> at the end; the incident and reflected waves <b>superpose</b>; where they are always in antiphase, <b>nodes</b> form'.",
            r"Compare with progressive waves: amplitude varies with position; phase is the same within a loop; no net energy transfer.",
        ]),
    ], mistakes=[r"Forgetting that a thinner nylon thread has a lower mass per unit length.", r"Saying nodes are $\lambda$ apart."]),

    N("interference", [
        ("Exam detail", [
            r"Coherent sources: same frequency and a <b>constant phase difference</b>. Path difference $n\lambda$ → constructive; $(n + \frac{1}{2})\lambda$ → destructive.",
            r"Young's double slit: fringe spacing $w = \lambda D / s$. Lasers give monochromatic, coherent light; safety – never look into the beam.",
            r"Single-slit diffraction: central maximum twice the width of the others; narrower slit or longer wavelength → wider pattern; white light gives a white central maximum with coloured fringes.",
            r"Diffraction grating: $d \sin\theta = n\lambda$, $d = 1/N$ (lines per metre); maximum order when $\sin\theta \le 1$. Uses: spectroscopy.",
        ]),
        (W, [
            r"Explain bright fringes: 'waves from the two slits arrive <b>in phase</b> (path difference = whole number of wavelengths), so they interfere <b>constructively</b>'.",
            r"Convert lines per mm to slit separation in m: 300 lines mm$^{-1}$ → $d = 1/(300 \times 10^3) = 3.33 \times 10^{-6}$ m.",
        ]),
    ], examples=[(r"A grating with 500 lines per mm is lit by 600 nm light. Find the highest order.",
                  [r"$d = 1/(5.0 \times 10^5) = 2.0 \times 10^{-6}$ m.", r"$n_{max} = d/\lambda = 2.0 \times 10^{-6} / 6.0 \times 10^{-7} = 3.3$, so the highest order is 3."])],
       mistakes=[r"Confusing lines per mm with slit separation.", r"Saying coherent means 'same phase' instead of a constant phase difference."]),

    N("refraction", [
        ("Exam detail", [
            r"Refractive index $n = c/c_s$; Snell's law $n_1 \sin\theta_1 = n_2 \sin\theta_2$. Critical angle: $\sin\theta_c = n_2/n_1$ (only when light goes from higher to lower $n$).",
            r"Total internal reflection: angle of incidence greater than the critical angle at the boundary with a lower refractive index.",
            r"Optical fibres: high-$n$ core and lower-$n$ <b>cladding</b> (protects the core, keeps TIR, prevents signal crossover). <b>Material dispersion</b> (different wavelengths travel at different speeds) – use monochromatic light. <b>Modal dispersion</b> (different paths) – use a narrow core. Absorption reduces amplitude; dispersion causes pulse broadening; repeaters regenerate signals.",
        ]),
        (W, [
            r"Use 'optical density' or 'refractive index' – not 'density'.",
            r"TIR: state clearly 'the angle of incidence <b>at the core–cladding boundary</b> is greater than the critical angle'.",
        ]),
    ], mistakes=[r"Referring to density rather than refractive index.", r"Not making clear which angle must exceed the critical angle."]),

    N("vectors-moments", [
        ("Exam detail", [
            r"Resolve a vector: components $F\cos\theta$ and $F\sin\theta$. Equilibrium: resultant force zero (closed triangle of forces) and resultant moment zero.",
            r"Moment = force × <b>perpendicular</b> distance from the pivot. Principle of moments: sum of clockwise moments = sum of anticlockwise moments about any point in equilibrium.",
            r"Couple: two equal, opposite, parallel forces; moment = one force × perpendicular distance between them. Centre of mass: point through which weight acts.",
        ]),
        (W, [
            r"State the principle of moments in full, including 'for a body <b>in equilibrium</b>' and 'about <b>any point</b>'.",
            r"Take moments about the point where an unknown force acts to remove it from the equation.",
        ]),
    ], mistakes=[r"Using the distance along a slanted beam instead of the perpendicular distance.", r"Not applying the principle of moments when it is needed."]),

    N("motion-projectiles", [
        ("Exam detail", [
            r"SUVAT for uniform acceleration: $v = u + at$, $s = \frac{(u+v)t}{2}$, $s = ut + \frac{1}{2}at^2$, $v^2 = u^2 + 2as$.",
            r"Displacement–time gradient = velocity; velocity–time gradient = acceleration; area under $v$–$t$ = displacement; area under $a$–$t$ = change in velocity.",
            r"Projectiles: horizontal velocity constant (ignoring air resistance), vertical acceleration $g$; the two components are independent; the time of flight links them.",
            r"Air resistance reduces the range and maximum height and makes the path asymmetric. Terminal speed: drag equals weight, so resultant force and acceleration are zero.",
        ]),
        (W, [
            r"Terminal velocity explanation: 'as speed increases, <b>drag increases</b>, so the <b>resultant force decreases</b> and the acceleration decreases until drag = weight, when acceleration is zero'.",
            r"Use cosine for the horizontal component and sine for the vertical (when the angle is to the horizontal).",
        ]),
    ], examples=[(r"A ball is thrown horizontally at 12 m s$^{-1}$ from a 20 m cliff. How far from the base does it land?",
                  [r"Vertical: $s = \frac{1}{2}gt^2$ → $t = \sqrt{2 \times 20 / 9.81} = 2.02$ s.", r"Horizontal: $x = 12 \times 2.02 = 24$ m."])]),

    N("newtons-laws", [
        ("Exam detail", [
            r"Newton's second law: $F = \frac{\Delta(mv)}{\Delta t}$; for constant mass $F = ma$. Third law: forces in a pair act on <b>different</b> bodies, are equal and opposite, and of the same type.",
            r"Momentum $p = mv$ is conserved in any collision if no external forces act. Elastic collisions also conserve kinetic energy; inelastic collisions do not.",
            r"Impulse = $F\Delta t$ = change in momentum = area under a force–time graph. Safety features (crumple zones, airbags) increase the time of impact, reducing the force.",
        ]),
        (W, [
            r"Safety features: 'increase the <b>time</b> over which momentum changes, so the <b>rate of change of momentum</b> (force) is smaller'.",
            r"Impulse is the change in momentum of <b>one</b> body – not the difference between the final momenta of two trucks.",
            r"Newton's third law pair: name both forces and the bodies they act on (e.g. Earth pulls the ball, ball pulls the Earth).",
        ]),
    ], examples=[(r"A 0.15 kg ball hits a wall at 20 m s$^{-1}$ and rebounds at 15 m s$^{-1}$ in 0.050 s. Find the mean force.",
                  [r"$\Delta p = 0.15 \times (15 - (-20)) = 5.25$ kg m s$^{-1}$.", r"$F = 5.25 / 0.050 = 105$ N ≈ 110 N."])],
       mistakes=[r"Leaving out the change of direction (sign) in momentum changes.", r"Using sine instead of cosine when resolving momentum."]),

    N("work-energy", [
        ("Exam detail", [
            r"Work done $W = Fs\cos\theta$; power $P = \frac{\Delta W}{\Delta t} = Fv$. Efficiency = useful output ÷ input (power or energy) × 100%.",
            r"$E_k = \frac{1}{2}mv^2$; $\Delta E_p = mg\Delta h$. In the absence of resistive forces, loss of $E_p$ = gain of $E_k$.",
            r"Work done against friction is dissipated as thermal energy.",
        ]),
        (W, [
            r"Efficiency questions: identify which value is useful output and which is input before dividing; apply percentages as decimals (4.0% → 0.040).",
            r"State energy conservation explicitly: 'loss in GPE = gain in KE + work done against air resistance'.",
        ]),
    ], examples=[(r"A motor lifts 50 kg through 12 m in 8.0 s. Input power 1.2 kW. Efficiency?",
                  [r"Useful power = $mgh/t = 50 \times 9.81 \times 12 / 8.0 = 736$ W.", r"Efficiency = 736/1200 = 0.61 = 61%."])],
       mistakes=[r"Dealing with an efficiency percentage incorrectly (multiplying instead of dividing)."]),

    N("materials", [
        ("Exam detail", [
            r"Density $\rho = m/V$. Hooke's law $F = k\Delta L$ up to the limit of proportionality. Springs in series: $1/k = 1/k_1 + 1/k_2$; parallel: $k = k_1 + k_2$.",
            r"Tensile stress = $F/A$; tensile strain = $\Delta L / L$ (no units); Young modulus $E = \frac{FL}{A\Delta L}$ = gradient of the stress–strain graph in the linear region.",
            r"Elastic strain energy = area under the force–extension graph = $\frac{1}{2}F\Delta L$ (in the Hooke's law region). Energy stored per unit volume = $\frac{1}{2}$ × stress × strain.",
            r"Elastic deformation: returns to its original shape when the load is removed. Plastic: permanent extension. Breaking stress (ultimate tensile stress) is not the same as the Young modulus.",
            r"Brittle materials (glass) fracture with no plastic deformation; ductile (copper) can be drawn into wires.",
            r"Loading and unloading curves: area between them = energy dissipated (e.g. rubber, hysteresis).",
        ]),
        (W, [
            r"Required practical (Young modulus): long thin wire, micrometer for diameter at several points (mean), vernier/marker for extension, small loads, plot stress against strain.",
            r"Give the definition of the Young modulus as 'tensile stress ÷ tensile strain' and note strain has no units.",
        ]),
    ], mistakes=[r"Treating breaking stress and Young modulus as the same quantity.", r"Saying 'no increase in strain' beyond the linear region instead of 'not proportional'."]),
]
