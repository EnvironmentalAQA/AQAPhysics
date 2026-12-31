"""Fuller revision notes for the 7408 Paper 3B options (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"
N = Note

NOTES = [
    N("telescopes", [
        ("Exam detail", [
            r"Astronomical refracting telescope in normal adjustment: final image at infinity; the objective's focal point coincides with the eyepiece's; angular magnification $M = f_o/f_e = \alpha/\beta$ (angles subtended).",
            r"Cassegrain reflector: concave primary, convex secondary; no chromatic aberration; less spherical aberration with parabolic mirrors.",
            r"Chromatic aberration (lenses refract different wavelengths by different amounts – coloured fringes); spherical aberration (rays at the edges focus closer).",
            r"Reflectors are preferred for large telescopes: mirrors can be supported from behind, are lighter and can be segmented; no absorption of light in glass.",
            r"Resolving power: Rayleigh criterion $\theta \approx \lambda/D$. Collecting power ∝ $D^2$.",
            r"CCD vs eye: quantum efficiency (~80% vs ~1%), detectable wavelengths, resolution, convenience.",
            r"Non-optical telescopes: radio (large dishes, interferometry), IR, UV, X-ray (space-based because of atmospheric absorption).",
        ]),
        (W, [
            r"Rayleigh criterion: 'two objects are just resolved when the centre of the diffraction pattern of one coincides with the first minimum of the other'.",
            r"Ray diagram in normal adjustment: parallel rays enter, converge at the shared focal point, leave parallel at a larger angle.",
        ]),
    ], mistakes=[r"Saying reflectors have no spherical aberration (only parabolic mirrors avoid it)."]),

    N("stars", [
        ("Exam detail", [
            r"Apparent magnitude $m$ (Hipparcos scale, brighter = lower); absolute magnitude $M$ = apparent magnitude at 10 pc; $m - M = 5\log(d/10)$.",
            r"Parsec: distance at which 1 AU subtends 1 arcsecond; light-year.",
            r"Black body: Wien's law $\lambda_{max}T = 2.9 \times 10^{-3}$ m K; Stefan's law $P = \sigma AT^4$.",
            r"Spectral classes OBAFGKM (temperature from hottest), with Balmer hydrogen lines strongest in A stars.",
            r"Hertzsprung–Russell diagram: main sequence, giants, supergiants, white dwarfs; evolution of the Sun.",
            r"Supernovae (type Ia as standard candles), neutron stars, black holes (Schwarzschild radius $R_s = 2GM/c^2$).",
        ]),
        (W, [
            r"Comparing two stars: use Stefan's law for power and Wien's law for temperature, and show the ratio clearly.",
        ]),
    ]),

    N("cosmology", [
        ("Exam detail", [
            r"Doppler effect: $\frac{\Delta f}{f} = -\frac{\Delta\lambda}{\lambda} = \frac{v}{c}$; red shift $z = -v/c$ (in these formulae $v$ is positive towards you, so a receding galaxy has $z>0$).",
            r"Hubble's law $v = Hd$; age of the universe ≈ $1/H$. Evidence for the Big Bang: Hubble's law, cosmic microwave background radiation, relative abundance of hydrogen and helium.",
            r"Dark energy and the accelerating expansion (type Ia supernovae).",
            r"Quasars: very powerful, very distant active galactic nuclei.",
            r"Exoplanets: radial velocity method and transit method.",
        ]),
        (W, [
            r"CMB: 'microwave radiation from all directions, corresponding to a black-body temperature of about 2.7 K, the cooled remnant of radiation from the early universe'.",
        ]),
    ]),

    N("eye-ear", [
        ("Exam detail", [
            r"Eye as an optical system: lens power $P = 1/f$; near point and far point; defects – myopia (corrected by diverging lens), hypermetropia (converging lens), astigmatism (cylindrical lens).",
            r"Rods and cones; spectral response; spatial resolution.",
            r"Ear: outer, middle and inner ear; ossicles amplify pressure; threshold of hearing $I_0 = 1.0 \times 10^{-12}$ W m$^{-2}$; intensity level in dB = $10\log(I/I_0)$; equal loudness curves; hearing loss with age and noise.",
            r"ECG: waveforms and what they show.",
        ]),
        (W, [
            r"Use $I_0$ only for sound intensity level – not for X-ray intensity questions.",
        ]),
    ]),

    N("medical-imaging", [
        ("Exam detail", [
            r"Ultrasound: piezoelectric transducer; acoustic impedance $Z = \rho c$; reflected fraction $\frac{(Z_2 - Z_1)^2}{(Z_2 + Z_1)^2}$; coupling gel removes air layer; A-scans and B-scans.",
            r"Endoscopy: coherent and non-coherent fibre bundles; keyhole surgery.",
            r"X-rays: production, attenuation $I = I_0e^{-\mu x}$, mass attenuation coefficient, contrast media (barium, iodine), CT scans, image intensifiers.",
        ]),
        (W, [
            r"Explain why gel is needed: 'air has a very different acoustic impedance from skin, so almost all ultrasound would be reflected'.",
        ]),
    ]),

    N("radionuclide-imaging", [
        ("Exam detail", [
            r"Physical, biological and effective half-life: $1/T_E = 1/T_B + 1/T_P$.",
            r"Gamma camera: collimator, scintillator, photomultiplier tubes. PET scans.",
            r"Technetium-99m: suitable because γ-only, 6-hour half-life, easily prepared.",
            r"Radiotherapy and gamma knife.",
        ]),
        (W, [
            r"Choose a radionuclide by half-life, radiation type and chemical properties.",
        ]),
    ]),

    N("rotational-dynamics", [
        ("Exam detail", [
            r"Moment of inertia $I = \Sigma mr^2$; rotational KE $\frac{1}{2}I\omega^2$; torque $T = I\alpha$; angular momentum $I\omega$ conserved; work done $T\theta$; power $T\omega$.",
            r"Flywheels: store energy; smooth torque; regenerative braking.",
        ]),
        (W, [
            r"Analogy table: $F \leftrightarrow T$, $m \leftrightarrow I$, $v \leftrightarrow \omega$; use it to check equations.",
        ]),
    ]),

    N("thermodynamics-engines", [
        ("Exam detail", [
            r"First law: $Q = \Delta U + W$. Isothermal ($pV$ constant), adiabatic ($pV^\gamma$ constant), constant pressure ($W = p\Delta V$).",
            r"p–V diagrams; work done = area enclosed by a cycle. Four-stroke petrol and diesel engines; indicator diagrams.",
            r"Second law: a heat engine must reject heat; maximum efficiency $(T_H - T_C)/T_H$. Heat pumps and refrigerators: coefficient of performance.",
        ]),
        (W, [
            r"Identify each process on a p–V diagram and state where heat is absorbed or rejected.",
        ]),
    ]),

    N("discovery-electron", [
        ("Exam detail", [
            r"Cathode rays: thermionic emission; specific charge $e/m$ by Thomson's crossed fields ($v = E/B$).",
            r"Millikan's oil drop: stationary drop $QV/d = mg$; charge quantised in multiples of $e$.",
        ]),
        (W, [
            r"Explain why the specific charge of the electron was significant: it was about 1800 times greater than that of the hydrogen ion.",
        ]),
    ]),

    N("wave-particle", [
        ("Exam detail", [
            r"Newton's corpuscular theory vs Huygens' wave theory; Young's experiment supported waves.",
            r"Maxwell's EM waves; Hertz's discovery of radio waves.",
            r"Photoelectric effect and Einstein; de Broglie's hypothesis; electron diffraction; electron microscopes (TEM, STM).",
        ]),
        (W, [
            r"Explain what electron diffraction shows and what particles alone would show.",
        ]),
    ]),

    N("relativity", [
        ("Exam detail", [
            r"Michelson–Morley experiment: null result – no aether.",
            r"Einstein's postulates: physics laws are the same in all inertial frames; the speed of light is the same for all observers.",
            r"Time dilation $t = \frac{t_0}{\sqrt{1 - v^2/c^2}}$ (muon decay evidence); length contraction; relativistic mass and energy.",
        ]),
        (W, [
            r"Identify the proper time (measured in the frame where the events happen at the same place).",
        ]),
    ]),

    N("semiconductors-signals", [
        ("Exam detail", [
            r"MOSFETs, Zener diodes, photodiodes, Hall effect sensors; resonant circuits $f_0 = 1/(2\pi\sqrt{LC})$.",
        ]),
        (W, [
            r"Explain uses with the device characteristics.",
        ]),
    ]),

    N("op-amps", [
        ("Exam detail", [
            r"Ideal op-amp: infinite open-loop gain and input resistance, zero output resistance. Comparator, inverting ($-R_f/R_{in}$), non-inverting ($1 + R_f/R_1$), summing amplifiers.",
        ]),
        (W, [
            r"Use the virtual earth idea for inverting amplifiers.",
        ]),
    ]),

    N("digital-communication", [
        ("Exam detail", [
            r"Logic gates and truth tables; sequential logic; analogue-to-digital conversion (sampling rate at least twice the highest frequency); bandwidth; AM and FM; time-division multiplexing.",
        ]),
        (W, [
            r"Sampling: state the Nyquist condition in words.",
        ]),
    ]),
]
