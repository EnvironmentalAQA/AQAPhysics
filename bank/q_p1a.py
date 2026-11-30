"""Paper 1: measurements and their errors (3.1); particles and radiation (3.2).
Constants as in the AQA data booklet: e = 1.60 × 10⁻¹⁹ C, h = 6.63 × 10⁻³⁴ J s, c = 3.00 × 10⁸ m s⁻¹, mₑ = 9.11 × 10⁻³¹ kg."""
from gen.model import Q, P, T

QUESTIONS = [
    # ------------------------------------------------------------------ units
    Q("UNI-01", "units", title="Base units and homogeneity", parts=[
        P(r"Express the unit of the Young modulus in SI base units.", 2,
          [r"Pa = N m$^{-2}$ (or stress / strain with strain unitless);", r"kg m$^{-1}$ s$^{-2}$;"], d=2),
        P(r"Show that the equation $E_k=\frac{1}{2}mv^2$ is homogeneous with respect to units.", 2,
          [r"Right-hand side: kg × (m s$^{-1}$)$^2$ = kg m$^2$ s$^{-2}$;", r"Left-hand side: J = N m = kg m s$^{-2}$ × m = kg m$^2$ s$^{-2}$, so both sides match;"], d=2),
        P(r"Estimate the kinetic energy of a sprinter running at top speed. Show your reasoning.", 2,
          [r"Sensible values used, e.g. $m$ = 60–90 kg and $v$ = 8–12 m s$^{-1}$;", r"Answer in the range 2 × 10$^3$ to 7 × 10$^3$ J;"], d=2),
    ]),
    Q("UNI-02", "units", title="Converting energy units", parts=[
        P(r"Convert an energy of 3.2 MeV into joules.", 1, [r"5.1 × 10$^{-13}$ J;"], d=1, answer=r"5.1 × 10$^{-13}$ J", unit="J"),
        P(r"A kettle rated at 2.4 kW is switched on for 3.0 minutes. Calculate the energy transferred in kW h and in J.", 2,
          [r"0.12 kW h;", r"4.3 × 10$^5$ J;"], d=1),
        P(r"The drag force on a car is $F=\frac{1}{2}\rho C A v^2$, where $\rho$ is the density of air, $A$ the frontal area and $v$ the speed. Show that the drag coefficient $C$ has no units.", 3,
          [r"Units of $\rho A v^2$: kg m$^{-3}$ × m$^2$ × m$^2$ s$^{-2}$;", r"= kg m s$^{-2}$, which is the unit of force (N);", r"So $C$ must be dimensionless / has no unit;"], d=3),
    ]),
    Q("UNI-03", "units", title="Prefixes, standard form and orders of magnitude", parts=[
        P(r"Red light has a wavelength of 650 nm. Calculate its frequency.", 2, [r"4.6 × 10$^{14}$ Hz;", r"Use of $f=\frac{c}{\lambda}$ with $\lambda$ = 6.50 × 10$^{-7}$ m;"], d=1,
          answer=r"4.6 × 10$^{14}$ Hz", unit="Hz"),
        P(r"The diameter of an atom is about 10$^{-10}$ m and that of a nucleus about 10$^{-15}$ m. State the ratio of these diameters as an order of magnitude.", 1, [r"10$^5$;"], d=1),
        P(r"State the SI base units of (i) charge and (ii) potential difference.", 3,
          [r"Charge: A s;", r"pd = energy / charge = kg m$^2$ s$^{-2}$ / (A s);", r"kg m$^2$ s$^{-3}$ A$^{-1}$;"], d=3),
    ]),
    # ------------------------------------------------------------------ uncertainty
    Q("UNC-01", "uncertainty", title="Uncertainty in a micrometer reading", also=["practical"], parts=[
        P(r"A student measures the diameter of a wire at five places with a micrometer: 0.38 mm, 0.40 mm, 0.39 mm, 0.41 mm, 0.37 mm. Calculate the mean diameter and its percentage uncertainty.", 3,
          [r"Mean = 0.39 mm;", r"Uncertainty = half the range = ±0.02 mm;", r"Percentage uncertainty = 5% (accept 5.1%);"], d=2),
        P(r"Determine the percentage uncertainty in the cross-sectional area of the wire.", 1, [r"10% (2 × their percentage uncertainty in $d$);"], d=2),
        P(r"State why the student measured the diameter at several places along the wire.", 1, [r"The wire may not be uniform / to reduce the effect of random error;"], d=1),
        P(r"State one check the student should make before using the micrometer.", 1, [r"Check for zero error (close the jaws and read the scale);"], d=1),
    ]),
    Q("UNC-02", "uncertainty", title="Combining uncertainties", parts=[
        P(r"A resistor has a pd of (6.0 ± 0.1) V across it and a current of (0.40 ± 0.02) A in it. Calculate its resistance and the absolute uncertainty in the resistance.", 3,
          [r"$R$ = 15 Ω;", r"Percentage uncertainties 1.7% and 5% added = 6.7%;", r"Absolute uncertainty ±1 Ω;"], d=3),
        P(r"Explain the difference between a systematic error and a random error, giving an example of each.", 2,
          [r"Systematic: affects every reading by the same amount / in the same direction, e.g. zero error;", r"Random: unpredictable scatter about the true value, e.g. reaction time;"], d=2),
        P(r"Explain the difference between precision and accuracy.", 2,
          [r"Precision: measurements are close to each other / little spread;", r"Accuracy: measurement is close to the true value;"], d=2),
    ]),
    Q("UNC-03", "uncertainty", title="Uncertainty from a gradient", also=["shm", "practical"], parts=[
        P(r"A student plots $T^2$ against $l$ for a simple pendulum, where $T=2\pi\sqrt{\frac{l}{g}}$. Explain why the graph should be a straight line through the origin.", 2,
          [r"$T^2=\frac{4\pi^2}{g}l$ so $T^2 \propto l$;", r"Compare with $y=mx$: gradient $\frac{4\pi^2}{g}$, no intercept;"], d=2),
        P(r"The gradient of the best-fit line is 4.02 s$^2$ m$^{-1}$ and the steepest acceptable line has gradient 4.18 s$^2$ m$^{-1}$. Calculate $g$ and its absolute uncertainty.", 4,
          [r"$g=\frac{4\pi^2}{\mathrm{gradient}}$;", r"$g$ = 9.82 m s$^{-2}$;", r"Worst value $\frac{4\pi^2}{4.18}$ = 9.44 m s$^{-2}$;", r"Uncertainty ±0.4 m s$^{-2}$;"], d=3),
    ]),
    # ------------------------------------------------------------------ particles
    Q("PAR-01", "particles", title="Specific charge and beta decay", parts=[
        P(r"A nucleus of sodium is represented by $^{23}_{11}\mathrm{Na}$. State the number of protons and neutrons in this nucleus.", 1, [r"11 protons and 12 neutrons;"], d=1),
        P(r"Calculate the specific charge of the $^{23}_{11}\mathrm{Na}$ nucleus. Take the mass of a nucleon as 1.67 × 10$^{-27}$ kg.", 3,
          [r"4.6 × 10$^7$ C kg$^{-1}$;", r"Charge = 11 × 1.60 × 10$^{-19}$ C;", r"Mass = 23 × 1.67 × 10$^{-27}$ kg;"], d=2, answer=r"4.6 × 10$^7$ C kg$^{-1}$", unit=r"C kg$^{-1}$"),
        P(r"State what is meant by isotopes.", 1, [r"Nuclei with the same number of protons but different numbers of neutrons;"], d=1),
        P(r"Sodium-24 decays by β$^-$ emission to magnesium. Write the equation for this decay.", 2,
          [r"$^{24}_{11}\mathrm{Na} \rightarrow\ ^{24}_{12}\mathrm{Mg}+\ ^{0}_{-1}\mathrm{e}$;", r"$+\ \bar{\nu}_e$ (electron antineutrino);"], d=2),
    ]),
    Q("PAR-02", "particles", title="Annihilation and pair production", parts=[
        P(r"An electron and a positron, both at rest, annihilate. Explain why two photons are produced rather than one.", 2,
          [r"Total momentum before is zero;", r"Two photons moving in opposite directions conserve momentum (one photon would have non-zero momentum);"], d=3),
        P(r"The rest energy of an electron is 0.511 MeV. Calculate the wavelength of each photon.", 3,
          [r"2.4 × 10$^{-12}$ m;", r"$E$ = 0.511 × 10$^6$ × 1.60 × 10$^{-19}$ = 8.18 × 10$^{-14}$ J;", r"Use of $\lambda=\frac{hc}{E}$;"], d=3, answer=r"2.4 × 10$^{-12}$ m", unit="m"),
        P(r"State the minimum energy of a photon that can produce a proton–antiproton pair. The rest energy of a proton is 938 MeV.", 2,
          [r"2 × 938 MeV;", r"1876 MeV (accept 1880 MeV or 3.0 × 10$^{-10}$ J);"], d=2),
    ]),
    Q("PAR-03", "particles", title="The strong force and decay", parts=[
        P(r"Describe how the strong nuclear force between two nucleons varies with their separation.", 3,
          [r"Repulsive below about 0.5 fm;", r"Attractive from about 0.5 fm up to about 3 fm;", r"Negligible / zero beyond about 3 fm (short range);"], d=2),
        P(r"Radium-226 ($^{226}_{88}\mathrm{Ra}$) decays by alpha emission to radon. Write an equation for this decay.", 2,
          [r"$^{226}_{88}\mathrm{Ra} \rightarrow\ ^{222}_{86}\mathrm{Rn}$;", r"$+\ ^{4}_{2}\alpha$ (or He);"], d=1),
        P(r"Explain why the existence of the neutrino was hypothesised to account for beta decay.", 2,
          [r"Beta particles are emitted with a range of kinetic energies (continuous spectrum);", r"So another particle must carry away the remaining energy (to conserve energy);"], d=3),
    ]),
    # ------------------------------------------------------------------ particle interactions
    Q("PIN-01", "particle-interactions", title="Classifying particles", parts=[
        P(r"Classify the proton, the π$^+$ and the muon as baryon, meson or lepton.", 2,
          [r"Proton: baryon;", r"π$^+$: meson and muon: lepton;"], d=1),
        P(r"State the quark composition of the π$^+$ and of the neutron.", 2, [r"π$^+$: u $\bar{\mathrm{d}}$;", r"neutron: udd;"], d=1),
        P(r"Show that the interaction $\mathrm{p}+\mathrm{p} \rightarrow \mathrm{p}+\mathrm{n}+\pi^+$ conserves charge and baryon number.", 2,
          [r"Charge: +1 + 1 = +1 + 0 + 1;", r"Baryon number: 1 + 1 = 1 + 1 + 0;"], d=2),
        P(r"State the exchange particle in β$^-$ decay.", 1, [r"W$^-$ boson;"], d=1),
    ]),
    Q("PIN-02", "particle-interactions", title="Kaon decay", parts=[
        P(r"A K$^+$ meson decays: $\mathrm{K}^+ \rightarrow \mu^+ + \nu_\mu$. State, with a reason, which interaction is responsible.", 2,
          [r"Weak interaction;", r"Strangeness is not conserved / leptons are involved / kaons decay by the weak interaction;"], d=2),
        P(r"Show that lepton number is conserved in this decay.", 2, [r"$L_\mu$: 0 → (−1) + (+1);", r"Total muon lepton number 0 on both sides;"], d=2),
        P(r"State the quark structure of the K$^+$.", 1, [r"u $\bar{\mathrm{s}}$;"], d=1),
        P(r"Kaons can be produced in a collision of two protons. Explain why kaons are produced in pairs.", 1, [r"Strangeness is conserved in the strong interaction, so an s and an $\bar{\mathrm{s}}$ are made together;"], d=4),
    ]),
    Q("PIN-03", "particle-interactions", title="Electron capture", parts=[
        P(r"In electron capture, $\mathrm{p}+\mathrm{e}^- \rightarrow \mathrm{n}+\nu_e$. Name the exchange particle involved.", 1, [r"W boson (W$^+$ from proton or W$^-$ from electron);"], d=2),
        P(r"Show that charge, baryon number and lepton number are all conserved.", 3,
          [r"Charge: +1 − 1 = 0 + 0;", r"Baryon number: 1 + 0 = 1 + 0;", r"Lepton number: 0 + 1 = 0 + 1;"], d=2),
        P(r"State the exchange particle for (i) the electromagnetic interaction and (ii) the strong interaction between nucleons.", 2,
          [r"(i) virtual photon;", r"(ii) pion (accept gluon);"], d=1),
    ]),
    # ------------------------------------------------------------------ photoelectric effect
    Q("PHE-01", "photoelectric", title="Photoelectric emission from zinc", parts=[
        P(r"Ultraviolet light of wavelength 200 nm is shone on a zinc plate. Zinc has a work function of 4.3 eV. Calculate the energy of a photon in eV.", 2,
          [r"6.2 eV;", r"$E=\frac{hc}{\lambda}$ = 9.95 × 10$^{-19}$ J;"], d=2, answer="6.2 eV", unit="eV"),
        P(r"Calculate the maximum kinetic energy of the emitted electrons in J.", 2, [r"3.1 × 10$^{-19}$ J;", r"6.2 − 4.3 = 1.9 eV;"], d=2, answer=r"3.1 × 10$^{-19}$ J", unit="J"),
        P(r"State the stopping potential.", 1, [r"1.9 V (ecf);"], d=2),
        P(r"Explain why visible light does not cause emission from zinc, however intense it is.", 2,
          [r"Visible photons have energy less than the work function;", r"Each electron absorbs one photon, so increasing intensity (more photons) does not help;"], d=3),
    ]),
    Q("PHE-02", "photoelectric", title="Threshold frequency and intensity", parts=[
        P(r"A metal has a work function of 2.3 eV. Calculate its threshold frequency.", 2, [r"5.6 × 10$^{14}$ Hz;", r"$f_0=\frac{\phi}{h}$ with $\phi$ = 3.68 × 10$^{-19}$ J;"], d=2,
          answer=r"5.6 × 10$^{14}$ Hz", unit="Hz"),
        P(r"A graph of maximum kinetic energy of photoelectrons against frequency is a straight line. State what the gradient and the intercept on the energy axis represent.", 2,
          [r"Gradient = Planck constant $h$;", r"Intercept = −work function;"], d=2),
        P(r"Explain why most photoelectrons have less than the maximum kinetic energy.", 1, [r"They lose energy escaping from below the surface / in collisions;"], d=3),
        P(r"The intensity of the light is doubled. State the effect on the number of electrons emitted per second and on their maximum kinetic energy.", 2,
          [r"Number per second doubles;", r"Maximum kinetic energy unchanged;"], d=2),
    ]),
    Q("PHE-03", "photoelectric", title="Finding the work function", parts=[
        P(r"Light of wavelength 450 nm releases electrons from a metal surface. The stopping potential is 0.85 V. Calculate the work function of the metal in eV.", 3,
          [r"1.9 eV;", r"Photon energy = 4.42 × 10$^{-19}$ J = 2.76 eV;", r"Work function = photon energy − 0.85 eV;"], d=3, answer="1.9 eV", unit="eV"),
        P(r"Explain how the photoelectric effect supports the photon model of light rather than the wave model.", 3,
          [r"Emission is instantaneous (no build-up of energy as waves would need);", r"A threshold frequency exists, independent of intensity;",
           r"Maximum kinetic energy depends on frequency not intensity – one photon gives its energy to one electron;"], d=3),
    ]),
    # ------------------------------------------------------------------ energy levels and duality
    Q("ENL-01", "energy-levels", title="Hydrogen energy levels", figs=[T(["Level $n$", "1", "2", "3", "4"], [["Energy / eV", "−13.6", "−3.40", "−1.51", "−0.85"]], caption="Table 1")], parts=[
        P(r"Table 1 shows energy levels of a hydrogen atom. State the ionisation energy of hydrogen in J.", 1, [r"2.18 × 10$^{-18}$ J;"], d=1),
        P(r"Calculate the wavelength of the photon emitted when an electron moves from level 3 to level 2.", 3,
          [r"6.6 × 10$^{-7}$ m;", r"$\Delta E$ = 1.89 eV = 3.02 × 10$^{-19}$ J;", r"Use of $\lambda=\frac{hc}{\Delta E}$;"], d=2, answer=r"6.6 × 10$^{-7}$ m", unit="m"),
        P(r"State how many different photon energies can be emitted by atoms excited to level 4.", 1, [r"6;"], d=2),
        P(r"An electron with kinetic energy 12.5 eV collides with a hydrogen atom in its ground state. State and explain the highest level to which the atom can be excited.", 2,
          [r"Level 3 (needs 12.09 eV);", r"Level 4 needs 12.75 eV, more than 12.5 eV;"], d=3),
    ]),
    Q("ENL-02", "energy-levels", title="The fluorescent tube", parts=[
        P(r"Explain how a fluorescent tube produces visible light.", 4,
          [r"Electrons are accelerated through the gas and collide with mercury atoms;", r"Mercury atoms are excited (electrons move to higher levels);",
           r"De-excitation emits ultraviolet photons;", r"The coating absorbs UV and de-excites in smaller steps, emitting visible photons;"], d=3),
        P(r"Explain how a line spectrum provides evidence for discrete energy levels in atoms.", 2,
          [r"Only certain wavelengths / frequencies are emitted;", r"Each line corresponds to a specific energy difference $\Delta E=hf$ between levels;"], d=2),
    ]),
    Q("ENL-03", "energy-levels", title="Electron diffraction", parts=[
        P(r"Electrons are accelerated from rest through a pd of 150 V. Calculate their de Broglie wavelength.", 4,
          [r"1.0 × 10$^{-10}$ m;", r"$E_k$ = 150 × 1.60 × 10$^{-19}$ = 2.4 × 10$^{-17}$ J;", r"$v$ = 7.3 × 10$^6$ m s$^{-1}$;", r"$\lambda=\frac{h}{mv}$;"], d=3,
          answer=r"1.0 × 10$^{-10}$ m", unit="m"),
        P(r"Explain why these electrons are diffracted by a thin crystal of graphite.", 1, [r"Their wavelength is similar to the spacing of atoms in the crystal;"], d=2),
        P(r"The accelerating pd is increased. State and explain the effect on the diffraction rings.", 2,
          [r"Rings get smaller (radius decreases);", r"Electrons faster, so momentum greater and wavelength shorter, so less diffraction;"], d=3),
    ]),
]
