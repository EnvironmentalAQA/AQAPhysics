"""In-depth notes, part 2 (further mechanics, thermal, fields, nuclear) and the options."""
from bank.notes_y_core1 import D

NOTES = [
    D("circular-motion", [
        r"Angular speed $\omega = v/r = 2\pi f$. Centripetal acceleration $a = v^2/r = \omega^2 r$ towards the centre; centripetal force $F = mv^2/r = m\omega^2 r$.",
        r"The centripetal force is not a separate force: it is provided by tension, friction, gravity or a normal reaction. No work is done because the force is perpendicular to the velocity.",
        r"Vertical circles: at the top $T + mg = mv^2/r$ (tension least); at the bottom $T - mg = mv^2/r$ (tension greatest).",
    ], [(r"A 0.20 kg mass on a 0.50 m string moves in a horizontal circle at 3.0 rev s$^{-1}$. Find the tension (3)", [
        r"$\omega = 2\pi \times 3.0 = 18.8$ rad s$^{-1}$.",
        r"$F = m\omega^2 r = 0.20 \times 18.85^2 \times 0.50$.",
        r"$= 36$ N.",
    ])]),
    D("shm", [
        r"SHM: acceleration proportional to displacement and directed towards equilibrium, $a = -\omega^2 x$. Solutions $x = A\cos\omega t$; $v = \pm\omega\sqrt{A^2 - x^2}$; $a_{max} = \omega^2A$; $v_{max} = \omega A$.",
        r"Mass–spring: $T = 2\pi\sqrt{m/k}$. Simple pendulum (small angles): $T = 2\pi\sqrt{l/g}$.",
        r"Energy: kinetic and potential energy interchange; total constant without damping.",
        r"Damping: light (amplitude decays gradually), critical (returns to equilibrium in the shortest time without oscillating – car suspension), heavy (slow return).",
        r"Forced oscillations and resonance: amplitude is maximum when the driving frequency equals the natural frequency; more damping lowers and broadens the peak and shifts it slightly lower.",
    ], [(r"Describe and explain how the amplitude of a forced oscillator changes with driving frequency and damping (6)", [
        r"At low driving frequencies amplitude is small and the oscillator is in phase with the driver.",
        r"As the driving frequency approaches the natural frequency, amplitude increases sharply – resonance – and the phase difference is $\pi/2$.",
        r"Above resonance amplitude falls and the oscillator lags by up to $\pi$.",
        r"Increased damping reduces the maximum amplitude, broadens the peak and shifts it slightly below the natural frequency.",
        r"Examples: Tacoma Narrows bridge, Millennium Bridge, musical instruments, MRI.",
    ])]),
    D("thermal-energy", [
        r"Internal energy: sum of the random kinetic and potential energies of the particles. Specific heat capacity: $Q = mc\Delta\theta$. Specific latent heat: $Q = ml$.",
        r"During a change of state, temperature is constant because energy increases potential energy (breaking bonds), not kinetic energy.",
        r"Method of mixtures: energy lost by the hot object = energy gained by the cold object.",
    ], []),
    D("ideal-gases", [
        r"Gas laws: Boyle ($pV$ constant at constant $T$), Charles ($V/T$ constant), pressure law ($p/T$ constant). Absolute zero: 0 K = −273 °C.",
        r"Ideal gas equation: $pV = nRT = NkT$. Work done by a gas $= p\Delta V$.",
        r"Kinetic theory assumptions: large number of molecules, random motion, elastic collisions, negligible volume, no intermolecular forces except during collisions, collision time negligible.",
        r"Derivation outline: change of momentum per collision $2mu$; rate of collisions $u/2l$; force $= mu^2/l$; sum over molecules and directions gives $pV = \tfrac13Nm(c_{rms})^2$.",
        r"Mean kinetic energy $\tfrac12m(c_{rms})^2 = \tfrac32kT$.",
    ], []),
    D("gravitational-fields", [
        r"Newton's law: $F = Gm_1m_2/r^2$. Field strength $g = F/m = GM/r^2$ (radial field). Potential $V = -GM/r$; work done to move a mass $= m\Delta V$.",
        r"Equipotentials are perpendicular to field lines; no work is done moving along them.",
        r"Orbits: $GMm/r^2 = mv^2/r$ gives $T^2 = (4\pi^2/GM)r^3$ (Kepler's third law). Escape velocity $v = \sqrt{2GM/r}$.",
        r"Geostationary orbit: period 24 h, above the equator, moving in the same direction as Earth's rotation, radius about 42,000 km. Low-orbit satellites used for imaging and monitoring.",
    ], [(r"Find the radius of a geostationary orbit. $M_E = 6.0 \times 10^{24}$ kg (3)", [
        r"$r^3 = GMT^2/4\pi^2 = 6.67 \times 10^{-11} \times 6.0 \times 10^{24} \times (86400)^2/4\pi^2$.",
        r"$r^3 = 7.57 \times 10^{22}$ m$^3$.",
        r"$r = 4.2 \times 10^7$ m.",
    ])]),
    D("electric-fields", [
        r"Coulomb's law: $F = Q_1Q_2/4\pi\varepsilon_0r^2$. Field strength $E = F/Q$; radial $E = Q/4\pi\varepsilon_0r^2$; uniform $E = V/d$.",
        r"Potential $V = Q/4\pi\varepsilon_0r$. Charged particle in a uniform field follows a parabolic path, like a projectile.",
        r"Comparison with gravity: both inverse square; gravity always attractive; electric forces can attract or repel; gravity much weaker.",
    ], []),
    D("capacitors", [
        r"Capacitance $C = Q/V$. Energy stored $E = \tfrac12QV = \tfrac12CV^2 = \tfrac12Q^2/C$ = area under a $Q$–$V$ graph.",
        r"Parallel-plate capacitor: $C = A\varepsilon_0\varepsilon_r/d$. Dielectric: polar molecules align with the field and reduce the field between the plates, increasing capacitance.",
        r"Discharge: $Q = Q_0e^{-t/RC}$; time constant $RC$ – the time to fall to 37%. Charging: $V = V_0(1 - e^{-t/RC})$.",
        r"Experimental: plot $\ln V$ against $t$; gradient $= -1/RC$.",
    ], []),
    D("magnetic-fields", [
        r"Force on a current-carrying wire: $F = BIl$ (Fleming's left-hand rule). Force on a moving charge: $F = BQv$, giving circular motion of radius $r = mv/BQ$.",
        r"Cyclotron: particles accelerated by an alternating p.d. across the gap and kept in a spiral by a magnetic field; frequency $f = BQ/2\pi m$.",
    ], []),
    D("electromagnetic-induction", [
        r"Magnetic flux $\Phi = BA$; flux linkage $N\Phi$. Faraday's law: induced EMF = rate of change of flux linkage. Lenz's law: the induced current opposes the change producing it.",
        r"Rotating coil EMF $\varepsilon = BAN\omega\sin\omega t$.",
        r"Alternating current: $V_{rms} = V_0/\sqrt2$. Oscilloscope: measure peak voltage and period.",
        r"Transformers: $N_s/N_p = V_s/V_p$; efficiency losses from eddy currents (laminated core), resistance of coils, hysteresis; high-voltage transmission reduces $I^2R$ losses.",
    ], []),
    D("radioactivity", [
        r"Rutherford scattering: most alpha particles pass through (atom mostly empty space), a few deflected through large angles (small, dense, positive nucleus).",
        r"Alpha: highly ionising, stopped by paper. Beta: moderately ionising, stopped by a few mm of aluminium. Gamma: weakly ionising, reduced by lead; inverse-square law $I = k/x^2$.",
        r"Background radiation: radon, cosmic rays, rocks, medical sources; subtract from readings.",
        r"Decay: $A = \lambda N$; $N = N_0e^{-\lambda t}$; half-life $T_{1/2} = \ln2/\lambda$.",
    ], []),
    D("nuclear-instability", [
        r"N–Z plot: stable nuclei follow a band; neutron-rich nuclei undergo beta-minus; proton-rich undergo beta-plus or electron capture; heavy nuclei alpha.",
        r"Nuclear radius $R = R_0A^{1/3}$; estimated by electron diffraction: first minimum $\sin\theta = 0.61\lambda/R$.",
        r"Nuclear density is constant and very large (about $10^{17}$ kg m$^{-3}$).",
    ], []),
    D("mass-energy", [
        r"$E = mc^2$. Mass defect: the difference between the mass of the nucleus and the total mass of its nucleons. Binding energy: energy needed to separate a nucleus into nucleons.",
        r"Binding energy per nucleon curve peaks at iron-56; fission of heavy nuclei and fusion of light nuclei both release energy.",
        r"Fission reactor: moderator (slows neutrons), control rods (absorb neutrons), coolant (removes heat); critical mass. Safety: shielding, emergency shut-down, waste storage.",
    ], []),
    D("telescopes", [
        r"Astronomical refracting telescope in normal adjustment: angular magnification $M = f_o/f_e$.",
        r"Reflecting telescopes (Cassegrain): avoid chromatic aberration, larger apertures possible.",
        r"Resolving power: $\theta \approx \lambda/D$ (Rayleigh criterion). CCDs have high quantum efficiency (about 80%) compared with the eye.",
    ], []),
    D("stars", [
        r"Apparent magnitude; absolute magnitude; $m - M = 5\log(d/10)$. Black-body radiation: Wien's law $\lambda_{max}T = 2.9 \times 10^{-3}$ m K; Stefan's law $P = \sigma AT^4$.",
        r"Spectral classes OBAFGKM. Hertzsprung–Russell diagram: main sequence, giants, white dwarfs. Supernovae, neutron stars and black holes (Schwarzschild radius $R_s = 2GM/c^2$).",
    ], []),
    D("cosmology", [
        r"Doppler effect: a galaxy receding at speed $v$ has red shift of size $\Delta\lambda/\lambda = v/c$; Hubble's law $v = Hd$; age of the universe ≈ $1/H$.",
        r"Evidence for the Big Bang: cosmic microwave background radiation and the relative abundance of hydrogen and helium.",
        r"Exoplanet detection: radial velocity method and transit method.",
    ], []),
    D("eye-ear", [
        r"Eye: rods and cones, spectral response, spatial resolution. Lens power $P = 1/f$; correcting myopia (diverging lens), hypermetropia (converging lens), astigmatism (cylindrical lens).",
        r"Ear: outer, middle and inner ear. Equal-loudness curves; intensity level in dB = $10\log(I/I_0)$.",
        r"ECG waveform and its features.",
    ], []),
    D("medical-imaging", [
        r"Ultrasound: piezoelectric transducers; acoustic impedance $Z = \rho c$; intensity reflection coefficient. A-scans and B-scans.",
        r"Endoscopy: coherent and incoherent fibre bundles.",
        r"X-ray: attenuation $I = I_0e^{-\mu x}$; contrast media; CT scanning.",
    ], []),
    D("radionuclide-imaging", [
        r"Technetium-99m: short half-life (6 h), gamma emitter. Gamma camera: collimator, scintillator, photomultiplier tubes. PET scanning.",
        r"Radiotherapy: external beam and internal sources.",
    ], []),
    D("rotational-dynamics", [
        r"Moment of inertia $I = \Sigma mr^2$. Torque $T = I\alpha$. Angular momentum $I\omega$ conserved without external torque. Rotational kinetic energy $\tfrac12I\omega^2$. Power $= T\omega$.",
    ], []),
    D("thermodynamics-engines", [
        r"First law: $Q = \Delta U + W$. Isothermal ($pV$ constant), adiabatic ($pV^\gamma$ constant). Work done = area under a $p$–$V$ graph.",
        r"Heat engine efficiency: $W/Q_H$; maximum theoretical efficiency $(T_H - T_C)/T_H$. Heat pumps and refrigerators: coefficient of performance.",
    ], []),
    D("discovery-electron", [
        r"Cathode rays: thermionic emission; specific charge measured by Thomson using crossed fields; Millikan's oil-drop experiment showed quantised charge.",
    ], []),
    D("wave-particle", [
        r"Newton's corpuscular theory and Huygens' wave theory; Young's double slit supported wave theory. Photoelectric effect and electron diffraction show duality. Electron microscopes.",
    ], []),
    D("relativity", [
        r"Postulates: laws of physics same in all inertial frames; speed of light constant. Michelson–Morley null result. Time dilation $t = t_0/\sqrt{1 - v^2/c^2}$; length contraction $l = l_0\sqrt{1 - v^2/c^2}$; muon decay evidence.",
    ], []),
    D("semiconductors-signals", [
        r"MOSFETs, Zener diodes, photodiodes, Hall effect sensors. Resonant circuits $f_0 = 1/2\pi\sqrt{LC}$.",
    ], []),
    D("op-amps", [
        r"Ideal op-amp: infinite open-loop gain and input resistance, zero output resistance. Inverting amplifier gain $= -R_f/R_{in}$; non-inverting $1 + R_f/R_1$; summing amplifier; comparator.",
    ], []),
    D("digital-communication", [
        r"Combinational logic, sequential logic (counters, latches), analogue-to-digital conversion, sampling rate (Nyquist: at least twice the highest frequency), bandwidth, multiplexing.",
    ], []),
]
