"""AQA A-level Physics (7408) topic tree, from the specification (version 1.5).
Spec sections are grouped into topic pages; codes follow the spec numbering.

Papers: 7408/1 assesses 3.1-3.5 and 3.6.1 (periodic motion); 7408/2 assesses 3.6.2 (thermal physics), 3.7 and 3.8,
with 3.1-3.6.1 as assumed knowledge; 7408/3 Section A (3A) assesses practical skills and data analysis, Section B
(3BA-3BE) one option: Astrophysics, Medical physics, Engineering physics, Turning points in physics or Electronics.

`kw` are (regex, weight) pairs used only to sort the real AQA questions into topics (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 0, "name": "Practical skills and data analysis", "short": "Practical", "papers": (1, 2, 3)},
    {"n": 1, "name": "Measurements and their errors", "short": "Measurements", "papers": (1, 2, 3)},
    {"n": 2, "name": "Particles and radiation", "short": "Particles", "papers": (1,)},
    {"n": 3, "name": "Waves", "short": "Waves", "papers": (1,)},
    {"n": 4, "name": "Mechanics and materials", "short": "Mechanics", "papers": (1,)},
    {"n": 5, "name": "Electricity", "short": "Electricity", "papers": (1,)},
    {"n": 6, "name": "Further mechanics", "short": "Periodic motion", "papers": (1,)},
    {"n": 7, "name": "Thermal physics", "short": "Thermal", "papers": (2,)},
    {"n": 8, "name": "Fields and their consequences", "short": "Fields", "papers": (2,)},
    {"n": 9, "name": "Nuclear physics", "short": "Nuclear", "papers": (2,)},
    {"n": 10, "name": "Option A: Astrophysics", "short": "Astrophysics", "papers": (3,), "option": "BA"},
    {"n": 11, "name": "Option B: Medical physics", "short": "Medical", "papers": (3,), "option": "BB"},
    {"n": 12, "name": "Option C: Engineering physics", "short": "Engineering", "papers": (3,), "option": "BC"},
    {"n": 13, "name": "Option D: Turning points in physics", "short": "Turning points", "papers": (3,), "option": "BD"},
    {"n": 14, "name": "Option E: Electronics", "short": "Electronics", "papers": (3,), "option": "BE"},
]
MODULES = SECTIONS
OPTIONS = {"BA": 10, "BB": 11, "BC": 12, "BD": 13, "BE": 14}
OPTION_NAME = {"BA": "Astrophysics", "BB": "Medical physics", "BC": "Engineering physics", "BD": "Turning points in physics", "BE": "Electronics"}

PAPERS = {
    1: {"code": "7408/1", "name": "Paper 1", "long": "Sections 3.1–3.5 and 3.6.1 (periodic motion)", "marks": 85, "time": "2 hours", "minutes": 120,
        "sections": (0, 1, 2, 3, 4, 5, 6), "layout": "Section A: 60 marks of short and long answer questions; Section B: 25 multiple-choice questions"},
    2: {"code": "7408/2", "name": "Paper 2", "long": "Sections 3.6.2 (thermal), 3.7 and 3.8, with Paper 1 content assumed", "marks": 85, "time": "2 hours",
        "minutes": 120, "sections": (0, 1, 7, 8, 9), "layout": "Section A: 60 marks of short and long answer questions; Section B: 25 multiple-choice questions"},
    3: {"code": "7408/3", "name": "Paper 3", "long": "Practical skills and data analysis, and one option", "marks": 80, "time": "2 hours", "minutes": 120,
        "sections": (0, 1, 10, 11, 12, 13, 14), "layout": "Section A (7408/3A): 45 marks on practical experiments and data analysis; "
                                                        "Section B (7408/3B): 35 marks on one option"},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]

REQUIRED_PRACTICALS = [
    (1, "stationary-waves", "Investigation into the variation of the frequency of stationary waves on a string with length, tension and mass per unit length of the string"),
    (2, "interference", "Investigation of interference effects to include the Young's slit experiment and interference by a diffraction grating"),
    (3, "motion-projectiles", "Determination of g by a free-fall method"),
    (4, "materials", "Determination of the Young modulus by a simple method"),
    (5, "current-resistance", "Determination of resistivity of a wire using a micrometer, ammeter and voltmeter"),
    (6, "emf-internal-resistance", "Investigation of the emf and internal resistance of electric cells and batteries by measuring the variation of the terminal pd of the cell with current in it"),
    (7, "shm", "Investigation into simple harmonic motion using a mass–spring system and a simple pendulum"),
    (8, "ideal-gases", "Investigation of Boyle's (constant temperature) law and Charles's (constant pressure) law for a gas"),
    (9, "capacitors", "Investigation of the charge and discharge of capacitors. Analysis techniques should include log-linear plotting leading to a determination of the time constant RC"),
    (10, "magnetic-fields", "Investigate how the force on a wire varies with flux density, current and length of wire using a top pan balance"),
    (11, "electromagnetic-induction", "Investigate, using a search coil and oscilloscope, the effect on magnetic flux linkage of varying the angle between a search coil and magnetic field direction"),
    (12, "radioactivity", "Investigation of the inverse-square law for gamma radiation"),
]

# (code, slug, name, section, summary, keywords)
_T = [
    ("0", "practical", "Practical skills and data analysis", 0,
     "Planning and carrying out experiments; using apparatus and techniques (micrometers, vernier scales, oscilloscopes, data loggers, light gates); "
     "drawing and interpreting graphs, gradients and intercepts, linearising equations, log graphs; evaluating methods and conclusions. "
     "Assessed in every paper and especially in Paper 3 Section A.",
     [(r"\bwire\b|\bcurrent\b|resistance", 0.8), (r"\bdecay|\bsource\b|radiation", 1), (r"\bmagnet", 1.2), (r"\bgas(es)?\b", 1.5), (r"fall(s|ing)? freely|falls from rest|dropped|thrown|vertically upwards", 3), (r"\bvelocity\b|\bspeed\b", 0.8), (r"displacement", 1), (r"\bgraph\b", 1.2), (r"gradient", 1.5), (r"intercept", 2), (r"(percentage )?uncertaint", 1.5), (r"micrometer|vernier|caliper|calliper", 3), (r"light gate", 3),
      (r"oscilloscope", 2), (r"data ?logger", 3), (r"systematic|random error", 2), (r"repeat", 1), (r"\bplot\b", 1.5), (r"best[- ]fit|line of best", 2.5),
      (r"\blog\b|\bln\b|logarithm", 1.5), (r"method|procedure|experiment", 1), (r"safety|hazard", 2)]),
    # 3.1
    ("3.1.1", "units", "Units, prefixes and estimation", 1,
     "SI base units and derived units; prefixes from tera to femto; converting units such as eV, kWh; homogeneity of equations; orders of magnitude and estimation.",
     [(r"\bsi (base )?units?\b|base unit", 5), (r"in terms of (si )?base units", 6), (r"order of magnitude", 5), (r"\bestimate\b", 2), (r"homogene", 5), (r"\bunits? of\b", 1.5)]),
    ("3.1.2", "uncertainty", "Errors and uncertainties", 1,
     "Random and systematic errors; precision, repeatability, reproducibility, resolution and accuracy; absolute, fractional and percentage uncertainties; "
     "combining uncertainties; uncertainty from graphs (error bars, worst lines).",
     [(r"uncertaint", 4), (r"percentage uncertainty|absolute uncertainty|fractional uncertainty", 6), (r"systematic error|random error|zero error", 5),
      (r"precision|precise|accura|resolution|repeatab|reproducib", 2), (r"error bars?|worst[- ]fit|worst line", 5)]),
    # 3.2
    ("3.2.1", "particles", "Constituents of the atom and antiparticles", 2,
     "Protons, neutrons, electrons, specific charge, nucleon and proton number, isotopes; the strong nuclear force; alpha and beta decay, the neutrino; "
     "particles and antiparticles; photons, E = hf, pair production and annihilation.",
     [(r"beta[- ](plus|minus)|β\s*[+−-]|positron|alpha particle", 3), (r"nucleus|nuclei|nucleon", 0.8), (r"specific charge", 6), (r"isotope", 3), (r"nucleon number|proton number", 3), (r"strong (nuclear )?force|strong interaction", 2.5), (r"antiparticle|antineutrino|positron", 3),
      (r"annihilat", 5), (r"pair production", 6), (r"rest energy", 3), (r"\bneutrino", 2.5), (r"photon", 1)]),
    ("3.2.2", "particle-interactions", "Particle interactions and classification", 2,
     "The four fundamental interactions and exchange particles (virtual photon, W bosons, gluons, pions); Feynman diagrams; hadrons (baryons, mesons), leptons; "
     "quarks and antiquarks; strangeness; conservation of charge, baryon number, lepton number and strangeness.",
     [(r"baryon|meson|lepton|hadron", 4), (r"quark", 4), (r"strangeness|strange (particle|quark)", 5), (r"exchange particle|w boson|w\s*[+−-]|gluon|pion|kaon|muon", 3.5),
      (r"feynman", 5), (r"weak interaction|electromagnetic interaction", 3), (r"conserv(ed|ation) of (baryon|lepton|charge|strangeness)|baryon number|lepton number", 5)]),
    ("3.2.3", "photoelectric", "The photoelectric effect", 2,
     "Threshold frequency, work function, stopping potential; Einstein's photoelectric equation hf = φ + Ek(max); the photon model of light and why the wave model fails.",
     [(r"\bphotons?\b", 0.8), (r"photoelectric", 7), (r"work function", 7), (r"threshold frequency", 7), (r"stopping (potential|voltage)", 6), (r"photoelectron", 6), (r"\bev\b|electronvolt", 1)]),
    ("3.2.4", "energy-levels", "Energy levels and wave–particle duality", 2,
     "Ionisation and excitation; collisions of electrons with atoms; energy levels and photon emission; line spectra; the fluorescent tube; "
     "electron diffraction and the de Broglie wavelength λ = h/mv.",
     [(r"energy levels?", 5), (r"ground state|excited state|excitation|ionisation energy|ionised", 4), (r"line spectr|emission spectr|absorption spectr", 5),
      (r"de broglie", 7), (r"electron diffraction", 6), (r"fluorescen", 5), (r"wave[- ]particle", 5)]),
    # 3.3
    ("3.3.1.1", "progressive-waves", "Progressive waves and polarisation", 3,
     "Amplitude, frequency, wavelength, speed, phase and phase difference; c = fλ, f = 1/T; transverse and longitudinal waves; polarisation and its uses (Polaroid, aerials).",
     [(r"\bwaves?\b", 0.8), (r"frequency|amplitude", 0.6), (r"phase difference", 4), (r"polaris", 6), (r"transverse|longitudinal", 4), (r"progressive wave", 5), (r"wavelength", 1.2), (r"\bin phase|antiphase", 2)]),
    ("3.3.1.3", "stationary-waves", "Stationary waves", 3,
     "Formation of stationary waves by superposition of two waves in opposite directions; nodes and antinodes; harmonics on strings, f = (1/2l)√(T/μ); stationary microwaves and sound waves.",
     [(r"stationary wave|standing wave", 7), (r"\bnodes?\b|antinode", 5), (r"harmonic", 3), (r"first harmonic|fundamental", 3), (r"mass per unit length", 6), (r"string", 1.5)]),
    ("3.3.2.1", "interference", "Interference and diffraction", 3,
     "Path difference and coherence; Young's double slits w = λD/s; single-slit diffraction; diffraction gratings d sin θ = nλ; uses of gratings and laser safety.",
     [(r"diffraction grating|grating", 6), (r"interference|fringe", 5), (r"double[- ]slit|young", 6), (r"coheren", 5), (r"path difference", 4), (r"single[- ]slit|diffraction", 3),
      (r"\blaser\b", 1.5), (r"maxim(a|um) order|order of", 2)]),
    ("3.3.2.3", "refraction", "Refraction and optical fibres", 3,
     "Refractive index n = c/cs; Snell's law; critical angle and total internal reflection; step-index optical fibres: core and cladding, material and modal dispersion, absorption.",
     [(r"refractive index", 7), (r"snell|refract", 4), (r"critical angle", 7), (r"total internal reflection", 7), (r"optical fibre|cladding|\bcore\b", 6), (r"dispersion", 4)]),
    # 3.4
    ("3.4.1.1", "vectors-moments", "Vectors, equilibrium and moments", 4,
     "Scalars and vectors; resolving and adding vectors; conditions for equilibrium; moments, couples and torque; centre of mass.",
     [(r"forces? of .{0,20}N .{0,30}(act|point)", 3), (r"\bbar\b|lever|spanner|wheel nut|see-?saw", 3), (r"perpendicular distance", 3), (r"\bmoment", 4), (r"\bcouple\b|torque", 4), (r"equilibrium", 3), (r"resolv", 3), (r"centre of (mass|gravity)", 4), (r"resultant", 2), (r"\bvectors?\b|\bscalar", 2)]),
    ("3.4.1.3", "motion-projectiles", "Motion along a line and projectiles", 4,
     "Displacement, speed, velocity, acceleration; graphs of motion; the suvat equations; free fall and determination of g; projectile motion with independent horizontal and vertical components; "
     "effects of air resistance.",
     [(r"projectile|projected", 5), (r"free[- ]fall|free fall", 4), (r"velocity[- ]time|displacement[- ]time|speed[- ]time", 5), (r"\bacceleration\b", 1.5), (r"terminal (speed|velocity)", 4),
      (r"air resistance|drag", 2.5), (r"horizontal(ly)? .*vertical", 2), (r"suvat", 5)]),
    ("3.4.1.5", "newtons-laws", "Newton's laws and momentum", 4,
     "Newton's three laws of motion, F = ma; momentum p = mv, conservation of momentum, force as rate of change of momentum, impulse and the area under a force–time graph; elastic and inelastic collisions.",
     [(r"rocket|thrust|tension in|lift (of mass|accelerat)", 3), (r"resultant force", 2), (r"\bforce\b", 0.6), (r"\bmass of\b", 0.4), (r"momentum", 5), (r"impulse", 6), (r"newton'?s (first|second|third)", 6), (r"(in)?elastic collision", 5), (r"force[- ]time", 5), (r"collid|collision", 3), (r"rate of change of momentum", 6)]),
    ("3.4.1.7", "work-energy", "Work, energy and power", 4,
     "Work done W = Fs cos θ; power P = Fv; efficiency; conservation of energy; kinetic and gravitational potential energy.",
     [(r"work done", 4), (r"\bpower\b", 1.5), (r"efficien", 4), (r"kinetic energy", 2.5), (r"(gravitational )?potential energy", 2), (r"conservation of energy", 4)]),
    ("3.4.2", "materials", "Materials", 4,
     "Density; Hooke's law, elastic limit, spring constant, springs in series and parallel; tensile stress and strain, breaking stress; elastic strain energy; stress–strain and load–extension "
     "graphs; plastic and brittle behaviour; the Young modulus.",
     [(r"young modulus", 7), (r"stress|strain", 4), (r"hooke", 6), (r"spring constant|stiffness", 4), (r"elastic (limit|strain energy)", 6), (r"extension", 3), (r"brittle|ductile|plastic", 4), (r"density", 2)]),
    # 3.5
    ("3.5.1.1", "current-resistance", "Current, potential difference and resistance", 5,
     "Current as rate of flow of charge, potential difference, resistance; I–V characteristics of ohmic conductors, filament lamps and diodes; resistivity; superconductivity.",
     [(r"resistivity", 7), (r"superconduct", 7), (r"i[–-]v characteristic|current[–-]voltage|current[–-]pd", 5), (r"filament lamp|diode", 3), (r"critical temperature", 4),
      (r"\bohm'?s law|ohmic", 4), (r"rate of flow of charge", 4), (r"cross-sectional area", 2)]),
    ("3.5.1.4", "circuits", "Circuits and potential dividers", 5,
     "Resistors in series and parallel; energy and power in circuits; conservation of charge and energy; potential dividers with thermistors and LDRs.",
     [(r"\bcircuit|\bresistors?\b|ammeter|voltmeter", 1.5), (r"potential divider", 7), (r"thermistor|\bldr\b|light[- ]dependent", 5), (r"in parallel|in series", 2.5), (r"combined resistance|total resistance", 4), (r"kirchhoff", 5)]),
    ("3.5.1.6", "emf-internal-resistance", "EMF and internal resistance", 5,
     "Electromotive force ε = E/Q; internal resistance, terminal pd, ε = I(R + r); lost volts.",
     [(r"internal resistance", 8), (r"\bemf\b|electromotive", 6), (r"terminal (pd|potential)", 6), (r"lost volts", 7)]),
    # 3.6.1
    ("3.6.1.1", "circular-motion", "Circular motion", 6,
     "Angular speed ω = v/r = 2πf; radian measure; centripetal acceleration a = v²/r = ω²r and centripetal force.",
     [(r"centripetal", 7), (r"angular (speed|velocity)", 6), (r"circular (path|motion|orbit)", 4), (r"radians? per second|rad s", 4), (r"revolution", 3)]),
    ("3.6.1.2", "shm", "Simple harmonic motion and resonance", 6,
     "SHM: a = −ω²x; displacement, velocity and acceleration graphs; mass–spring and simple pendulum periods; energy in SHM; free, damped and forced vibrations; resonance.",
     [(r"simple harmonic", 7), (r"\bshm\b", 7), (r"pendulum", 4), (r"oscillat", 3), (r"resonan", 5), (r"damp", 4), (r"forced vibration|driving frequency|natural frequency", 5), (r"time period", 2)]),
    # 3.6.2
    ("3.6.2.1", "thermal-energy", "Thermal energy transfer", 7,
     "Internal energy; first law of thermodynamics; specific heat capacity Q = mcΔθ; specific latent heat Q = ml; changes of state.",
     [(r"temperature|heat(ed|ing)?\b|\bwater\b", 1), (r"specific heat capacity", 7), (r"specific latent heat|latent heat", 7), (r"internal energy", 5), (r"melt|boil|evaporat|condens", 3), (r"change of state", 5), (r"thermal equilibrium", 3)]),
    ("3.6.2.2", "ideal-gases", "Ideal gases and kinetic theory", 7,
     "Gas laws; absolute zero; pV = nRT and pV = NkT; Avogadro constant, molar mass; work done = pΔV; Brownian motion; kinetic theory pV = ⅓Nm(crms)², assumptions; "
     "average molecular kinetic energy ½m(crms)² = 3/2 kT.",
     [(r"ideal gas", 7), (r"boyle|charles", 6), (r"kinetic theory", 7), (r"absolute zero", 6), (r"\bmolar\b|avogadro|\bmoles?\b", 4), (r"root mean square|r\.?m\.?s\.? speed", 5),
      (r"brownian", 6), (r"molecules", 2), (r"\bpressure\b", 1.5)]),
    # 3.7
    ("3.7.2", "gravitational-fields", "Gravitational fields and orbits", 8,
     "Newton's law of gravitation; gravitational field strength g = F/m = GM/r²; gravitational potential V = −GM/r, potential gradient and equipotentials; "
     "escape velocity; orbits of planets and satellites, T² ∝ r³, geostationary satellites.",
     [(r"planet|\bmoon\b|\bearth\b|\bsun\b", 1.2), (r"gravitational (field|potential|constant)", 5), (r"\bsatellite", 5), (r"\borbit", 4), (r"geostationary|geosynchronous", 7), (r"escape velocity", 7), (r"kepler", 6),
      (r"newton'?s law of gravitation", 7), (r"equipotential", 2)]),
    ("3.7.3", "electric-fields", "Electric fields", 8,
     "Coulomb's law F = Q1Q2/4πε0r²; electric field strength E = F/Q, E = V/d for uniform fields; motion of charged particles in uniform fields; "
     "absolute electric potential V = Q/4πε0r, potential difference and work done; comparison of gravitational and electric fields.",
     [(r"\bcharges?\b|\bcharged\b", 1), (r"coulomb'?s law", 7), (r"electric field strength|electric field", 4), (r"electric potential", 5), (r"\bε0|permittivity", 3), (r"parallel plates", 4), (r"point charge", 5)]),
    ("3.7.4", "capacitors", "Capacitance", 8,
     "Capacitance C = Q/V; parallel-plate capacitor C = Aε0εr/d and dielectric action; energy stored E = ½QV; charging and discharging through a resistor, time constant RC, Q = Q0e^(−t/RC).",
     [(r"capacit", 7), (r"time constant", 6), (r"dielectric", 6), (r"discharg", 4), (r"relative permittivity", 5)]),
    ("3.7.5", "magnetic-fields", "Magnetic fields", 8,
     "Magnetic flux density; force on a current-carrying wire F = BIl; force on a moving charge F = BQv; charged particles in circular orbits, cyclotrons.",
     [(r"magnetic flux density", 6), (r"\bf\s*=\s*bil|current[- ]carrying", 5), (r"\bbqv\b|moving charge", 5), (r"cyclotron", 7), (r"fleming", 6), (r"magnetic field", 2.5)]),
    ("3.7.5.4", "electromagnetic-induction", "Electromagnetic induction and alternating currents", 8,
     "Magnetic flux and flux linkage; Faraday's and Lenz's laws; emf induced in a rotating coil; alternating currents, rms values, oscilloscopes; transformers and efficiency.",
     [(r"flux linkage", 7), (r"faraday|lenz", 7), (r"induced emf|induction|induce", 4), (r"transformer", 7), (r"alternating|\brms\b|root mean square", 4), (r"search coil", 6),
      (r"rotating coil|generator", 4), (r"eddy current", 5)]),
    # 3.8
    ("3.8.1.1", "radioactivity", "Radioactivity", 9,
     "Rutherford scattering; α, β and γ radiation, their properties and applications; inverse-square law for γ; background radiation; radioactive decay: activity, decay constant, "
     "half-life, A = λN, N = N0e^(−λt); uses of radioactive isotopes.",
     [(r"half[- ]life", 6), (r"decay constant", 7), (r"activity", 3), (r"alpha|beta|gamma", 2.5), (r"background (radiation|count)", 5), (r"inverse[- ]square", 5),
      (r"rutherford|scattering", 4), (r"geiger|count rate", 4), (r"radioactiv", 3)]),
    ("3.8.1.5", "nuclear-instability", "Nuclear instability and radius", 9,
     "N–Z graph of stable and unstable nuclei; modes of decay; nuclear excited states; estimating nuclear radius by closest approach and electron diffraction; R = R0A^(1/3); nuclear density.",
     [(r"nuclear radius|radius of (a|the) nucleus|r0|r\s*=\s*r0", 7), (r"closest approach", 7), (r"nuclear density|density of (the )?nucle", 6), (r"n[–-]z|neutron number against", 6),
      (r"excited state", 3), (r"electron diffraction", 3)]),
    ("3.8.1.6", "mass-energy", "Mass, energy, fission and fusion", 9,
     "E = mc²; mass difference and binding energy, binding energy per nucleon graph; fission and fusion; induced fission, chain reactions, critical mass; thermal nuclear reactors: "
     "moderators, control rods, coolants; safety and waste.",
     [(r"binding energy", 7), (r"mass (defect|difference)", 7), (r"fission|fusion", 6), (r"chain reaction", 6), (r"moderator|control rod|coolant", 7), (r"critical mass", 6),
      (r"\bu\b|atomic mass unit", 2), (r"reactor", 5)]),
    # 3.9 Astrophysics
    ("3.9.1", "telescopes", "Telescopes", 10,
     "Astronomical refracting telescope in normal adjustment, angular magnification; Cassegrain reflecting telescope; chromatic and spherical aberration; radio, infrared, UV and X-ray telescopes; "
     "resolving power θ ≈ λ/D; CCDs and quantum efficiency.",
     [(r"telescope", 6), (r"angular magnification", 7), (r"cassegrain", 7), (r"aberration", 6), (r"resolving power|resolution", 4), (r"\bccd\b|charge[- ]coupled|quantum efficiency", 6),
      (r"objective|eyepiece", 5)]),
    ("3.9.2", "stars", "Classification of stars", 10,
     "Apparent and absolute magnitude, parsec and light year, m − M = 5 log(d/10); black-body radiation, Wien's law, Stefan's law; spectral classes; the Hertzsprung–Russell diagram; "
     "stellar evolution; supernovae, neutron stars and black holes, Schwarzschild radius.",
     [(r"magnitude", 5), (r"parsec|light[- ]year", 4), (r"wien|stefan", 6), (r"black[- ]body", 6), (r"spectral class", 7), (r"hertzsprung|h[–-]r diagram", 7), (r"white dwarf|red giant|main sequence", 6),
      (r"supernova|neutron star|black hole|schwarzschild|event horizon", 6), (r"\bstar\b|\bstars\b", 2)]),
    ("3.9.3", "cosmology", "Cosmology and exoplanets", 10,
     "Doppler effect and red shift z = Δf/f = v/c; Hubble's law and the age of the universe; Big Bang evidence: CMBR, relative abundance of H and He; dark energy; quasars; "
     "detecting exoplanets by radial velocity and transit methods.",
     [(r"red ?shift|doppler", 6), (r"hubble", 7), (r"big bang", 7), (r"cosmic microwave|cmb", 7), (r"quasar", 7), (r"exoplanet|transit method|radial velocity", 7), (r"dark energy", 7),
      (r"eclipsing binary|binary star", 5)]),
    # 3.10 Medical
    ("3.10.1", "eye-ear", "The eye, the ear and biological measurement", 11,
     "Physics of the eye: lenses, power in dioptres, defects of vision and their correction, spectral response, resolution; the ear: structure, intensity level in dB, equal loudness curves, "
     "hearing defects; ECG waveforms and electrodes.",
     [(r"\beye\b|retina|cornea|\brods?\b|\bcones?\b", 5), (r"dioptre|myopia|hypermetropia|astigmatism|power of (a|the) lens", 7), (r"\bear\b|cochlea|ossicle|eardrum", 6),
      (r"decibel|\bdb\b|intensity level", 5), (r"equal loudness", 7), (r"\becg\b|electrocardiogram|electrode", 6)]),
    ("3.10.4", "medical-imaging", "Ultrasound, endoscopy and X-ray imaging", 11,
     "Ultrasound: piezoelectric transducers, acoustic impedance and reflection, A-scans and B-scans; fibre-optic endoscopy; X-ray production, attenuation I = I0e^(−μx), mass attenuation "
     "coefficient, image enhancement, CT scans.",
     [(r"ultrasound|ultrasonic", 6), (r"acoustic impedance", 7), (r"piezoelectric", 6), (r"a-scan|b-scan", 7), (r"endoscop", 7), (r"x-ray|x ray", 5), (r"attenuation", 5), (r"\bct\b|computed tomography", 6)]),
    ("3.10.6", "radionuclide-imaging", "Radionuclide imaging and therapy", 11,
     "Use of radioactive tracers; technetium-99m and the molybdenum–technetium generator; gamma camera; PET scanning; physical, biological and effective half-lives; "
     "radiotherapy and comparison of imaging techniques.",
     [(r"tracer", 6), (r"technetium|molybdenum", 7), (r"gamma camera", 7), (r"\bpet\b|positron emission", 7), (r"effective half[- ]life|biological half[- ]life|physical half[- ]life", 7),
      (r"radiotherapy|therapy", 4), (r"collimator|photomultiplier|scintillat", 5)]),
    # 3.11 Engineering
    ("3.11.1", "rotational-dynamics", "Rotational dynamics", 12,
     "Moment of inertia I = Σmr²; rotational kinetic energy ½Iω²; angular displacement, velocity and acceleration, rotational equations of motion; torque T = Iα; "
     "angular momentum and its conservation; angular impulse; work and power in rotation.",
     [(r"moment of inertia", 8), (r"angular (momentum|acceleration|impulse|displacement)", 6), (r"flywheel", 7), (r"torque", 4), (r"rotational kinetic energy", 7), (r"\brev(olution)?s? (per|min)", 3)]),
    ("3.11.2", "thermodynamics-engines", "Thermodynamics and engines", 12,
     "First law of thermodynamics; non-flow processes: isothermal, adiabatic (pV^γ constant), constant pressure and volume; p–V diagrams; engine cycles (Otto, diesel), indicator diagrams, "
     "brake and indicated power, efficiency; second law, heat engines, Carnot limit; heat pumps and refrigerators, coefficients of performance.",
     [(r"adiabatic|isothermal|isobaric|isovolumetric", 7), (r"p[–-]v diagram|indicator diagram", 7), (r"heat engine|heat pump|refrigerator", 7), (r"coefficient of performance", 7),
      (r"otto|diesel|four[- ]stroke|petrol engine", 7), (r"brake power|indicated power|friction power", 7), (r"first law of thermodynamics|second law", 6), (r"efficien", 1.5)]),
    # 3.12 Turning points
    ("3.12.1", "discovery-electron", "The discovery of the electron", 13,
     "Cathode rays and thermionic emission; specific charge of the electron by deflection in fields (Thomson); Millikan's oil-drop experiment and the quantisation of charge.",
     [(r"cathode ray|thermionic", 7), (r"specific charge of the electron|e\s*/\s*m", 6), (r"millikan|oil[- ]drop", 8), (r"quantis(ed|ation) of charge", 7), (r"thomson|fine beam tube", 7)]),
    ("3.12.2", "wave-particle", "Wave–particle duality", 13,
     "Newton's corpuscular theory and Huygens' wave theory; Young's evidence; electromagnetic waves (Maxwell, Hertz, Fizeau); the photoelectric effect and its explanation; "
     "matter waves, de Broglie, electron microscopes (TEM, STM).",
     [(r"corpuscular|huygens", 8), (r"maxwell|hertz|fizeau", 7), (r"electron microscope|\btem\b|\bstm\b|scanning tunnelling", 8), (r"de broglie", 4), (r"matter wave", 6)]),
    ("3.12.3", "relativity", "Special relativity", 13,
     "Frames of reference; the Michelson–Morley experiment; Einstein's postulates; time dilation t = t0/√(1 − v²/c²) and the muon evidence; length contraction; mass and energy, "
     "relativistic kinetic energy.",
     [(r"relativ", 6), (r"time dilation", 8), (r"length contraction", 8), (r"michelson|morley|ether|aether", 8), (r"inertial frame|frame of reference", 6), (r"proper time", 7), (r"muon", 2)]),
    # 3.13 Electronics
    ("3.13.1", "semiconductors-signals", "Semiconductor devices and signals", 14,
     "MOSFETs, Zener diodes, photodiodes, Hall effect sensors; analogue and digital signals, bits, sampling rate and quantisation; analogue signal processing: LC resonant filters, Q factor.",
     [(r"mosfet", 8), (r"zener", 8), (r"photodiode", 7), (r"hall effect", 8), (r"sampling|quantis|bit rate|\bbits?\b", 4), (r"resonant (circuit|filter)|lc circuit|q factor|q-factor", 7),
      (r"analogue|digital signal", 3)]),
    ("3.13.4", "op-amps", "Operational amplifiers", 14,
     "Ideal op-amp properties; comparator, inverting and non-inverting amplifiers, summing amplifier, difference amplifier; real op-amps: open-loop gain, frequency response, gain–bandwidth product.",
     [(r"op[- ]amp|operational amplifier", 8), (r"inverting|non-inverting", 7), (r"comparator", 6), (r"summing amplifier|difference amplifier", 7), (r"open[- ]loop gain|bandwidth", 6), (r"saturat", 3)]),
    ("3.13.5", "digital-communication", "Digital processing and data communication", 14,
     "Combinational logic gates and truth tables; sequential logic: counters, flip-flops; astable and monostable circuits; data communication: modulation (AM, FM), bandwidth, "
     "transmission media, time-division multiplexing.",
     [(r"logic gate|\bnand\b|\bnor\b|\bxor\b|truth table", 7), (r"counter|flip[- ]flop|latch|binary", 5), (r"astable|monostable|555", 7), (r"modulat|\bam\b|\bfm\b|carrier", 5),
      (r"multiplex", 7), (r"transmission|coaxial|twisted pair", 4)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    papers = s["papers"]
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": papers,
                   "order": i, "option": s.get("option"), "rps": [(n, t) for n, sl, t in REQUIRED_PRACTICALS if sl == slug]})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
CORE1 = [t["slug"] for t in TOPICS if t["module"] in (1, 2, 3, 4, 5, 6)]
CORE2 = [t["slug"] for t in TOPICS if t["module"] in (7, 8, 9)]
