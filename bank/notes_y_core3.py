"""Worked exam answers and extra depth for topics that had none in parts 1 and 2."""
from bank.notes_y_core1 import D

H = "Explanations examiners want"

NOTES = [
    D("progressive-waves", [r"Intensity of a wave is proportional to amplitude squared; for a point source it falls as $1/r^2$.", r"Malus's law is not required, but you must explain that a polariser transmits only the component of oscillation in one plane."], [
        (r"Explain why polarisation shows that light is a transverse wave (2)", [r"Polarisation restricts oscillations to one plane perpendicular to the direction of travel.", r"Longitudinal waves oscillate parallel to the direction of travel, so they cannot be polarised."])], H),
    D("stationary-waves", [r"In a pipe closed at one end there is a node at the closed end and an antinode at the open end: $\lambda = 4l$ for the first harmonic, and only odd harmonics occur.", r"Use stroboscopes or a vibration generator with a signal generator to investigate how $f$ depends on length, tension and mass per unit length."], [
        (r"Explain how a stationary wave forms on a guitar string (4)", [r"A wave travels along the string and reflects at the fixed end.", r"The incident and reflected waves have the same frequency and amplitude and travel in opposite directions.", r"They superpose: where they always cancel, nodes form; where they reinforce, antinodes form.", r"Only frequencies for which a whole number of half-wavelengths fit between the fixed ends produce stationary waves."])], H),
    D("refraction", [r"Endoscopes use coherent bundles (fibres in the same relative positions) for images and incoherent bundles for illumination.", r"Pulse broadening limits the bit rate; use a single-mode fibre and a monochromatic source; signal is amplified with repeaters."], [
        (r"Light in a fibre core ($n$ = 1.50) meets cladding ($n$ = 1.45). Find the critical angle (2)", [r"$\sin\theta_c = 1.45/1.50 = 0.967$.", r"$\theta_c = 75°$."])], H),
    D("vectors-moments", [r"For a body in equilibrium under three forces, the forces form a closed triangle when drawn tip-to-tail.", r"Stability: a body topples when its line of action of weight falls outside its base."], [
        (r"A 50 N sign hangs from two cables each at 30° to the horizontal. Find the tension (2)", [r"Vertical: $2T\sin 30° = 50$.", r"$T = 50$ N."])], H),
    D("work-energy", [r"On an incline, work against gravity = $mg\Delta h$ regardless of path; work against friction depends on distance travelled.", r"Power at constant velocity: $P = Fv$ where $F$ equals the resistive force."], [
        (r"A car of mass 1200 kg travels at a steady 25 m s$^{-1}$ against a resistive force of 800 N. Find the power output (2)", [r"Driving force = 800 N at constant velocity.", r"$P = Fv = 800 \times 25 = 20$ kW."])], H),
    D("circuits", [r"Ammeters have very low resistance; voltmeters very high. A potentiometer gives a continuously variable p.d."], [
        (r"Explain how the output of a potential divider containing an NTC thermistor changes as temperature rises (3)", [r"As temperature rises, the thermistor's resistance falls.", r"Its share of the supply p.d. falls, so p.d. across it decreases.", r"So the output across the fixed resistor increases."])], H),
    D("thermal-energy", [r"In an electrical heating experiment, energy supplied = $VIt$; insulation reduces heat loss; plot temperature against time and use the gradient."], [
        (r"Find the energy needed to turn 0.50 kg of ice at 0 °C into water at 20 °C. $l = 3.34 \times 10^5$ J kg$^{-1}$, $c = 4200$ J kg$^{-1}$ K$^{-1}$ (3)", [r"Melting: $Q = ml = 0.50 \times 3.34 \times 10^5 = 1.67 \times 10^5$ J.", r"Heating: $Q = mc\Delta\theta = 0.50 \times 4200 \times 20 = 4.2 \times 10^4$ J.", r"Total $= 2.1 \times 10^5$ J."])], H),
    D("ideal-gases", [r"Brownian motion: smoke particles move randomly due to collisions with air molecules – evidence for kinetic theory.", r"The ideal gas model fails at high pressure and low temperature."], [
        (r"Find the rms speed of helium atoms at 300 K. $m = 6.6 \times 10^{-27}$ kg (2)", [r"$\tfrac12m(c_{rms})^2 = \tfrac32kT$.", r"$c_{rms} = \sqrt{3kT/m} = \sqrt{3 \times 1.38 \times 10^{-23} \times 300/6.6 \times 10^{-27}} = 1.4 \times 10^3$ m s$^{-1}$."])], H),
    D("electric-fields", [r"Electron beams in a uniform field: horizontal velocity constant, vertical acceleration $a = eE/m$."], [
        (r"Find the force between two 2.0 μC charges 0.10 m apart (2)", [r"$F = Q_1Q_2/4\pi\varepsilon_0r^2 = 8.99 \times 10^9 \times (2.0 \times 10^{-6})^2/0.10^2$.", r"$= 3.6$ N (repulsive)."])], H),
    D("capacitors", [r"Charge–time and current–time graphs on discharge are exponential decays; on charging, the p.d. rises asymptotically to the supply p.d."], [
        (r"A 470 μF capacitor discharges through 10 kΩ from 12 V. Find the p.d. after 5.0 s (3)", [r"$RC = 470 \times 10^{-6} \times 10 \times 10^3 = 4.7$ s.", r"$V = 12e^{-5.0/4.7}$.", r"$= 4.2$ V."])], H),
    D("magnetic-fields", [r"Mass spectrometers and cyclotrons use the circular path of charges in a magnetic field."], [
        (r"An electron at $3.0 \times 10^7$ m s$^{-1}$ enters a 2.0 mT field at right angles. Find the radius of its path (2)", [r"$r = mv/BQ = 9.11 \times 10^{-31} \times 3.0 \times 10^7/(2.0 \times 10^{-3} \times 1.60 \times 10^{-19})$.", r"$= 0.085$ m."])], H),
    D("electromagnetic-induction", [r"Explain induction in terms of the conductor cutting field lines or a changing flux linkage."], [
        (r"Explain how a transformer works (4)", [r"An alternating current in the primary coil produces a changing magnetic flux in the iron core.", r"The core links the flux to the secondary coil.", r"The changing flux linkage induces an alternating EMF in the secondary (Faraday's law).", r"The ratio of turns sets the ratio of voltages."])], H),
    D("radioactivity", [r"Use a GM tube and counter; measure count rate over time; correct for background."], [
        (r"A sample has half-life 8.0 days. What fraction remains after 24 days? (2)", [r"24/8 = 3 half-lives.", r"Fraction = $(1/2)^3 = 1/8$."])], H),
    D("nuclear-instability", [r"Excited nuclei release gamma radiation; technetium-99m is a metastable state."], [
        (r"Show that the density of a nucleus does not depend on $A$ (3)", [r"$R = R_0A^{1/3}$, so volume $\propto A$.", r"Mass $\propto A$.", r"Density = mass/volume, so it is constant."])], H),
    D("mass-energy", [r"Atomic mass unit $u = 1.661 \times 10^{-27}$ kg = 931.5 MeV."], [
        (r"Find the binding energy of helium-4. Mass defect = 0.0304 u (2)", [r"$E = 0.0304 \times 931.5$.", r"$= 28.3$ MeV."])], H),
    D("telescopes", [r"Radio telescopes need very large dishes for resolution; interferometry links dishes."], [
        (r"Find the minimum angle resolved by a 2.4 m telescope at 550 nm (2)", [r"$\theta = \lambda/D = 550 \times 10^{-9}/2.4$.", r"$= 2.3 \times 10^{-7}$ rad."])], H),
    D("stars", [r"Use H–R diagrams to show evolutionary paths; type Ia supernovae as standard candles."], [
        (r"A star has $\lambda_{max}$ of 500 nm. Find its surface temperature (2)", [r"$T = 2.9 \times 10^{-3}/500 \times 10^{-9}$.", r"$= 5800$ K."])], H),
    D("cosmology", [r"Quasars: very distant, very powerful sources; dark energy and accelerating expansion."], [
        (r"A galaxy recedes at $1.5 \times 10^4$ km s$^{-1}$. $H = 70$ km s$^{-1}$ Mpc$^{-1}$. Find its distance (2)", [r"$d = v/H = 1.5 \times 10^4/70$.", r"$= 210$ Mpc."])], H),
    D("eye-ear", [r"Near point 25 cm, far point infinity for a normal eye."], [
        (r"Find the power of a lens with focal length 0.40 m (1)", [r"$P = 1/f = 2.5$ D."])], H),
    D("medical-imaging", [r"Coupling gel reduces impedance mismatch between transducer and skin."], [
        (r"Explain why a coupling gel is used in ultrasound (2)", [r"Large impedance difference between air and skin reflects almost all ultrasound.", r"Gel has impedance close to skin, so more ultrasound enters the body."])], H),
    D("radionuclide-imaging", [r"Effective half-life: $1/T_E = 1/T_B + 1/T_P$."], [])
    , D("rotational-dynamics", [r"Flywheels store rotational energy; used in regenerative braking."], []),
    D("thermodynamics-engines", [r"Four-stroke petrol and diesel cycles; indicator diagrams."], []),
    D("discovery-electron", [r"Specific charge $e/m = 1.76 \times 10^{11}$ C kg$^{-1}$."], []),
    D("wave-particle", [r"Electron microscopes resolve finer detail because electron wavelengths are small."], []),
    D("relativity", [r"Mass–energy: $E = mc^2/\sqrt{1 - v^2/c^2}$."], []),
]
