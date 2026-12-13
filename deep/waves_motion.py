"""A* deep dives for AQA Physics 7408: waves, oscillations, circular motion, capacitors, circuits, photoelectric effect."""
import math
from _svg import *


def sine_path(x0, y0, length, lam, A, phase=0.0, n=240):
    pts = [(x0 + length * i / n, y0 - A * math.sin(2 * math.pi * (length * i / n) / lam + phase)) for i in range(n + 1)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


# ---------------------------------------------------------------- progressive wave (animated)
LAM, AMP, T, Y = 240, 50, 3, 170
DOTS = [100, 160, 220, 340, 400]


def _dot(x, color):
    vals = ";".join(f"{Y - AMP * math.sin(2 * math.pi * (x - 40) / LAM - 2 * math.pi * k / 24):.1f}" for k in range(25))
    return (f'<circle cx="{x}" cy="{Y}" r="8" fill="{C[color]}"><animate attributeName="cy" values="{vals}" dur="{T}s" repeatCount="indefinite"/></circle>')


PROG = svg(820, 330,
    '<clipPath id="dk-wclip"><rect x="40" y="60" width="720" height="240"/></clipPath>',
    line(40, Y, 770, Y, "ink", 1, arrow=False, dash="3 4"),
    f'<g clip-path="url(#dk-wclip)"><g><path d="{sine_path(40 - LAM, Y, 720 + 2 * LAM, LAM, AMP)}" stroke="{C["blue"]}" stroke-width="3" fill="none"/>'
    f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{LAM} 0" dur="{T}s" repeatCount="indefinite"/></g></g>',
    *[_dot(x, c) for x, c in zip(DOTS, ["red", "orange", "green", "red", "purple"])],
    g(line(100, 290, 340, 290, "red", 2, both=True), text(220, 310, "λ: red dots in phase", 13, weight="700", fill=C["red"]), s=2),
    g(line(100, 60, 220, 60, "green", 2, both=True), text(160, 45, "λ/2: antiphase (π rad)", 12, weight="700", fill=C["green"]), s=3),
    g(line(700, Y, 700, Y - AMP, "purple", 2), text(712, Y - 25, "A", 15, "start", weight="700", fill=C["purple"]), s=4),
    text(760, 40, "wave travels →", 13, "end", weight="700", fill=C["blue"]),
)
PROG_CAPS = [
    "A transverse wave moves to the right, but each particle only <b>oscillates up and down</b> about its equilibrium position. Energy is transferred; matter is not.",
    "The red dots are one <b>wavelength λ</b> apart: they move <b>in phase</b> (phase difference 0 or 2π rad).",
    "Particles <b>λ/2 apart</b> move in <b>antiphase</b> (phase difference π rad): one is at a peak while the other is in a trough. In general \\(\\Delta\\phi = 2\\pi d/\\lambda\\).",
    "The <b>amplitude A</b> is the maximum displacement from equilibrium. One complete oscillation of a particle takes one period \\(T\\), and \\(v = f\\lambda\\) with \\(f = 1/T\\).",
]

# ---------------------------------------------------------------- stationary waves (animated harmonics)
def _standing(n, only):
    L, x0, y0, A = 640, 90, 170, 70
    lam = 2 * L / n

    def shape(sgn):
        pts = [(x0 + L * i / 200, y0 - sgn * A * math.sin(math.pi * n * i / 200)) for i in range(201)]
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    up, dn = shape(1), shape(-1)
    nodes = "".join(f'<circle cx="{x0 + k * L / n:.1f}" cy="{y0}" r="6" fill="{C["red"]}"/>' for k in range(n + 1))
    anti = "".join(f'<text x="{x0 + (k + 0.5) * L / n:.1f}" y="{y0 - A - 14}" font-size="12" text-anchor="middle" font-weight="700" style="fill:{C["green"]}">A</text>' for k in range(n))
    return g(f'<path d="{up}" stroke="{C["blue"]}" stroke-width="1" stroke-dasharray="3 4" fill="none" opacity=".5"/>',
             f'<path d="{dn}" stroke="{C["blue"]}" stroke-width="1" stroke-dasharray="3 4" fill="none" opacity=".5"/>',
             f'<path d="{up}" stroke="{C["blue"]}" stroke-width="3.5" fill="none"><animate attributeName="d" values="{up};{dn};{up}" dur="1.2s" repeatCount="indefinite"/></path>',
             nodes, anti, text(410, 300, f"harmonic {n}: L = {n} × λ/2, so λ = 2L/{n} and f = {n}f₁", 15, weight="700"), only=only)


STAND = svg(820, 330,
    line(60, 170, 90, 170, "ink", 6, arrow=False), line(730, 170, 760, 170, "ink", 6, arrow=False),
    text(90, 40, "fixed end", 12, cls="mu"), text(730, 40, "fixed end", 12, cls="mu"),
    _standing(1, "1 2"), _standing(2, "3"), _standing(3, "4"),
    g(text(410, 30, "N = node (red, zero amplitude) · A = antinode (maximum amplitude)", 13, weight="700"), s=2),
)
STAND_CAPS = [
    "A stationary wave forms when two waves of the <b>same frequency (and similar amplitude) travelling in opposite directions superpose</b>, e.g. a wave reflected from the fixed end of a string.",
    "At <b>nodes</b> the two waves always cancel (destructive interference): zero displacement. At <b>antinodes</b> they reinforce: maximum amplitude. Adjacent nodes are λ/2 apart.",
    "Second harmonic: the string holds <b>one whole wavelength</b>. All points between two adjacent nodes oscillate <b>in phase</b>; points either side of a node are in <b>antiphase</b>.",
    "Third harmonic: \\(L = 3\\lambda/2\\). For a string the first harmonic has \\(f = \\frac{1}{2L}\\sqrt{\\frac{T}{\\mu}}\\). Unlike a progressive wave, a stationary wave <b>transfers no energy</b> along the string.",
]

# ---------------------------------------------------------------- SHM with synchronised graphs
P = 2.4


def _spring(L, x=130, top=40, coils=10):
    pts = [(x, top)]
    for i in range(1, coils * 2 + 1):
        pts.append((x + (16 if i % 2 else -16), top + L * i / (coils * 2 + 1)))
    pts.append((x, top + L))
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)


