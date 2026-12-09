"""More multiple-choice questions (added 2026-12-09), two per Paper 1 / Paper 2 topic. The right answer is written where it
falls naturally; build.py balance_keys() spreads the keys over A–D. Numerical keys were checked in Python."""
from gen.model import M

MCQS = [
    # 3.1
    M("M-UNI-4", "units", r"Which is the SI base unit of the Planck constant?", [r"kg m$^2$ s$^{-1}$", r"kg m s$^{-1}$", r"kg m$^2$ s$^{-2}$", r"J s"], "A", 2, r"J s = kg m$^2$ s$^{-2}$ × s; J s itself is not in base units."),
    M("M-UNI-5", "units", r"Which is the best estimate of the volume of a human body?", [r"7 × 10$^{-4}$ m$^3$", r"7 × 10$^{-3}$ m$^3$", r"7 × 10$^{-2}$ m$^3$", r"7 × 10$^{-1}$ m$^3$"], "C", 3, r"About 70 kg at a density close to that of water (1000 kg m$^{-3}$)."),
    M("M-UNC-4", "uncertainty", r"A wire's diameter is measured as (0.50 ± 0.01) mm. What is the percentage uncertainty in its cross-sectional area?", [r"1%", r"2%", r"4%", r"8%"], "C", 2, r"2% in $d$, doubled because $A \propto d^2$."),
    M("M-UNC-5", "uncertainty", r"Repeating readings and taking a mean reduces", [r"systematic errors", r"zero errors", r"random errors", r"the resolution of the instrument"], "C", 1, r"Averaging reduces the effect of random scatter only."),
    # 3.2
    M("M-PAR-4", "particles", r"Which exchange particle is responsible for the weak interaction in β$^+$ decay?", [r"W$^+$", r"W$^-$", r"Z$^0$", r"virtual photon"], "A", 2, r"p → n + e$^+$ + ν$_e$: positive charge is carried away by a W$^+$."),
    M("M-PAR-5", "particles", r"How many neutrons are in a nucleus of $^{235}_{92}$U?", [r"92", r"143", r"235", r"327"], "B", 1, r"235 − 92 = 143."),
    M("M-PIN-4", "particle-interactions", r"Which particle has a strangeness of +1?", [r"K$^-$", r"K$^+$", r"Σ$^+$", r"Λ$^0$"], "B", 2, r"K$^+$ = u$\bar{\mathrm{s}}$; the anti-strange quark has strangeness +1."),
    M("M-PIN-5", "particle-interactions", r"Which of these is a lepton?", [r"proton", r"pion", r"neutrino", r"kaon"], "C", 1, r"Leptons: electron, muon, neutrinos."),
    M("M-PHE-4", "photoelectric", r"Light of frequency 1.2 × 10$^{15}$ Hz falls on a metal with work function 3.3 × 10$^{-19}$ J. What is the maximum kinetic energy of the photoelectrons?", [r"4.7 × 10$^{-19}$ J", r"8.0 × 10$^{-19}$ J", r"1.1 × 10$^{-18}$ J", r"3.3 × 10$^{-19}$ J"], "A", 2, r"$hf$ = 7.96 × 10$^{-19}$ J; minus 3.3 × 10$^{-19}$ J."),
    M("M-PHE-5", "photoelectric", r"The electronvolt is", [r"a unit of potential difference", r"the energy gained by an electron moving through 1 V", r"the charge on an electron", r"the speed of an electron at 1 V"], "B", 1, r"1 eV = 1.60 × 10$^{-19}$ J."),
    M("M-ENL-4", "energy-levels", r"An atom has four energy levels. What is the maximum number of different photon energies it can emit?", [r"3", r"4", r"6", r"10"], "C", 2, r"Number of pairs of levels = 4 × 3 / 2."),
    M("M-ENL-5", "energy-levels", r"An electron and a proton have the same de Broglie wavelength. Which has the same value for both?", [r"speed", r"kinetic energy", r"momentum", r"specific charge"], "C", 2, r"$\lambda=\frac{h}{p}$."),
    # 3.3
    M("M-WAV-4", "progressive-waves", r"Unpolarised light of intensity $I$ passes through one polarising filter. What is the transmitted intensity?", [r"$I$", r"$\frac{I}{2}$", r"$\frac{I}{4}$", r"0"], "B", 2, r"Half the intensity is removed by a polariser."),
    M("M-WAV-5", "progressive-waves", r"Which quantity is the same for all electromagnetic waves in a vacuum?", [r"frequency", r"wavelength", r"speed", r"photon energy"], "C", 1, r"All travel at $c$ in a vacuum."),
    M("M-STW-4", "stationary-waves", r"A pipe open at both ends has length 0.50 m. The speed of sound is 340 m s$^{-1}$. What is the frequency of its first harmonic?", [r"170 Hz", r"340 Hz", r"680 Hz", r"85 Hz"], "B", 3, r"$\lambda$ = 2 × 0.50 = 1.0 m; $f$ = 340 Hz."),
    M("M-STW-5", "stationary-waves", r"Points between two adjacent nodes of a stationary wave", [r"have the same amplitude", r"oscillate in phase", r"are π rad out of phase", r"do not move"], "B", 2, r"All points in one loop move in phase."),
    M("M-INT-4", "interference", r"In a double-slit experiment the slit separation is halved. The fringe spacing", [r"halves", r"doubles", r"quadruples", r"is unchanged"], "B", 1, r"$w=\frac{\lambda D}{s}$."),
    M("M-INT-5", "interference", r"Two coherent sources produce a minimum where the path difference is", [r"zero", r"one wavelength", r"1.5 wavelengths", r"two wavelengths"], "C", 1, r"Destructive interference: $(n+\frac{1}{2})\lambda$."),
    M("M-REF-4", "refraction", r"Light travels from glass (n = 1.50) into water (n = 1.33). What happens?", [r"It speeds up and bends away from the normal", r"It slows down and bends towards the normal", r"It speeds up and bends towards the normal", r"It is always totally internally reflected"], "A", 2, r"Lower refractive index means a higher speed."),
    M("M-REF-5", "refraction", r"What is the speed of light in glass of refractive index 1.50?", [r"1.5 × 10$^8$ m s$^{-1}$", r"2.0 × 10$^8$ m s$^{-1}$", r"3.0 × 10$^8$ m s$^{-1}$", r"4.5 × 10$^8$ m s$^{-1}$"], "B", 1, r"$v=\frac{c}{n}$."),
    # 3.4
    M("M-VEC-4", "vectors-moments", r"Two forces of 3 N and 4 N act at right angles. What is the magnitude of the resultant?", [r"1 N", r"5 N", r"7 N", r"12 N"], "B", 1, r"Pythagoras."),
    M("M-VEC-5", "vectors-moments", r"A 0.40 m spanner is used with a force of 50 N at 30° to the spanner. What is the moment about the nut?", [r"10 N m", r"17 N m", r"20 N m", r"5 N m"], "A", 3, r"Perpendicular component = 50 sin 30° = 25 N; 25 × 0.40."),
    M("M-MOT-4", "motion-projectiles", r"A ball is dropped from rest. How far does it fall in the third second? ($g$ = 9.81 m s$^{-2}$)", [r"9.8 m", r"24.5 m", r"44.1 m", r"14.7 m"], "B", 3, r"$s(3)-s(2)$ = 44.1 − 19.6 m."),
    M("M-MOT-5", "motion-projectiles", r"The area under an acceleration–time graph gives", [r"displacement", r"change in velocity", r"force", r"jerk"], "B", 1, r"$\Delta v=\int a\,dt$."),
    M("M-NEW-4", "newtons-laws", r"A 2.0 kg mass is pulled with 10 N against a 4.0 N friction force. Its acceleration is", [r"2.0 m s$^{-2}$", r"3.0 m s$^{-2}$", r"5.0 m s$^{-2}$", r"7.0 m s$^{-2}$"], "B", 1, r"Resultant 6.0 N ÷ 2.0 kg."),
    M("M-NEW-5", "newtons-laws", r"The area under a force–time graph represents", [r"work done", r"power", r"impulse", r"kinetic energy"], "C", 1, r"Impulse = change in momentum."),
    M("M-WEP-4", "work-energy", r"A 1200 kg car accelerates from 10 m s$^{-1}$ to 20 m s$^{-1}$. What is the work done on it?", [r"6.0 × 10$^4$ J", r"1.2 × 10$^5$ J", r"1.8 × 10$^5$ J", r"2.4 × 10$^5$ J"], "C", 2, r"½ × 1200 × (400 − 100)."),
    M("M-WEP-5", "work-energy", r"A car moves at a constant 30 m s$^{-1}$ against a total resistive force of 600 N. Its useful power output is", [r"20 W", r"18 kW", r"9.0 kW", r"36 kW"], "B", 1, r"$P=Fv$."),
    M("M-MAT-4", "materials", r"Two wires of the same material and length are loaded with the same force. Wire X has twice the diameter of wire Y. The extension of X is", [r"$\frac{1}{4}$ of Y's", r"$\frac{1}{2}$ of Y's", r"twice Y's", r"4 times Y's"], "A", 3, r"Area is 4 times larger, so stress and strain are quartered."),
    M("M-MAT-5", "materials", r"The gradient of a force–extension graph for a spring is the", [r"Young modulus", r"spring constant", r"strain energy", r"breaking stress"], "B", 1, r"$F=k\Delta L$."),
    # 3.5
    M("M-ELE-4", "current-resistance", r"A wire is stretched to twice its length with its volume unchanged. Its resistance becomes", [r"half", r"the same", r"twice", r"four times"], "D", 4, r"Length doubles and area halves: $R=\frac{\rho L}{A}$ rises by 4."),
    M("M-ELE-5", "current-resistance", r"Which component's resistance falls as light intensity increases?", [r"thermistor", r"LDR", r"diode", r"filament lamp"], "B", 1, r"Light-dependent resistor."),
    M("M-CIR-4", "circuits", r"Three 6.0 Ω resistors are connected in parallel. Their combined resistance is", [r"2.0 Ω", r"3.0 Ω", r"6.0 Ω", r"18 Ω"], "A", 1, r"$\frac{1}{R}=\frac{3}{6}$."),
    M("M-CIR-5", "circuits", r"A 12 V supply is connected across 2.0 kΩ and 4.0 kΩ resistors in series. The pd across the 4.0 kΩ resistor is", [r"4.0 V", r"6.0 V", r"8.0 V", r"12 V"], "C", 1, r"$\frac{4}{6}$ × 12."),
    M("M-EMF-4", "emf-internal-resistance", r"A battery of emf 6.0 V gives a terminal pd of 5.4 V when the current is 0.30 A. Its internal resistance is", [r"0.5 Ω", r"1.8 Ω", r"2.0 Ω", r"18 Ω"], "C", 2, r"Lost volts 0.6 V ÷ 0.30 A."),
    M("M-EMF-5", "emf-internal-resistance", r"Maximum power is delivered to an external resistor when its resistance equals", [r"zero", r"the internal resistance", r"twice the internal resistance", r"infinity"], "B", 3, r"Maximum power transfer theorem."),
    # 3.6
    M("M-CRM-4", "circular-motion", r"A car travels round a bend of radius 50 m at 15 m s$^{-1}$. Its centripetal acceleration is", [r"0.3 m s$^{-2}$", r"3.3 m s$^{-2}$", r"4.5 m s$^{-2}$", r"750 m s$^{-2}$"], "C", 1, r"$\frac{v^2}{r}$ = 225 / 50."),
    M("M-CRM-5", "circular-motion", r"An object goes round a circle twice as fast (double the angular speed) at the same radius. The centripetal force needed", [r"doubles", r"quadruples", r"halves", r"is unchanged"], "B", 2, r"$F=m\omega^2r$."),
    M("M-SHM-4", "shm", r"The period of a simple pendulum on the Moon ($g$ = 1.6 m s$^{-2}$) compared with on Earth is about", [r"6 times longer", r"2.5 times longer", r"the same", r"2.5 times shorter"], "B", 3, r"$T \propto \frac{1}{\sqrt{g}}$: $\sqrt{9.81/1.6}$ ≈ 2.5."),
    M("M-SHM-5", "shm", r"In SHM, the velocity is maximum when the displacement is", [r"maximum", r"zero", r"half the amplitude", r"negative"], "B", 1, r"$v=\pm\omega\sqrt{A^2-x^2}$."),
    M("M-THE-4", "thermal-energy", r"Which quantity has the unit J kg$^{-1}$?", [r"specific heat capacity", r"specific latent heat", r"heat capacity", r"internal energy"], "B", 1, r"$Q=ml$."),
    M("M-THE-5", "thermal-energy", r"How much energy is needed to raise the temperature of 0.50 kg of copper (c = 390 J kg$^{-1}$ K$^{-1}$) by 20 K?", [r"390 J", r"3.9 kJ", r"7.8 kJ", r"39 kJ"], "B", 1, r"0.50 × 390 × 20."),
    M("M-GAS-6", "ideal-gases", r"The absolute temperature of an ideal gas is doubled. The rms speed of its molecules", [r"doubles", r"increases by a factor of $\sqrt{2}$", r"quadruples", r"is unchanged"], "B", 2, r"$c_{rms} \propto \sqrt{T}$."),
    M("M-GAS-7", "ideal-gases", r"What is the volume of 1.0 mol of ideal gas at 273 K and 1.0 × 10$^5$ Pa?", [r"0.0022 m$^3$", r"0.022 m$^3$", r"0.22 m$^3$", r"22 m$^3$"], "B", 2, r"$V=\frac{nRT}{p}$ = 8.31 × 273 / 10$^5$."),
    # 3.7
    M("M-GRA-6", "gravitational-fields", r"A planet has twice the mass and twice the radius of the Earth. The gravitational field strength at its surface is", [r"4.9 N kg$^{-1}$", r"9.8 N kg$^{-1}$", r"19.6 N kg$^{-1}$", r"2.5 N kg$^{-1}$"], "A", 3, r"$g \propto \frac{M}{r^2}$: 2/4 = 0.5."),
    M("M-GRA-7", "gravitational-fields", r"The gravitational potential energy of a satellite in orbit is", [r"positive and increases as it gets closer", r"negative and increases (becomes less negative) as it moves further away", r"zero at the Earth's surface", r"independent of its mass"], "B", 2, r"$E_p=-\frac{GMm}{r}$."),
    M("M-ELF-4", "electric-fields", r"The distance between two point charges is tripled. The force between them becomes", [r"$\frac{1}{3}$", r"$\frac{1}{9}$", r"3 times", r"9 times"], "B", 1, r"Inverse-square law."),
    M("M-ELF-5", "electric-fields", r"An electron is accelerated through 500 V. Its kinetic energy gain is", [r"500 J", r"500 eV", r"8.0 × 10$^{-17}$ eV", r"3.1 × 10$^{21}$ J"], "B", 1, r"$E=eV$."),
    M("M-CAP-4", "capacitors", r"A capacitor discharges through a resistor. After one time constant the charge remaining is about", [r"10%", r"37%", r"50%", r"63%"], "B", 1, r"$e^{-1}$ = 0.37."),
    M("M-CAP-5", "capacitors", r"The pd across a capacitor is doubled. The energy stored", [r"halves", r"doubles", r"quadruples", r"is unchanged"], "C", 1, r"$E=\frac{1}{2}CV^2$."),
    M("M-MAG-4", "magnetic-fields", r"A charged particle moves parallel to a uniform magnetic field. The magnetic force on it is", [r"maximum", r"zero", r"along the field", r"perpendicular to the field and the velocity"], "B", 1, r"$F=BQv\sin\theta$ with θ = 0."),
    M("M-MAG-5", "magnetic-fields", r"The unit of magnetic flux is", [r"T", r"Wb", r"T m$^{-2}$", r"N A$^{-1}$"], "B", 1, r"Weber = T m$^2$."),
    M("M-IND-4", "electromagnetic-induction", r"The speed of rotation of a generator coil is doubled. The peak emf", [r"doubles and the frequency doubles", r"doubles and the frequency is unchanged", r"quadruples", r"is unchanged and the frequency doubles"], "A", 2, r"$\varepsilon_0=BAN\omega$ and $f=\frac{\omega}{2\pi}$."),
    M("M-IND-5", "electromagnetic-induction", r"An ideal transformer has 100 primary turns and 500 secondary turns. The primary current is 5.0 A. The secondary current is", [r"1.0 A", r"5.0 A", r"25 A", r"0.20 A"], "A", 2, r"Power is conserved: $I_s=\frac{N_p}{N_s}I_p$."),
    # 3.8
    M("M-RAD-4", "radioactivity", r"A sample has an activity of 800 Bq. Its half-life is 2.0 hours. What is its activity after 6.0 hours?", [r"100 Bq", r"200 Bq", r"267 Bq", r"400 Bq"], "A", 1, r"Three half-lives: 800 → 400 → 200 → 100."),
    M("M-RAD-5", "radioactivity", r"Which radiation is most strongly ionising?", [r"alpha", r"beta-minus", r"beta-plus", r"gamma"], "A", 1, r"Large charge and mass, slow-moving."),
    M("M-NUC-4", "nuclear-instability", r"$^{238}_{92}$U decays by alpha emission. The daughter nucleus is", [r"$^{234}_{90}$Th", r"$^{234}_{92}$U", r"$^{238}_{90}$Th", r"$^{236}_{91}$Pa"], "A", 1, r"A falls by 4, Z by 2."),
    M("M-NUC-5", "nuclear-instability", r"Nuclear radius is proportional to", [r"$A$", r"$A^{1/2}$", r"$A^{1/3}$", r"$A^{3}$"], "C", 1, r"$R=R_0A^{1/3}$: nuclear density is constant."),
    M("M-MEN-4", "mass-energy", r"The mass defect of a nucleus is 0.0300 u. Its binding energy is", [r"2.79 MeV", r"27.9 MeV", r"279 MeV", r"0.0300 MeV"], "B", 1, r"0.0300 × 931.5 MeV."),
    M("M-MEN-5", "mass-energy", r"Which nucleus has the greatest binding energy per nucleon?", [r"$^{4}_{2}$He", r"$^{56}_{26}$Fe", r"$^{235}_{92}$U", r"$^{2}_{1}$H"], "B", 1, r"Iron-56 is near the peak of the curve."),
    # practical
    M("M-PRA-4", "practical", r"A micrometer reading has a zero error of +0.02 mm. A reading of 2.37 mm should be recorded as", [r"2.35 mm", r"2.37 mm", r"2.39 mm", r"2.37 ± 0.02 mm"], "A", 2, r"Subtract a positive zero error."),
    M("M-PRA-5", "practical", r"A graph of $\log y$ against $\log x$ is a straight line of gradient 3. The relationship is", [r"$y \propto 3x$", r"$y \propto x^3$", r"$y \propto 3^x$", r"$y \propto x^{1/3}$"], "B", 3, r"$\log y=n\log x+\log k$ for $y=kx^n$."),
]
