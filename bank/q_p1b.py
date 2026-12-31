"""Paper 1: waves (3.3); mechanics and materials (3.4).  g = 9.81 m s⁻²."""
from gen.model import Q, P, T

QUESTIONS = [
    # ------------------------------------------------------------------ progressive waves
    Q("WAV-01", "progressive-waves", title="Wave speed and phase difference", parts=[
        P(r"A sound wave has a frequency of 250 Hz and a wavelength of 1.36 m. Calculate its speed.", 1, [r"340 m s$^{-1}$;"], d=1, answer=r"340 m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"Calculate the phase difference, in radians, between two points on the wave 0.34 m apart.", 2, [r"$\frac{\pi}{2}$ rad (1.57 rad);", r"$\frac{0.34}{1.36}$ = 0.25 of a cycle × 2π;"], d=2,
          answer=r"$\frac{\pi}{2}$ rad", unit="rad"),
        P(r"State the difference between a transverse wave and a longitudinal wave.", 2,
          [r"Transverse: oscillations perpendicular to the direction of energy transfer;", r"Longitudinal: oscillations parallel to the direction of energy transfer;"], d=1),
        P(r"Explain why sound waves cannot be polarised.", 1, [r"They are longitudinal – oscillations are already along one direction (only transverse waves can be polarised);"], d=2),
    ]),
    Q("WAV-02", "progressive-waves", title="Polarisation", parts=[
        P(r"Unpolarised light passes through two Polaroid filters. Describe and explain what is seen as the second filter is rotated through 90° from the position of maximum transmission.", 3,
          [r"The first filter polarises the light (transmits oscillations in one plane);", r"Intensity decreases as the second filter is rotated;",
           r"At 90° no light is transmitted because the second filter blocks that plane of oscillation;"], d=2),
        P(r"Explain why a TV aerial must be aligned correctly to receive a strong signal.", 2,
          [r"The transmitted radio waves are polarised;", r"The aerial rods must be aligned with the plane of the electric field oscillations;"], d=2),
        P(r"State one property shared by all electromagnetic waves in a vacuum.", 1, [r"Same speed $c$ / transverse / can be polarised / travel without a medium;"], d=1),
    ]),
    Q("WAV-03", "progressive-waves", title="Reading an oscilloscope trace", also=["practical"], parts=[
        P(r"An oscilloscope with a time-base of 0.5 ms div$^{-1}$ shows one complete cycle of a wave across 4.0 divisions. Calculate the frequency.", 2,
          [r"500 Hz;", r"$T$ = 4.0 × 0.5 ms = 2.0 ms;"], d=1, answer="500 Hz", unit="Hz"),
        P(r"The y-gain is 2.0 V div$^{-1}$ and the peak of the trace is 3.0 divisions above the centre line. State the amplitude.", 1, [r"6.0 V;"], d=1),
        P(r"Explain what is meant by two points on a wave being in antiphase.", 2, [r"Phase difference of π rad (180°);", r"One is at a peak while the other is at a trough / moving in opposite directions;"], d=2),
    ]),
    # ------------------------------------------------------------------ stationary waves
    Q("STW-01", "stationary-waves", title="Harmonics on a string", parts=[
        P(r"A string of length 0.80 m is under a tension of 40 N. Its mass per unit length is 4.0 × 10$^{-3}$ kg m$^{-1}$. Calculate the frequency of the first harmonic.", 2,
          [r"62.5 Hz;", r"Use of $f=\frac{1}{2l}\sqrt{\frac{T}{\mu}}$;"], d=2, answer="62.5 Hz", unit="Hz"),
        P(r"State the frequency of the third harmonic.", 1, [r"190 Hz (187.5 Hz);"], d=1),
        P(r"Explain how a stationary wave is formed on the string.", 3,
          [r"Wave travels along the string and reflects at the fixed end;", r"Two waves of the same frequency (and amplitude) travel in opposite directions;",
           r"They superpose / interfere, giving nodes where they always cancel and antinodes where the amplitude is maximum;"], d=2),
        P(r"State one difference between a stationary wave and a progressive wave.", 1,
          [r"Stationary waves do not transfer energy / have nodes / amplitude varies with position / points between adjacent nodes are in phase;"], d=1),
    ]),
    Q("STW-02", "stationary-waves", title="Stationary microwaves", parts=[
        P(r"Microwaves of wavelength 3.0 cm are reflected back towards a transmitter by a metal plate. A probe moved along the line between them detects maxima and minima. State the distance between adjacent minima.", 1,
          [r"1.5 cm;"], d=1),
        P(r"Explain why minima are detected.", 2, [r"Incident and reflected waves superpose to form a stationary wave;", r"At nodes the waves are always in antiphase so cancel;"], d=2),
        P(r"State the phase difference between two points on either side of a node, and between two points between the same pair of adjacent nodes.", 2,
          [r"Either side of a node: π rad / antiphase;", r"Between the same pair of nodes: zero / in phase;"], d=3),
    ]),
    Q("STW-03", "stationary-waves", title="Required practical 1", also=["practical"], parts=[
        P(r"For a string at constant tension, the first-harmonic frequency is 120 Hz when the vibrating length is 0.50 m. Predict the frequency when the length is 0.75 m.", 2,
          [r"80 Hz;", r"$f \propto \frac{1}{l}$;"], d=2, answer="80 Hz", unit="Hz"),
        P(r"Describe how the mass per unit length of the string can be measured.", 2,
          [r"Measure the mass of a (long) length of the same string on a balance;", r"Measure that length with a metre rule and divide mass by length;"], d=2),
        P(r"Describe how the student can make sure the string is vibrating at its first harmonic.", 2,
          [r"Adjust the signal generator frequency until there is one loop / maximum amplitude;", r"With nodes only at the ends (use a stroboscope to check);"], d=2),
    ]),
    # ------------------------------------------------------------------ interference and diffraction
    Q("INT-01", "interference", title="Young's double slits", also=["practical"], parts=[
        P(r"Light passes through two slits 0.50 mm apart. Fringes are seen on a screen 2.4 m away with a fringe spacing of 3.0 mm. Calculate the wavelength.", 3,
          [r"6.3 × 10$^{-7}$ m;", r"Use of $w=\frac{\lambda D}{s}$;", r"Correct substitution in metres;"], d=2, answer=r"6.3 × 10$^{-7}$ m", unit="m"),
        P(r"State the effect on the fringe spacing of moving the screen further from the slits.", 1, [r"Spacing increases;"], d=1),
        P(r"Explain why the student measured across ten fringe spacings.", 1, [r"Reduces the percentage uncertainty in $w$;"], d=2),
        P(r"State one safety precaution when using a laser.", 1, [r"Do not look into the beam / avoid reflections / warning sign;"], d=1),
    ]),
    Q("INT-02", "interference", title="A diffraction grating", parts=[
        P(r"Light of wavelength 589 nm is incident normally on a grating with 600 lines per mm. Calculate the angle of the first-order maximum.", 3,
          [r"20.7°;", r"$d$ = 1.67 × 10$^{-6}$ m;", r"Use of $d\sin\theta=n\lambda$;"], d=2, answer="20.7°", unit="°"),
        P(r"Determine the highest order of maximum that can be seen.", 2, [r"$\frac{d}{\lambda}$ = 2.8;", r"Second order;"], d=3),
        P(r"State what is meant by coherent sources.", 1, [r"Same frequency and constant phase difference;"], d=1),
    ]),
    Q("INT-03", "interference", title="Single-slit diffraction", parts=[
        P(r"Describe the pattern produced when monochromatic light passes through a single narrow slit.", 2,
          [r"Bright central maximum twice as wide as the other maxima;", r"Subsidiary maxima of decreasing intensity, separated by dark fringes;"], d=2),
        P(r"State the effect on the central maximum of (i) a narrower slit, (ii) using blue light instead of red.", 2, [r"(i) wider;", r"(ii) narrower;"], d=2),
        P(r"Describe the pattern seen when white light is used.", 2, [r"White central maximum;", r"Side maxima are spectra with blue closest to the centre;"], d=3),
    ]),
    # ------------------------------------------------------------------ refraction
    Q("REF-01", "refraction", title="Refraction and critical angle", parts=[
        P(r"Glass has a refractive index of 1.52. Calculate the speed of light in the glass.", 1, [r"1.97 × 10$^8$ m s$^{-1}$;"], d=1, answer=r"1.97 × 10$^8$ m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"A ray in air meets the glass at an angle of incidence of 40°. Calculate the angle of refraction.", 2, [r"25.0°;", r"Use of $n_1\sin\theta_1=n_2\sin\theta_2$;"], d=1,
          answer="25.0°", unit="°"),
        P(r"Calculate the critical angle for the glass–air boundary.", 2, [r"41.1°;", r"$\sin c=\frac{1}{1.52}$;"], d=1, answer="41.1°", unit="°"),
    ]),
    Q("REF-02", "refraction", title="Step-index optical fibres", parts=[
        P(r"An optical fibre has a core of refractive index 1.50 and cladding of refractive index 1.45. Calculate the critical angle at the core–cladding boundary.", 2,
          [r"75.2°;", r"$\sin c=\frac{n_2}{n_1}=\frac{1.45}{1.50}$;"], d=2, answer="75.2°", unit="°"),
        P(r"Give two reasons why the core is surrounded by cladding.", 2, [r"Protects the core from scratches (which would let light escape);", r"Prevents crossover of signals between fibres / keeps the critical angle the same;"], d=2),
        P(r"Explain what is meant by modal dispersion and how it can be reduced.", 3,
          [r"Rays take different paths through the core (different angles);", r"So arrive at different times and the pulse spreads / broadens;", r"Reduce by using a narrower core (monomode) / cladding with $n$ closer to the core;"], d=3),
    ]),
    Q("REF-03", "refraction", title="Dispersion and total internal reflection", parts=[
        P(r"Explain how material dispersion causes a pulse of white light to broaden in an optical fibre.", 2,
          [r"Different wavelengths travel at different speeds in the glass (refractive index depends on wavelength);", r"So they arrive at different times;"], d=3),
        P(r"State one cause of a reduction in the amplitude of the signal in a fibre.", 1, [r"Absorption (by the glass / impurities);"], d=1),
        P(r"Light travels in water ($n$ = 1.33) towards the surface at an angle of incidence of 55°. Determine whether it escapes into the air.", 2,
          [r"Critical angle = 48.8°;", r"55° > 48.8° so total internal reflection – it does not escape;"], d=2),
    ]),
    # ------------------------------------------------------------------ vectors, moments
    Q("VEC-01", "vectors-moments", title="Adding and resolving vectors", parts=[
        P(r"Forces of 5.0 N and 12 N act at right angles on a point. Calculate the magnitude and direction of the resultant.", 3,
          [r"13 N;", r"Use of $\tan\theta=\frac{12}{5}$;", r"67° to the 5.0 N force;"], d=1),
        P(r"A force of 20 N acts at 30° above the horizontal. Calculate its horizontal and vertical components.", 2, [r"Horizontal 17 N;", r"Vertical 10 N;"], d=1),
    ]),
    Q("VEC-02", "vectors-moments", title="Moments and couples", parts=[
        P(r"A uniform beam of length 4.0 m and weight 300 N rests on a pivot 1.0 m from end A. A load hung at A balances the beam. Calculate the weight of the load.", 2,
          [r"300 N;", r"Moments about the pivot: $W$ × 1.0 = 300 × 1.0;"], d=2, answer="300 N", unit="N"),
        P(r"Two forces of 15 N form a couple, 0.20 m apart. Calculate the torque of the couple.", 2, [r"3.0 N m;", r"Torque = one force × perpendicular distance between them;"], d=1,
          answer="3.0 N m", unit="N m"),
        P(r"State the principle of moments.", 1, [r"For a body in equilibrium the sum of clockwise moments about any point equals the sum of anticlockwise moments about that point;"], d=1),
        P(r"Define the centre of mass of a body.", 1, [r"The point at which the whole weight of the body can be considered to act;"], d=1),
    ]),
    Q("VEC-03", "vectors-moments", title="A picture on two strings", parts=[
        P(r"A picture of weight 40 N hangs in equilibrium from two strings, each at 30° to the horizontal. Calculate the tension in each string.", 3,
          [r"40 N;", r"Resolves vertically: $2T\sin 30°$ = 40;", r"Horizontal components cancel / symmetry;"], d=2, answer="40 N", unit="N"),
        P(r"Explain why the strings can never be exactly horizontal.", 1, [r"A horizontal string has no vertical component, so the weight could not be balanced (would need infinite tension);"], d=3),
    ]),
    # ------------------------------------------------------------------ motion and projectiles
    Q("MOT-01", "motion-projectiles", title="A kicked ball", parts=[
        P(r"A ball is kicked from the ground at 18 m s$^{-1}$ at 35° above the horizontal. Ignoring air resistance, calculate the time of flight.", 2,
          [r"2.1 s;", r"Vertical component 10.3 m s$^{-1}$ and $t=\frac{2u_y}{g}$;"], d=2, answer="2.1 s", unit="s"),
        P(r"Calculate the horizontal range.", 2, [r"31 m;", r"Horizontal component 14.7 m s$^{-1}$ × time;"], d=2, answer="31 m", unit="m"),
        P(r"Calculate the maximum height.", 1, [r"5.4 m;"], d=2, answer="5.4 m", unit="m"),
        P(r"State and explain the effect of air resistance on the range.", 2, [r"Range decreases;", r"Air resistance opposes motion, reducing the horizontal velocity (and the height reached);"], d=2),
    ]),
    Q("MOT-02", "motion-projectiles", title="Required practical 3: g by free fall", kind="prac", parts=[
        P(r"A steel ball is released from an electromagnet and falls 1.20 m. A timer records a fall time of 0.495 s. Calculate a value for $g$.", 2,
          [r"9.8 m s$^{-2}$;", r"Use of $s=\frac{1}{2}gt^2$;"], d=2, answer=r"9.8 m s$^{-2}$", unit=r"m s$^{-2}$"),
        P(r"The electromagnet releases the ball slightly after the timer starts. Explain the effect on the value of $g$ and how to correct for it.", 3,
          [r"Measured times are too long;", r"So the value of $g$ is too small (systematic error);", r"Plot $2h$ against $t^2$ (or $h$ against $t^2$) for several heights: the delay does not affect a gradient method as much / use a light gate;"], d=4),
        P(r"State what the gradient of a graph of $2h$ against $t^2$ represents.", 1, [r"$g$;"], d=2),
    ]),
    Q("MOT-03", "motion-projectiles", title="Motion graphs and terminal velocity", parts=[
        P(r"A car accelerates uniformly from rest to 20 m s$^{-1}$ in 8.0 s, travels at 20 m s$^{-1}$ for 12 s and then decelerates uniformly to rest in 5.0 s. Calculate the total distance travelled.", 3,
          [r"370 m;", r"Area under a velocity–time graph;", r"80 + 240 + 50;"], d=2, answer="370 m", unit="m"),
        P(r"Calculate the average speed for the journey.", 1, [r"14.8 m s$^{-1}$;"], d=1),
        P(r"Explain why a skydiver reaches a terminal velocity.", 3,
          [r"Air resistance increases with speed;", r"Resultant force (weight − air resistance) decreases, so acceleration decreases;", r"At terminal velocity air resistance equals weight: zero resultant force;"], d=2),
    ]),
    # ------------------------------------------------------------------ Newton's laws and momentum
    Q("NEW-01", "newtons-laws", title="A collision between trolleys", parts=[
        P(r"Trolley A (0.80 kg) moving at 1.5 m s$^{-1}$ collides with stationary trolley B (1.2 kg) and they stick together. Calculate their speed after the collision.", 2,
          [r"0.60 m s$^{-1}$;", r"Conservation of momentum: 0.80 × 1.5 = 2.0 $v$;"], d=1, answer=r"0.60 m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"Show that the collision is inelastic.", 2, [r"Kinetic energy before 0.90 J;", r"After 0.36 J, so kinetic energy is not conserved;"], d=2),
        P(r"The collision lasts 0.15 s. Calculate the average force on B.", 2, [r"4.8 N;", r"Force = change of momentum of B / time;"], d=2, answer="4.8 N", unit="N"),
        P(r"State the force that forms a Newton's third law pair with the force of A on B.", 1, [r"The force of B on A (equal and opposite);"], d=1),
    ]),
    Q("NEW-02", "newtons-laws", title="Impulse on a bouncing ball", parts=[
        P(r"A ball of mass 0.058 kg hits a wall at 20 m s$^{-1}$ and rebounds along the same line at 15 m s$^{-1}$. Calculate the impulse on the ball.", 2,
          [r"2.0 N s;", r"Change in momentum with direction: 0.058 × (20 + 15);"], d=3, answer="2.0 N s", unit="N s"),
        P(r"The contact time is 0.012 s. Calculate the average force on the ball.", 1, [r"170 N;"], d=2, answer="170 N", unit="N"),
        P(r"Explain why padded surfaces reduce the force in a collision.", 2, [r"They increase the time of the collision;", r"Same change of momentum over a longer time gives a smaller force;"], d=2),
    ]),
    Q("NEW-03", "newtons-laws", title="Forces and acceleration", parts=[
        P(r"A lift of mass 800 kg accelerates upwards at 1.5 m s$^{-2}$. Calculate the tension in the cable.", 2, [r"9.0 × 10$^3$ N;", r"$T-mg=ma$;"], d=2,
          answer=r"9.0 × 10$^3$ N", unit="N"),
        P(r"A car of mass 1200 kg accelerates at 2.0 m s$^{-2}$ against total resistive forces of 400 N. Calculate the driving force.", 2, [r"2800 N;", r"$F-400=1200 \times 2.0$;"], d=1,
          answer="2800 N", unit="N"),
        P(r"State Newton's first law.", 1, [r"A body stays at rest or moves with constant velocity unless acted on by a resultant force;"], d=1),
    ]),
    # ------------------------------------------------------------------ work, energy, power
    Q("WEP-01", "work-energy", title="A crane", parts=[
        P(r"A crane lifts a 500 kg load through 12 m at constant speed in 20 s. Calculate the useful power output.", 2, [r"2.9 kW (2940 W);", r"Work = $mgh$ = 5.9 × 10$^4$ J, divided by time;"], d=1,
          answer="2.9 kW", unit="kW"),
        P(r"The motor's input power is 4.0 kW. Calculate its efficiency.", 1, [r"74%;"], d=1),
        P(r"A car travels at 25 m s$^{-1}$ against a resistive force of 600 N. Calculate the power needed.", 1, [r"15 kW;"], d=1, answer="15 kW", unit="kW"),
    ]),
    Q("WEP-02", "work-energy", title="A roller coaster", parts=[
        P(r"A roller coaster car starts from rest and descends a vertical height of 30 m. Calculate its speed at the bottom if no energy is dissipated.", 2,
          [r"24 m s$^{-1}$;", r"$mgh=\frac{1}{2}mv^2$;"], d=1, answer=r"24 m s$^{-1}$", unit=r"m s$^{-1}$"),
        P(r"Its actual speed at the bottom is 21 m s$^{-1}$. Calculate the percentage of the gravitational potential energy dissipated.", 3,
          [r"25%;", r"Ratio of kinetic energies $\frac{21^2}{24.3^2}$ (or energies with any mass);", r"1 − ratio;"], d=3, answer="25%", unit="%"),
        P(r"The car has a mass of 500 kg and the track is 40 m long. Calculate the average resistive force.", 2, [r"920 N;", r"Energy dissipated (3.7 × 10$^4$ J) / 40 m;"], d=3,
          answer="920 N", unit="N"),
    ]),
    Q("WEP-03", "work-energy", title="Cycling uphill", parts=[
        P(r"A cyclist and bicycle of total mass 80 kg ride at a constant 6.0 m s$^{-1}$ up a slope at 5.0° to the horizontal against resistive forces of 30 N. Calculate the power output of the cyclist.", 3,
          [r"590 W;", r"Component of weight down the slope = $mg\sin 5°$ = 68 N;", r"Total force 98 N × 6.0 m s$^{-1}$;"], d=3, answer="590 W", unit="W"),
        P(r"Calculate the work done by the cyclist in travelling 200 m along the slope.", 1, [r"2.0 × 10$^4$ J (ecf);"], d=2),
        P(r"Explain why the cyclist's top speed on the slope is lower than on level ground.", 1, [r"Part of the force / power is needed to increase gravitational potential energy;"], d=2),
    ]),
    # ------------------------------------------------------------------ materials
    Q("MAT-01", "materials", title="Required practical 4: the Young modulus", kind="prac", parts=[
        P(r"A steel wire of length 2.0 m and diameter 0.40 mm extends by 3.0 mm under a load of 50 N. Calculate the Young modulus of the steel.", 4,
          [r"2.7 × 10$^{11}$ Pa;", r"Area = π(0.20 × 10$^{-3}$)$^2$ = 1.26 × 10$^{-7}$ m$^2$;", r"Stress = 4.0 × 10$^8$ Pa;", r"Strain = 1.5 × 10$^{-3}$;"], d=3,
          answer=r"2.7 × 10$^{11}$ Pa", unit="Pa"),
        P(r"Calculate the elastic strain energy stored in the wire.", 1, [r"0.075 J;"], d=2, answer="0.075 J", unit="J"),
        P(r"Explain why a long, thin wire is used.", 2, [r"Gives a large extension for a given load;", r"Reduces the percentage uncertainty in the extension;"], d=2),
    ]),
    Q("MAT-02", "materials", title="Springs and density", parts=[
        P(r"Two identical springs each have a spring constant of 40 N m$^{-1}$. State the spring constant of the combination when they are connected (i) in series, (ii) in parallel.", 2,
          [r"(i) 20 N m$^{-1}$;", r"(ii) 80 N m$^{-1}$;"], d=2),
        P(r"Calculate the extension of the series combination when it supports a load of 6.0 N.", 1, [r"0.30 m;"], d=2),
        P(r"Calculate the energy stored in one spring stretched by 0.15 m.", 1, [r"0.45 J;"], d=1),
        P(r"A brass block measures 5.0 cm × 2.0 cm × 1.0 cm and has a mass of 85 g. Calculate its density in kg m$^{-3}$.", 2, [r"8500 kg m$^{-3}$;", r"Volume = 1.0 × 10$^{-5}$ m$^3$;"], d=1,
          answer=r"8500 kg m$^{-3}$", unit=r"kg m$^{-3}$"),
    ]),
    Q("MAT-03", "materials", title="Stress–strain behaviour", parts=[
        P(r"Define the elastic limit.", 1, [r"The maximum stress (or force) beyond which the material does not return to its original length when the stress is removed;"], d=1),
        P(r"Describe how the stress–strain graph of a brittle material differs from that of a ductile material.", 2,
          [r"Brittle: straight line up to fracture with no plastic region;", r"Ductile: large plastic deformation before breaking;"], d=2),
        P(r"The loading and unloading curves for rubber form a loop. State what the area of the loop represents.", 2, [r"Energy dissipated (as heat) per loading cycle;", r"(per unit volume for a stress–strain graph);"], d=3),
    ]),
]