def _ts(fn, x0, y0, w, a):
    pts = [(x0 + w * i / 160, y0 - a * fn(2 * math.pi * i / 160)) for i in range(161)]
    return "M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts)


Ls = [150 + 60 * math.cos(2 * math.pi * k / 24) for k in range(25)]
SHM = svg(820, 420,
    line(80, 40, 180, 40, "ink", 5, arrow=False),
    f'<path d="{_spring(Ls[0])}" stroke="#6b7280" stroke-width="2.5" fill="none"><animate attributeName="d" values="{";".join(_spring(L) for L in Ls)}" dur="{P}s" repeatCount="indefinite"/></path>',
    f'<g><rect x="100" y="0" width="60" height="44" rx="6" fill="{C["orange"]}" fill-opacity=".75"/>'
    f'<animateTransform attributeName="transform" type="translate" values="{";".join(f"0 {40 + L:.1f}" for L in Ls)}" dur="{P}s" repeatCount="indefinite"/></g>',
    line(60, 40 + 150 + 22, 200, 40 + 150 + 22, "ink", 1, arrow=False, dash="3 4"), text(205, 212, "equilibrium", 11, "start", cls="mu"),
    # graphs (x = A cos ωt starts at max displacement; mass is drawn going down for +x)
    *[g(line(300, y0, 780, y0, "ink", 1, arrow=False), path(_ts(fn, 300, y0, 460, 42), col, 3), text(290, y0, lab, 14, "end", weight="700", fill=C[col]), s=s)
      for y0, fn, col, lab, s in ((80, math.cos, "orange", "x", 1), (200, lambda t: -math.sin(t), "blue", "v", 2), (320, lambda t: -math.cos(t), "red", "a", 3))],
    f'<g><line x1="300" y1="30" x2="300" y2="370" stroke="{C["gold"]}" stroke-width="2"/>'
    f'<animateTransform attributeName="transform" type="translate" from="0 0" to="460 0" dur="{P}s" repeatCount="indefinite"/></g>',
    g(text(540, 395, "a = −ω²x: acceleration is always opposite to displacement", 13, weight="700", fill=C["red"]), s=4),
)
SHM_CAPS = [
    "Displacement: \\(x = A\\cos(\\omega t)\\), starting at maximum displacement. The gold line tracks the mass's current position on all three graphs. (Downwards is drawn as positive x.)",
    "Velocity is the <b>gradient of the x–t graph</b>: \\(v = -A\\omega\\sin(\\omega t)\\). It is <b>maximum at equilibrium</b> (x = 0) and zero at the extremes. Phase: v leads x by π/2.",
    "Acceleration is the <b>gradient of the v–t graph</b>: \\(a = -A\\omega^2\\cos(\\omega t)\\). It is in <b>antiphase</b> with displacement: maximum at the extremes, zero at equilibrium.",
    "This is the defining condition for SHM: \\(a = -\\omega^2 x\\). The period \\(T = 2\\pi/\\omega\\) does <b>not depend on amplitude</b> (isochronous). For a spring, \\(T = 2\\pi\\sqrt{m/k}\\).",
]

