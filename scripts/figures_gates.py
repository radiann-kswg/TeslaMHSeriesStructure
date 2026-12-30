"""TESLA volume 5 (1989), DIL-14 package logic, supply pins omitted."""
from functools import partial

# Catalog diagram input pins followed by the output pin.
LAYOUT = {
    '00': ('NAND2', '02_nand_and_gates', [(1,2,3), (4,5,6), (9,10,8), (12,13,11)]),
    '02': ('NOR2', '03_nor_or_gates', [(2,3,1), (5,6,4), (8,9,10), (11,12,13)]),
    '08': ('AND2', '02_nand_and_gates', [(1,2,3), (4,5,6), (9,10,8), (12,13,11)]),
    '10': ('NAND3', '02_nand_and_gates', [(1,2,13,12), (3,4,5,6), (9,10,11,8)]),
    '20': ('NAND4', '02_nand_and_gates', [(1,2,4,5,6), (9,10,12,13,8)]),
    '32': ('OR2', '03_nor_or_gates', [(1,2,3), (4,5,6), (9,10,8), (12,13,11)]),
    '86': ('XOR2', '04_xor_xnor_gates', [(1,2,3), (4,5,6), (9,10,8), (12,13,11)]),
}


def draw(s, number):
    kind, _, groups = LAYOUT[number]
    s.text(f"MH74ALS{number}  /  MH54ALS{number}     {kind}", *s.P(3, 4), size=1.85)
    for i, (*inputs, output) in enumerate(groups):
        gate = s.g(kind, f"G{i+1}", 13, 10 + i*8)
        for letter, pin in zip("ABCD", inputs):
            s.tin(gate[letter], f"P{pin:02}")
        s.tout(gate["Y"], f"P{output:02}")
    s.text("DIL-14    /    signal pins only", *s.P(3, 7 + len(groups)*8))


FIGS = [(f"patterns/{folder}/mh74als{n}.kicad_sch", 26*2.54, (10+8*len(groups))*2.54,
         f"TESLA MH74ALS{n} / MH54ALS{n}", partial(draw, number=n))
        for n, (_, folder, groups) in LAYOUT.items()]
