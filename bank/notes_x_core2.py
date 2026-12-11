"""Fuller revision notes for 7408 sections 5–8 (electricity, further mechanics, thermal, fields, nuclear) (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"
N = Note

NOTES = [
    N("current-resistance", [
        ("Exam detail", [
            r"Current $I = \Delta Q/\Delta t$; potential difference $V = W/Q$ (energy transferred per unit charge); resistance $R = V/I$.",
            r"Ohm's law: $I \propto V$ for a conductor at constant temperature. $I$–$V$ characteristics: ohmic conductor (straight line through origin), filament lamp (curve – resistance increases as temperature rises), diode (current only above about 0.6 V forward bias).",
            r"Resistivity $\rho = RA/L$. For metals, resistance increases with temperature (more lattice vibrations). NTC thermistor: resistance decreases as temperature rises (more charge carriers released).",
            r"Superconductors: zero resistivity below the critical temperature; uses – strong magnetic fields (MRI), power cables with no energy loss.",
        ]),
        (W, [
            r"Filament lamp: 'as current increases, the filament's <b>temperature rises</b>; ions vibrate more, so electrons collide more often, so <b>resistance increases</b>'.",
            r"Resistivity practical: measure diameter at several places with a micrometer; use a range of lengths; plot $R$ against $L$, gradient $= \rho/A$; avoid heating by using small currents.",
        ]),
    ], examples=[(r"A 2.0 m wire of diameter 0.30 mm has resistance 12 Ω. Find $\rho$.",
                  [r"$A = \pi(0.15 \times 10^{-3})^2 = 7.07 \times 10^{-8}$ m$^2$.", r"$\rho = RA/L = 12 \times 7.07 \times 10^{-8}/2.0 = 4.2 \times 10^{-7}$ Ω m."])],
       mistakes=[r"Using the diameter instead of the radius in $\pi r^2$.", r"Saying thermistor resistance decreases without explaining why."]),

    N("circuits", [
        ("Exam detail", [
            r"Series: $R_T = R_1 + R_2 + …$, same current, p.d.s add. Parallel: $1/R_T = 1/R_1 + 1/R_2 + …$, same p.d., currents add. Conservation of charge (Kirchhoff's first law) and energy (second law).",
            r"Power $P = IV = I^2R = V^2/R$; energy $E = VIt$.",
            r"Potential divider: $V_{out} = V_{in} \times R_2/(R_1 + R_2)$. With an LDR or thermistor it becomes a sensor circuit.",
        ]),
        (W, [
            r"Sensor circuit explanation: 'temperature rises → thermistor resistance <b>decreases</b> → its share of the total resistance falls → the <b>p.d. across it falls</b> (and across the fixed resistor rises)'. Explain the <b>ratio</b>, not that 'pd moves'.",
            r"For a parallel combination, find the combined resistance first, then use the potential divider equation.",
        ]),
    ], mistakes=[r"Confusing energy and potential difference.", r"Forgetting that adding a component in parallel lowers the total resistance."]),

    N("emf-internal-resistance", [
        ("Exam detail", [
            r"EMF $\varepsilon$: energy transferred to each coulomb of charge by the source. $\varepsilon = I(R + r)$, so terminal p.d. $V = \varepsilon - Ir$. 'Lost volts' = $Ir$.",
            r"Graph of $V$ against $I$: $y$-intercept = emf; gradient = $-r$.",
            r"Cells in series: emfs and internal resistances add. Identical cells in parallel: emf unchanged; internal resistance divided.",
        ]),
        (W, [
            r"State 'the gradient of the graph is <b>negative</b> internal resistance' – the missing minus sign is a common lost mark.",
            r"Assume a cell has internal resistance unless the question says otherwise.",
        ]),
    ], examples=[(r"A cell of emf 1.5 V and $r$ = 0.50 Ω supplies 0.80 A. Find the terminal p.d.",
                  [r"$V = \varepsilon - Ir = 1.5 - 0.80 \times 0.50 = 1.1$ V."])]),

    N("circular-motion", [
        ("Exam detail", [
            r"Angular speed $\omega = v/r = 2\pi f$. Centripetal acceleration $a = v^2/r = \omega^2 r$; centripetal force $F = mv^2/r = m\omega^2 r$.",
            r"Velocity is always tangential; the direction changes continuously, so there is an acceleration towards the centre even at constant speed.",
            r"The centripetal force is <b>not an extra force</b>: it is provided by a real force or a resultant (tension, friction, gravity, the horizontal component of a normal reaction).",
        ]),
        (W, [
            r"'The velocity is constantly changing direction, so the object is accelerating; the resultant force acts towards the centre of the circle.'",
            r"Draw only real forces on free-body diagrams; then say which component provides the centripetal force.",
            r"A centripetal force causes circular motion, not the other way round.",
        ]),
    ], mistakes=[r"Drawing a centripetal force as an extra force.", r"Measuring the radius from the wrong point (e.g. forgetting a platform's extra length)."]),

    N("shm", [
        ("Exam detail", [
            r"SHM: acceleration is proportional to displacement and directed towards the equilibrium position: $a = -\omega^2 x$.",
            r"$x = A\cos\omega t$; $v = \pm\omega\sqrt{A^2 - x^2}$; $v_{max} = \omega A$; $a_{max} = \omega^2 A$.",
            r"Mass–spring: $T = 2\pi\sqrt{m/k}$. Simple pendulum (small angles): $T = 2\pi\sqrt{l/g}$. Period is independent of amplitude.",
            r"Energy: $E_k$ and $E_p$ interchange; total constant (no damping). Damping: light, critical, heavy. Free vs forced vibrations; <b>resonance</b> when driving frequency = natural frequency – maximum amplitude; damping lowers and broadens the peak.",
        ]),
        (W, [
            r"Define SHM with both parts: '<b>acceleration ∝ displacement</b>' and '<b>directed towards the equilibrium position</b>'.",
            r"Resonance: 'the driving frequency equals the <b>natural frequency</b>, so energy transfer is maximum and the amplitude is maximum'.",
        ]),
    ], examples=[(r"A mass on a spring has period 0.50 s and amplitude 4.0 cm. Find $v_{max}$.",
                  [r"$\omega = 2\pi/0.50 = 12.6$ rad s$^{-1}$.", r"$v_{max} = \omega A = 12.6 \times 0.040 = 0.50$ m s$^{-1}$."])]),

    N("thermal-energy", [
        ("Exam detail", [
            r"Internal energy: sum of the randomly distributed kinetic and potential energies of the molecules. Temperature change changes kinetic energy; change of state changes potential energy at constant temperature.",
            r"$Q = mc\Delta\theta$; $Q = ml$. Specific heat capacity and specific latent heat; method of mixtures; continuous-flow heating.",
        ]),
        (W, [
            r"'During melting, energy is used to <b>break bonds</b> (increase potential energy), so the temperature stays constant.'",
            r"Choose the right property in context: a coolant should have a <b>high</b> specific heat capacity.",
            r"Specific heat capacity practical: insulate the block, measure energy with a joulemeter or $VIt$, account for heat losses (the value obtained is usually too high).",
        ]),
    ], mistakes=[r"Saying a low specific heat capacity is desirable for a coolant.", r"Forgetting energy lost to surroundings in evaluation."]),

    N("ideal-gases", [
        ("Exam detail", [
            r"Gas laws: Boyle ($pV$ constant at constant $T$), Charles ($V/T$ constant), pressure law ($p/T$ constant). Absolute zero: 0 K = −273 °C.",
            r"Ideal gas equation: $pV = nRT = NkT$; $k = R/N_A$.",
            r"Kinetic theory: $pV = \frac{1}{3}Nm(c_{rms})^2$; mean kinetic energy $\frac{1}{2}m(c_{rms})^2 = \frac{3}{2}kT$.",
            r"Assumptions: large number of molecules moving randomly; elastic collisions; negligible volume of molecules; no intermolecular forces except during collisions; collision time negligible.",
            r"Brownian motion: random movement of smoke particles due to collisions with air molecules – evidence for molecules.",
        ]),
        (W, [
            r"Pressure explanation: 'molecules collide with the walls and <b>change momentum</b>; the rate of change of momentum is a force; force per unit area is pressure'.",
            r"If the question says 'in terms of kinetic theory', use molecules, momentum and collisions – not just the ideal gas equation.",
            r"'Random motion' means a range of speeds in all directions.",
        ]),
    ], examples=[(r"0.020 mol of gas at 300 K in 5.0 × 10$^{-4}$ m$^3$. Find the pressure.",
                  [r"$p = nRT/V = 0.020 \times 8.31 \times 300 / 5.0 \times 10^{-4} = 1.0 \times 10^5$ Pa."])],
       mistakes=[r"Using °C instead of kelvin.", r"Stating assumptions when the question asks for an explanation."]),

    N("gravitational-fields", [
        ("Exam detail", [
            r"Newton's law: $F = Gm_1m_2/r^2$. Field strength $g = F/m = GM/r^2$ (radial field). Potential $V = -GM/r$ (zero at infinity); $g = -\Delta V/\Delta r$.",
            r"Work done moving mass $m$: $\Delta W = m\Delta V$. Equipotentials: no work done moving along them; perpendicular to field lines.",
            r"Orbits: $T^2 \propto r^3$ (from $GMm/r^2 = mv^2/r$). Total energy of an orbiting satellite is negative; a lower orbit is faster. Geostationary: period 24 h, above the equator, west to east (about 36,000 km altitude).",
            r"Escape velocity $v = \sqrt{2GM/r}$.",
        ]),
        (W, [
            r"Gravitational potential: 'the <b>work done per unit mass</b> to move a small mass from infinity to that point'. It is negative because work is done <b>by</b> the field.",
            r"Derive $T^2 \propto r^3$ by equating gravitational force and centripetal force, then substituting $v = 2\pi r/T$.",
        ]),
    ], keys=[(r"Gravitational potential", r"$V = -\frac{GM}{r}$")]),

    N("electric-fields", [
        ("Exam detail", [
            r"Coulomb's law $F = \frac{Q_1Q_2}{4\pi\varepsilon_0 r^2}$; field strength $E = F/Q$; uniform field $E = V/d$; radial field $E = \frac{Q}{4\pi\varepsilon_0 r^2}$.",
            r"Potential $V = \frac{Q}{4\pi\varepsilon_0 r}$ (positive for positive charge); work done $\Delta W = Q\Delta V$.",
            r"Charged particle in a uniform field follows a parabolic path (like a projectile).",
            r"Similarities and differences with gravity: both inverse-square; gravity is always attractive; electric can attract or repel.",
        ]),
        (W, [
            r"Electric field strength: 'force <b>per unit positive charge</b>'.",
            r"A sphere is not a parallel-plate capacitor – use radial field equations.",
        ]),
    ], mistakes=[r"Treating a charged sphere as a parallel-plate capacitor."]),

    N("capacitors", [
        ("Exam detail", [
            r"$C = Q/V$; parallel plates $C = \frac{A\varepsilon_0\varepsilon_r}{d}$. Dielectric polar molecules align with the field, reducing the field between plates, so more charge is stored for the same p.d.",
            r"Energy stored $E = \frac{1}{2}QV = \frac{1}{2}CV^2 = \frac{1}{2}Q^2/C$ – area under a $Q$–$V$ graph.",
            r"Discharge: $Q = Q_0e^{-t/RC}$; time constant $RC$ (time to fall to 37%); half-life $T_{1/2} = 0.69RC$. Charging: $Q = Q_0(1 - e^{-t/RC})$.",
            r"Plot $\ln V$ against $t$: gradient $-1/RC$.",
        ]),
        (W, [
            r"During charging, the current is given by (supply p.d. − capacitor p.d.)/R – don't use the capacitor voltage for the resistor.",
            r"Time constant: 'the time for the charge (or p.d., or current) to fall to <b>1/e (37%)</b> of its initial value'.",
        ]),
    ], examples=[(r"A 470 μF capacitor discharges through 10 kΩ. Find the time for $V$ to halve.",
                  [r"$RC = 470 \times 10^{-6} \times 1.0 \times 10^4 = 4.7$ s.", r"$T_{1/2} = 0.69 \times 4.7 = 3.2$ s."])]),

    N("magnetic-fields", [
        ("Exam detail", [
            r"Force on a current-carrying wire $F = BIl$ (perpendicular to the field); Fleming's left-hand rule. Force on a moving charge $F = BQv$.",
            r"Charged particles move in circles in a uniform magnetic field: $r = mv/BQ$; used in cyclotrons ($f = BQ/2\pi m$) and mass spectrometers.",
            r"Magnetic flux density (tesla): 1 T = force of 1 N on 1 m of wire carrying 1 A perpendicular to the field.",
        ]),
        (W, [
            r"The magnetic force does no work on a charged particle because it is perpendicular to its velocity, so speed is constant.",
        ]),
    ]),

    N("electromagnetic-induction", [
        ("Exam detail", [
            r"Flux $\Phi = BA$; flux linkage $N\Phi = BAN\cos\theta$.",
            r"<b>Faraday's law</b>: induced emf = rate of change of flux linkage, $\varepsilon = N\frac{\Delta\Phi}{\Delta t}$. <b>Lenz's law</b>: the induced current flows in a direction to <b>oppose the change</b> that produces it.",
            r"Rotating coil: $\varepsilon = BAN\omega\sin\omega t$. Alternating current: $I_{rms} = I_0/\sqrt{2}$; oscilloscope use.",
            r"Transformers: $\frac{N_s}{N_p} = \frac{V_s}{V_p}$; efficiency = $\frac{I_sV_s}{I_pV_p}$; losses from eddy currents (laminated core), resistance of coils, hysteresis. High-voltage transmission reduces $I^2R$ losses.",
        ]),
        (W, [
            r"Quote Lenz's law precisely, then apply it: 'the induced current produces a magnetic field that opposes the motion of the magnet'.",
            r"From a flux-linkage–time graph, emf = gradient.",
        ]),
    ], mistakes=[r"Quoting Faraday's law when asked for Lenz's law, or misquoting Lenz's law."]),

    N("radioactivity", [
        ("Exam detail", [
            r"Rutherford scattering: most α particles pass straight through (atom mostly empty space); a few deflected through large angles (small, dense, positive nucleus).",
            r"α (high ionising, short range, stopped by paper), β$^-$ (moderate, stopped by a few mm aluminium), γ (weakly ionising, inverse-square law $I = k/x^2$, reduced by lead).",
            r"Decay: $A = \lambda N$; $N = N_0e^{-\lambda t}$; $T_{1/2} = \ln 2/\lambda$. Background radiation sources: radon, rocks, cosmic rays, medical.",
            r"Uses: dating (carbon-14), medical tracers (technetium-99m), smoke alarms (α), thickness monitoring (β).",
        ]),
        (W, [
            r"Choose isotopes by half-life and radiation: 'a medical tracer should emit γ (penetrates the body, weakly ionising) and have a half-life of hours'.",
            r"Correct readings for background count before analysis.",
        ]),
    ], examples=[(r"A sample has activity 800 Bq and half-life 5.0 days. Activity after 20 days?",
                  [r"20 days = 4 half-lives.", r"$A = 800/2^4 = 50$ Bq."])]),

    N("nuclear-instability", [
        ("Exam detail", [
            r"$N$ against $Z$ plot: stable nuclei along a band; above the band (neutron-rich) → β$^-$; below (proton-rich) → β$^+$ or electron capture; heavy → α.",
            r"Excited nuclei emit γ rays; technetium-99m is a metastable state.",
            r"Nuclear radius $R = R_0A^{1/3}$; nuclear density is constant (about 10$^{17}$ kg m$^{-3}$). Estimating radius: closest approach of α particles, electron diffraction ($\sin\theta = 0.61\lambda/R$).",
        ]),
        (W, [
            r"Show that density is independent of $A$: $\rho = \frac{Au}{\frac{4}{3}\pi R_0^3A}$ – $A$ cancels.",
        ]),
    ], mistakes=[r"Making vague statements about stability in terms of neutrons."]),

    N("mass-energy", [
        ("Exam detail", [
            r"$E = mc^2$; mass difference (defect) = mass of separate nucleons − mass of nucleus; binding energy = mass defect × $c^2$ (1 u = 931.5 MeV).",
            r"Binding energy per nucleon curve peaks near iron-56; fusion of light nuclei and fission of heavy nuclei both release energy by moving towards the peak.",
            r"Fission reactor: fuel (enriched uranium), moderator (slows neutrons to thermal speeds for more fission – collisions with light nuclei such as water or graphite), control rods (absorb neutrons, boron), coolant; critical mass; safety – shielding, emergency shutdown, waste handling.",
        ]),
        (W, [
            r"Moderator: 'neutrons lose kinetic energy in <b>elastic collisions</b> with moderator nuclei of similar mass, so they become <b>thermal neutrons</b> more likely to cause fission'.",
        ]),
    ], keys=[(r"Binding energy", r"Energy needed to separate a nucleus into its nucleons.")]),
]