# ---------------------------------------------------------------- circular motion
CIRC = svg(820, 360,
    f'<circle cx="300" cy="180" r="130" fill="none" stroke="#6b7280" stroke-width="2" stroke-dasharray="5 5"/>',
    circle(300, 180, 5, "ink", fo=1), text(300, 200, "centre", 11, cls="mu"),
    f'<g><circle r="14" fill="{C["orange"]}"/>'
    f'<line x1="0" y1="0" x2="70" y2="0" stroke="{C["blue"]}" stroke-width="4" marker-end="url(#dk-ar-blue)"/>'
    f'<line x1="0" y1="0" x2="0" y2="60" stroke="{C["red"]}" stroke-width="4" marker-end="url(#dk-ar-red)"/>'
    f'<animateMotion dur="5s" repeatCount="indefinite" rotate="auto" path="M300,50 A130,130 0 1 1 299.9,50 Z"/></g>',
    text(500, 110, "v: tangential velocity", 15, "start", weight="700", fill=C["blue"]),
    text(500, 140, "constant speed, changing direction", 12, "start", cls="mu"),
    text(500, 200, "a = v²/r = ω²r", 15, "start", weight="700", fill=C["red"]),
    text(500, 230, "always towards the centre", 12, "start", cls="mu"),
    text(500, 290, "F = mv²/r provided by gravity,", 13, "start", weight="700"), text(500, 310, "tension, friction or a normal force", 13, "start", weight="700"),
)

# ---------------------------------------------------------------- capacitor charge / discharge
def _exp(fn, x0, y0, w, h):
    pts = [(x0 + w * i / 200, y0 - h * fn(5 * i / 200)) for i in range(201)]
    return "M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts)


CAP = svg(820, 330,
    axes(70, 280, 370, 60, "time / RC", "Q (or V)", [(70 + 60 * k, str(k)) for k in range(6)], [(280 - 200, "Q₀"), (280 - 200 * 0.37, "0.37Q₀")]),
    path(_exp(lambda t: math.exp(-t), 70, 280, 300, 200), "blue", 3), text(220, 70, "discharging: Q = Q₀e^(−t/RC)", 13, weight="700", fill=C["blue"]),
    line(70, 280 - 200 * 0.37, 130, 280 - 200 * 0.37, "purple", 1.5, arrow=False, dash="3 3"), line(130, 280, 130, 280 - 200 * 0.37, "purple", 1.5, arrow=False, dash="3 3"),
    axes(470, 280, 770, 60, "time / RC", "", [(470 + 60 * k, str(k)) for k in range(6)], [(280 - 200, "Q₀"), (280 - 200 * 0.63, "0.63Q₀")]),
    path(_exp(lambda t: 1 - math.exp(-t), 470, 280, 300, 200), "green", 3), text(620, 50, "charging: Q = Q₀(1 − e^(−t/RC))", 13, weight="700", fill=C["green"]),
    line(470, 280 - 200 * 0.63, 530, 280 - 200 * 0.63, "purple", 1.5, arrow=False, dash="3 3"), line(530, 280, 530, 280 - 200 * 0.63, "purple", 1.5, arrow=False, dash="3 3"),
    path(_exp(lambda t: math.exp(-t), 470, 280, 300, 200), "red", 2, dash="6 4"), text(700, 250, "current (both)", 12, weight="700", fill=C["red"]),
)

