"""ALS open-collector output stage. TESLA volume 5, p. 157, lower right."""
OC = "families/ttl_als/open_collector.kicad_sch"
NETS = {OC: ["R1.1", "R1.2 Q1.C", "Q1.B", "Q1.E R2.1 R3.1 Q3.B",
             "R2.2 Q2.B", "R3.2 Q2.C", "Q3.C D1.K", "Q2.E Q3.E D1.A"]}


def draw(s):
    s.autoj = True
    w, p = s.wire, s.P
    s.text("TESLA   /   ALS     OPEN COLLECTOR", *p(3, 4), size=1.85)

    def resistor(i, x, y):
        return s.sym("Device:R", f"R{i}", "", *p(x, y), ref_at=p(x+1.2,y))

    def transistor(i, x, y):
        return s.sym("structures:Q_NPN", f"Q{i}", "", *p(x,y), ref_at=p(x+2.2,y-1))

    q1 = transistor(1, 10, 16)
    q2 = transistor(2, 16, 30)
    q3 = transistor(3, 25, 20)
    r1, r2, r3 = resistor(1,11,9), resistor(2,11,25), resistor(3,17,25)
    d = s.sym("Device:D_Schottky", "D1", "", *p(33,25), rot=270, ref_at=p(34.5,25))
    s.label("VCC", *p(11,6))
    w(p(11,6), r1["1"])
    w(r1["2"], q1["C"])
    s.tin(q1["B"], "IN")
    w(q1["E"], p(11,20), p(17,20), q3["B"])
    w(p(11,20), r2["1"])
    w(p(17,20), r3["1"])
    w(r2["2"], p(11,30), q2["B"])
    w(r3["2"], q2["C"])
    w(q3["C"], p(26,15), p(33,15), p(37,15))
    s.label("Y", *p(37,15), side="right")
    w(p(33,15), d["K"])
    w(q2["E"], p(17,35), p(26,35), p(33,35), p(37,35))
    w(q3["E"], p(26,35))
    w(d["A"], p(33,35))
    s.label("GND", *p(37,35), side="right")
    s.text("Internal stage   /   external pull-up omitted", *p(3,39))


FIGS = [(OC, 42*2.54, 42*2.54, "TESLA ALS - open collector", draw)]
