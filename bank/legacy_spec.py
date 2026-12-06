"""Old-specification papers that still test the current 7408 content.

The legacy AQA Physics A specification (2450, examined 2009-2016) had written units PHYA1, PHYA2, PHYA4 and PHYA5
(PHYA3 and PHYA6 were practical).  PHYA4 Section A (25 one-mark multiple-choice questions on an answer sheet) is
not used; PHYA4 Section B, PHYA5 Section A and the four PHYA5 option papers are.  Every question is split out,
sorted into the current 7408 topics with the same keyword rules as the real 7408 questions, and kept only if most
of its marks match a current topic and no part tests content that has left the specification (OFFSPEC).
"""
BOARD = "AQA"
SPEC = "7408"
OLD_SPEC = "AQA Physics A 2450 (2009-2016)"
LAYOUT = "aqa"
SOURCES = [
    ("pmt", "a-level-physics/aqa-unit-1", "PHYA1"),
    ("pmt", "a-level-physics/aqa-unit-2", "PHYA2"),
    ("pmt", "a-level-physics/aqa-unit-4", [(r"QP - Unit 4B|MS - Unit 4\b", "PHYA4")]),
    ("pmt", "a-level-physics/aqa-unit-5", [(r"Unit 5-1\b", "PHYA5"), (r"Unit 5-2A", "PHYA5A"), (r"Unit 5-2B", "PHYA5B"),
                                           (r"Unit 5-2C", "PHYA5C"), (r"Unit 5-2D", "PHYA5D")]),
]
UNITS = {
    "PHYA1": "Unit 1 · Particles, quantum phenomena and electricity",
    "PHYA2": "Unit 2 · Mechanics, materials and waves",
    "PHYA4": "Unit 4 · Fields and further mechanics (Section B)",
    "PHYA5": "Unit 5 · Nuclear and thermal physics (Section A)",
    "PHYA5A": "Unit 5 option A · Astrophysics",
    "PHYA5B": "Unit 5 option B · Medical physics",
    "PHYA5C": "Unit 5 option C · Applied physics",
    "PHYA5D": "Unit 5 option D · Turning points in physics",
}
OFFSPEC = []   # 2450's written content is all still in 7408 (core + the four options A-D)