# ---------------------------------------------------------------- potential divider with LDR
LOOP = "M120,80 L520,80 L520,300 L120,300 Z"
PD = svg(820, 360,
    path(LOOP, "ink", 2.5),
    '<rect x="100" y="160" width="40" height="60" fill="var(--paper,#fafafa)"/>',
    line(100, 182, 140, 182, "ink", 4, arrow=False), line(110, 198, 130, 198, "ink", 4, arrow=False), text(80, 190, "6.0 V", 14, "end", weight="700"),
    box(520, 140, 36, 70, "", "blue", fo=.2), text(560, 140, "R = 10 kΩ", 13, "start", weight="700"),
    box(520, 245, 36, 70, "", "orange", fo=.2), text(560, 220, "LDR", 13, "start", weight="700"),
    *[line(x, y, x + 22, y + 22, "gold", 2) for x, y in ((470, 205), (462, 225))],
    line(520, 200, 700, 200, "ink", 1.5, arrow=False), line(520, 300, 700, 300, "ink", 1.5, arrow=False),
    text(720, 250, "V_out", 15, "start", weight="700"), line(700, 205, 700, 295, "purple", 2, both=True),
    *[mover(LOOP, "blue", 5, 6, "", only=None) for _ in range(1)],
    g(text(560, 262, "bright: R_LDR = 1.0 kΩ", 13, "start", fill=C["orange"], weight="700"),
      text(330, 245, "V_out = 6.0 × 1.0/(10 + 1.0) = 0.55 V", 15, weight="700", fill=C["purple"]), only="2"),
    g(text(560, 262, "dark: R_LDR = 100 kΩ", 13, "start", fill=C["orange"], weight="700"),
      text(330, 245, "V_out = 6.0 × 100/(10 + 100) = 5.5 V", 15, weight="700", fill=C["purple"]), only="3"),
    g(text(330, 245, "V_out = V_in × R_LDR / (R + R_LDR)", 15, weight="700", fill=C["purple"]), only="1"),
)
PD_CAPS = [
    "Two resistors in series share the supply p.d. <b>in the ratio of their resistances</b>, because the same current flows through both (V = IR). The dot shows conventional current.",
    "In bright light the LDR's resistance falls, so it takes a <b>smaller share</b> of the 6.0 V: V_out ≈ 0.55 V.",
    "In the dark its resistance rises, so it takes a <b>larger share</b>: V_out ≈ 5.5 V. Swapping the LDR and the fixed resistor reverses the behaviour.",
]

# ---------------------------------------------------------------- photoelectric effect graph
PE = svg(820, 340,
    line(80, 230, 760, 230, "ink", 1.5), line(160, 320, 160, 40, "ink", 1.5),
    text(760, 250, "f", 15, weight="700"), text(140, 40, "E_k(max)", 14, "end", weight="700"),
    path("M317.5,230 L700,60", "blue", 3.5),
    path("M160,300 L317.5,230", "blue", 2, dash="5 5"),
    circle(317.5, 230, 6, "red", fo=1), text(305, 212, "f₀ (threshold)", 13, "end", weight="700", fill=C["red"]),
    circle(160, 300, 6, "purple", fo=1), text(170, 316, "intercept = −φ (work function)", 13, "start", weight="700", fill=C["purple"]),
    text(470, 120, "gradient = h (same for every metal)", 14, weight="700", fill=C["blue"]),
    path("M417.5,230 L700,104.4", "grey", 2, dash="8 5"), text(690, 150, "a metal with larger φ:|parallel line, shifted right", 12, "end", fill=C["grey"]),
)

