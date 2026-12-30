"""Verify the saved diagrams through KiCad XML netlists on temporary copies."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from export_svg import ROOT, find_cli
from figures_ttl import NETS, OC

# For each output pin, input pins and expected Boolean results indexed by
# the number of high inputs. Symmetric functions only. Independent of layout.
QUAD = {3:(1,2), 6:(4,5), 8:(9,10), 11:(12,13)}
SPECS = {
    "00": (QUAD, "110"),
    "02": ({1:(2,3), 4:(5,6), 10:(8,9), 13:(11,12)}, "100"),
    "08": (QUAD, "001"),
    "10": ({6:(3,4,5), 8:(9,10,11), 12:(1,2,13)}, "1110"),
    "20": ({6:(1,2,4,5), 8:(9,10,12,13)}, "11110"),
    "32": (QUAD, "011"),
    "86": (QUAD, "010"),
}
GATES = {"NAND": lambda x: not all(x), "NOR": lambda x: not any(x),
         "OR": any, "AND": all, "XOR": lambda x: sum(x) % 2}


def read_xml(path):
    tree = ElementTree.parse(path)
    parts = {c.get("ref"): c.find("libsource").get("part") for c in tree.iter("comp")}
    nets = {}
    for n in tree.iter("net"):
        nodes = []
        for node in n.iter("node"):
            ref, pin = node.get("ref"), node.get("pin")
            if ref == "D1":
                pin = node.get("pinfunction").split("_")[0]
            nodes.append(f"{ref}.{pin}")
        nets[n.get("name").lstrip("/")] = frozenset(nodes)
    return parts, nets


def check(part, parts, nets):
    if part == "open_collector":
        assert Counter(parts.values()) == {"Q_NPN":3, "R":3, "D_Schottky":1}
        assert set(nets.values()) == {frozenset(group.split()) for group in NETS[OC]}, nets
        assert {k:nets[k] for k in ("Y","IN","GND","VCC")} == {
            "Y":{"Q3.C","D1.K"}, "IN":{"Q1.B"}, "GND":{"Q2.E","Q3.E","D1.A"}, "VCC":{"R1.1"}}
        return "8 nets"
    outputs, expected = SPECS[part[-2:]]
    inputs = sorted(set().union(*outputs.values()))
    assert all(len(v) == 1 for v in nets.values())
    pins = {node:int(k.removeprefix("P")) for k,v in nets.items() for node in v}
    assert set(pins.values()) == set(inputs) | outputs.keys()
    for bits in product((0,1), repeat=len(inputs)):
        values = dict(zip(inputs,bits))
        result = {}
        for ref, gate in parts.items():
            args = [values[pins[f"{ref}.{p}"]] for p in "ABCD"[:int(gate[-1])]]
            result[pins[f"{ref}.Y"]] = int(GATES[gate[:-1]](args))
        assert result == {y:int(expected[sum(values[p] for p in ps)]) for y,ps in outputs.items()}, bits
    return f"{2**len(inputs)} cases"


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    cli = find_cli()
    paths = [p for folder in ("patterns","families") for p in (Path(ROOT)/folder).rglob("*.kicad_sch")]
    assert sorted(p.stem for p in paths) == sorted(["mh74als"+n for n in SPECS]+["open_collector"])
    for src in sorted(paths):
        with TemporaryDirectory() as tmp:
            copy = Path(tmp)/src.name
            copyfile(src, copy)
            xml = copy.with_suffix(".xml")
            run([cli,"sch","export","netlist","--format","kicadxml","-o",xml,copy],check=True,capture_output=True)
            detail = check(src.stem, *read_xml(xml))
            report = copy.with_suffix(".json")
            run([cli,"sch","erc","--format","json","--severity-all","-o",report,copy],check=True,capture_output=True)
            violations = [v for s in json.loads(report.read_text(encoding="utf8"))["sheets"] for v in s["violations"]]
            print(src.stem, detail, "ERC", dict(Counter(v["type"] for v in violations)), flush=True)
            assert all(v["severity"] == "warning" and v["type"] in
                       ("isolated_pin_label","lib_symbol_issues") for v in violations), violations


if __name__ == "__main__":
    main()