DEEP = [
    dict(topic="progressive-waves", title="Seeing phase: particles in a travelling wave",
         intro="Most lost marks on waves come from mixing up <b>what the wave does</b> and <b>what the particles do</b>. Watch the particles while the wave moves.",
         blocks=[
             ("anim", "A transverse progressive wave", PROG, PROG_CAPS),
             ("table", ["", "Transverse", "Longitudinal"], [
                 ["Oscillation direction", "Perpendicular to energy transfer", "Parallel to energy transfer"],
                 ["Examples", "EM waves, waves on strings, S-waves", "Sound, P-waves"],
                 ["Can be polarised?", "Yes", "No: this is the evidence that distinguishes them"],
             ]),
             ("model", "Two points on a wave are 0.15 m apart. The wavelength is 0.60 m. Calculate the phase difference in radians.", 2, [
                 "\\(\\Delta\\phi = 2\\pi d/\\lambda = 2\\pi \\times 0.15/0.60\\)",
                 "= π/2 rad (1.57 rad).",
             ]),
             ("pitfalls", [
                 "Saying particles \u201cmove along with the wave\u201d.",
                 "Giving phase difference in degrees when radians are asked for (or vice versa).",
                 "Confusing displacement–distance graphs (snapshot, shows λ) with displacement–time graphs (one particle, shows T).",
             ]),
             ("check", [
                 ("Why does polarisation prove that light is transverse?", "Only transverse waves have oscillations in a plane perpendicular to the direction of travel that a filter can restrict to one plane."),
                 ("Polarised light passes through a second polariser rotated by 90°. What happens and why?", "No light is transmitted: the second filter only passes oscillations perpendicular to the plane the first allows."),
             ]),
         ]),
    dict(topic="stationary-waves", title="Stationary waves and harmonics, animated",
         intro="Explaining <b>how</b> a stationary wave forms is a classic 3–4 mark question. Use the animation to fix nodes, antinodes and the phase rules.",
         blocks=[
             ("anim", "Harmonics on a string fixed at both ends", STAND, STAND_CAPS),
             ("table", ["", "Progressive wave", "Stationary wave"], [
                 ["Energy", "Transferred", "Not transferred (stored)"],
                 ["Amplitude", "Same for all points", "Varies: zero at nodes, max at antinodes"],
                 ["Phase", "Varies continuously with distance", "All points between adjacent nodes in phase; antiphase across a node"],
             ]),
             ("model", "Explain how a stationary wave is formed on a string fixed at both ends.", 3, [
                 "A wave travels along the string and is reflected at the fixed end.",
                 "The incident and reflected waves (same frequency, speed, similar amplitude) travel in opposite directions and superpose.",
                 "Where they are always in antiphase they cancel (nodes); where in phase they reinforce (antinodes).",
             ]),
             ("model", "A string of length 0.80 m vibrates in its third harmonic at 300 Hz. Calculate the wave speed.", 2, [
                 "\\(\\lambda = 2L/3 = 2 \\times 0.80/3 = 0.533\\) m.",
                 "\\(v = f\\lambda = 300 \\times 0.533 = 160\\) m s⁻¹.",
             ]),
             ("pitfalls", [
                 "Saying the waves \u201ccollide\u201d or \u201cbounce\u201d instead of <b>superpose</b>.",
                 "Writing that nodes and antinodes are λ apart (adjacent nodes are <b>λ/2</b> apart).",
                 "Forgetting the conditions: same frequency, opposite directions.",
             ]),
             ("check", [
                 ("How can microwaves be used to measure the speed of light?", "Reflect them to form a stationary wave; measure node spacing (λ/2) with a probe; c = fλ with known f."),
                 ("Double the tension in a string. What happens to the first-harmonic frequency?", "f ∝ √T, so it increases by a factor of √2."),
             ]),
         ]),
    dict(topic="shm", title="Simple harmonic motion: one motion, three graphs",
         intro="A* candidates can <b>read any SHM graph from another</b> using gradients and phase. Watch the mass and the three graphs move together.",
         blocks=[
             ("anim", "Mass–spring oscillator with x, v and a", SHM, SHM_CAPS),
             ("table", ["Quantity", "At equilibrium (x = 0)", "At maximum displacement (x = ±A)"], [
                 ["Speed", "maximum: \\(v = \\omega A\\)", "zero"],
                 ["Acceleration", "zero", "maximum: \\(\\omega^2 A\\)"],
                 ["Kinetic energy", "maximum", "zero"],
                 ["Potential energy", "minimum", "maximum"],
             ]),
             ("tip", "\\(v = \\pm\\omega\\sqrt{A^2 - x^2}\\) lets you find the speed at <b>any</b> displacement without knowing the time, which is often the quickest route in calculation questions."),
             ("model", "A mass on a spring oscillates with amplitude 0.040 m and period 0.50 s. Calculate its maximum acceleration and its speed when x = 0.020 m.", 4, [
                 "\\(\\omega = 2\\pi/T = 12.6\\) rad s⁻¹.",
                 "\\(a_{max} = \\omega^2 A = 12.6^2 \\times 0.040 = 6.3\\) m s⁻².",
                 "\\(v = \\omega\\sqrt{A^2 - x^2} = 12.6\\sqrt{0.040^2 - 0.020^2}\\)",
                 "= 0.44 m s⁻¹.",
             ]),
             ("pitfalls", [
                 "Using degrees on your calculator in \\(\\cos(\\omega t)\\): it must be in <b>radians</b>.",
                 "Thinking period depends on amplitude (it does not for SHM) or that a pendulum's depends on mass.",
                 "Forgetting the minus sign in a = −ω²x, which is the whole definition of SHM.",
             ]),
             ("check", [
                 ("What is the phase difference between displacement and acceleration?", "π rad (antiphase)."),
                 ("How does damping affect the resonance curve?", "Heavier damping lowers the peak amplitude, broadens the peak, and shifts the resonant frequency slightly lower."),
             ]),
         ]),
    dict(topic="circular-motion", title="Why constant speed still means acceleration",
         intro="Velocity is a vector. In circular motion its <b>direction changes continuously</b>, so there is an acceleration and a resultant force towards the centre.",
         blocks=[
             ("fig", CIRC, "The velocity (blue) is always tangential; the acceleration and resultant force (red) always point to the centre."),
             ("steps", [
                 ("Angular speed", "\\(\\omega = \\theta/t = 2\\pi f = v/r\\) (radians per second)."),
                 ("Centripetal acceleration", "\\(a = v^2/r = \\omega^2 r\\), directed towards the centre."),
                 ("Centripetal force", "\\(F = mv^2/r = m\\omega^2 r\\). It is not an extra force: it is the <b>resultant</b> of the real forces (tension, gravity, friction, normal contact)."),
                 ("Work done", "The force is perpendicular to the velocity, so <b>no work is done</b> and the kinetic energy stays constant."),
             ]),
             ("model", "A car of mass 1200 kg drives over a hump-backed bridge of radius 20 m. Find the maximum speed before it loses contact with the road.", 3, [
                 "At the top: mg − N = mv²/r.",
                 "Contact is lost when N = 0, so mg = mv²/r and \\(v = \\sqrt{gr}\\).",
                 "\\(v = \\sqrt{9.81 \\times 20} = 14\\) m s⁻¹ (mass cancels).",
             ]),
             ("pitfalls", [
                 "Drawing a \u201ccentrifugal force\u201d outwards on a free-body diagram.",
                 "Using degrees per second instead of rad s⁻¹ for ω.",
                 "Saying the object is in equilibrium: there is a <b>resultant</b> force.",
             ]),
             ("check", [
                 ("At the bottom of a vertical loop, why is the tension in a string greatest?", "T − mg = mv²/r, so T = mg + mv²/r: tension must supply the centripetal force and balance weight."),
             ]),
         ]),
    dict(topic="capacitors", title="Capacitor charge and discharge: exponentials made simple",
         intro="Everything follows from one idea: the <b>current depends on the charge still to move</b>, so the change is fastest at the start and slows exponentially.",
         blocks=[
             ("fig", CAP, "After one time constant RC, a discharging capacitor keeps 37% of its charge; a charging capacitor reaches 63%. Current decays the same way in both."),
             ("steps", [
                 ("Time constant", "\\(\\tau = RC\\) (s). After \\(t = RC\\), \\(Q = Q_0e^{-1} = 0.37Q_0\\)."),
                 ("Half-life", "\\(T_{1/2} = RC\\ln 2 \\approx 0.69RC\\): the time for Q, V or I to halve during discharge."),
                 ("Straight-line graph", "Take logs: \\(\\ln V = \\ln V_0 - t/RC\\). A graph of ln V against t has gradient \\(-1/RC\\), which is how RC is found in the required practical."),
                 ("Energy", "\\(E = \\tfrac12 QV = \\tfrac12 CV^2 = \\tfrac12 Q^2/C\\). When charging from a battery, the battery supplies QV; half is stored and <b>half is dissipated</b> in the resistance."),
             ]),
             ("model", "A 470 µF capacitor charged to 12 V discharges through a 22 kΩ resistor. Find the p.d. after 15 s.", 3, [
                 "\\(RC = 22\\,000 \\times 470\\times10^{-6} = 10.3\\) s.",
                 "\\(V = V_0e^{-t/RC} = 12e^{-15/10.3}\\)",
                 "= 2.8 V.",
             ]),
             ("pitfalls", [
                 "Forgetting the micro (×10⁻⁶) in µF.",
                 "Using ln on a graph but quoting the gradient as RC rather than −1/RC.",
                 "Saying the current \u201cflows through\u201d the capacitor; charge builds up on the plates.",
             ]),
             ("check", [
                 ("How does doubling R affect the time to discharge to half the initial p.d.?", "It doubles, since T½ = 0.69RC."),
                 ("Why is the energy stored ½QV and not QV?", "The p.d. rises from 0 to V as charge is added, so the average p.d. is V/2: energy is the area under the V–Q graph."),
             ]),
         ]),
    dict(topic="circuits", title="Potential dividers and sensors",
         intro="Sensor circuits are a favourite synoptic question. Say what happens to <b>resistance</b>, then <b>share of p.d.</b>, then <b>V_out</b>.",
         blocks=[
             ("anim", "A light-sensing potential divider", PD, PD_CAPS),
             ("steps", [
                 ("Series rules", "Same current everywhere; p.d.s add to the e.m.f. (energy conservation, Kirchhoff's 2nd law)."),
                 ("Parallel rules", "Same p.d. across each branch; currents add (charge conservation, Kirchhoff's 1st law). \\(1/R_T = 1/R_1 + 1/R_2\\)."),
                 ("Loading a divider", "Connecting a voltmeter or load in parallel with one resistor <b>lowers</b> the combined resistance of that part, so V_out falls unless the load's resistance is much larger."),
             ]),
             ("model", "Explain why the output voltage across a thermistor in a potential divider falls as temperature rises.", 3, [
                 "The (NTC) thermistor's resistance decreases as temperature increases.",
                 "The current is the same in both components, so the p.d. is shared in the ratio of resistances.",
                 "The thermistor's share of the supply p.d. falls, so V_out decreases.",
             ]),
             ("pitfalls", [
                 "Saying \u201cmore current goes through\u201d one series component.",
                 "Forgetting internal resistance when the question gives one.",
             ]),
             ("check", [
                 ("A 12 V supply feeds 4 kΩ and 8 kΩ in series. A 8 kΩ voltmeter is connected across the 8 kΩ resistor. What does it read?", "Parallel 8 kΩ ∥ 8 kΩ = 4 kΩ, so the p.d. splits equally: 6 V (not 8 V)."),
             ]),
         ]),
    dict(topic="photoelectric", title="The photoelectric effect from one graph",
         intro="The graph of maximum kinetic energy against frequency encodes the whole of Einstein's equation \\(hf = \\phi + E_{k(max)}\\).",
         blocks=[
             ("fig", PE, "Each metal gives a straight line of gradient h. The intercepts give the threshold frequency and the work function."),
             ("steps", [
                 ("One photon, one electron", "Each photon's energy hf is absorbed by a single electron. Energy is not accumulated over time."),
                 ("Threshold frequency", "If \\(hf < \\phi\\) no electron is emitted, whatever the intensity. At \\(f_0\\): \\(hf_0 = \\phi\\)."),
                 ("Why 'maximum' KE", "φ is the minimum energy to free an electron (from the surface). Deeper electrons need more, so they leave with less KE."),
                 ("Intensity", "Higher intensity = more photons per second, so <b>more electrons per second</b> (bigger current), but <b>not</b> higher KE."),
                 ("Stopping potential", "\\(eV_s = E_{k(max)}\\), so measuring V_s gives E_k(max) directly."),
             ]),
             ("model", "Explain why the wave model of light cannot explain the existence of a threshold frequency.", 3, [
                 "In the wave model, energy is delivered continuously and depends on intensity (amplitude).",
                 "So electrons should eventually gain enough energy to escape at any frequency, given enough time or intensity.",
                 "But no electrons are emitted below f₀ however intense the light, so energy must arrive in discrete photons of energy hf.",
             ]),
             ("pitfalls", [
                 "Saying a photon gives \u201csome of\u201d its energy to an electron. It is absorbed completely.",
                 "Forgetting to convert eV to J (× 1.60 × 10⁻¹⁹).",
                 "Writing that higher intensity increases the speed of the electrons.",
             ]),
             ("check", [
                 ("UV of wavelength 200 nm falls on a metal with φ = 4.3 eV. Find E_k(max) in eV.", "hf = hc/λ = 9.94×10⁻¹⁹ J = 6.2 eV; E_k = 6.2 − 4.3 = 1.9 eV."),
             ]),
         ]),
]
