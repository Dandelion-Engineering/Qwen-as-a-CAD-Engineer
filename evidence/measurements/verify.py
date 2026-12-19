# SPDX-License-Identifier: MIT
"""Check the staged CAD fingerprints and recompute key results from the saved traces."""
import csv
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
MODELS = HERE.parents[1] / "models"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def data(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))


def column(rows, field):
    return [float(r[field]) for r in rows]


def span(rows, field):
    values = column(rows, field)
    return max(values) - min(values)


def check_files():
    lines = (MODELS / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    check(len(lines) == 36, "Expected 36 CAD files")
    for line in lines:
        wanted, name = line.split("  ", 1)
        path = (MODELS / name).resolve()
        check(MODELS in path.parents and path.suffix == ".FCStd", name)
        check(hashlib.sha256(path.read_bytes()).hexdigest() == wanted, name)
    final = next(MODELS.glob("04-*/*.FCStd"))
    with ZipFile(final) as doc:
        view = ET.fromstring(doc.read("GuiDocument.xml"))
    saved = read("04-visibility")[0]
    for name in ["Assembly", "P05_Connector"] + ["H%d_Def" % i for i in range(1, 7)]:
        flag = view.find(f".//ViewProvider[@name='{name}']//Property[@name='Visibility']/Bool")
        expected = "false" if name == "Assembly" else "true"
        check(flag is not None and flag.get("value") == saved[name] == expected, name)
    print("All 36 CAD files match. The saved repair hides the parent assembly.")


def check_comparison():
    early = read("01-02-wheel")
    later = [read(tag + "-wheel") for tag in ("03", "04")]
    for expected in read("comparison"):
        angle, *values = map(float, expected.values())
        event = next(r for r in early if float(r["Pointer travel (deg)"]) == angle)
        actual = [float(event[x + " piston travel from start along bore (mm)"])
                  for x in ("Astra", "Qwen")]
        for rows in later:
            sample = next(r for r in rows if float(r["aim"]) == angle)
            actual.append(float(sample["crown_s"]) - float(rows[0]["crown_s"]))
        check([round(v, 6) for v in actual] == values, f"Comparison at {angle}")
        print(f"Mouse {angle:3.0f} degrees. Piston travel in mm", *(f"{v:.2f}" for v in actual))
    check(round(max(column(early, "Qwen axle displacement (mm)")), 2) == 68.04, "Axle")
    check(span(later[0], "crown_s") < 0.001, "Pre-repair drag")
    for tag, radius in [("01", 19), ("02", 10)]:
        rows = read(tag + "-sweep")
        check(max(abs(v - radius) for v in column(rows, "radius")) < 0.01, "Pin radius")
        check(abs(span(rows, "slide") - 2 * radius) < 0.01, "Calculated travel")


def check_repair():
    wheel, lever = read("04-replay-wheel"), read("04-replay-lever")
    check((len(wheel), len(lever)) == (231, 197), "Replay frame counts")
    angles = column(wheel, "crank")
    peak = column(wheel, "aim").index(380)
    steps = [(b - a + 180) % 360 - 180 for a, b in zip(angles, angles[1:])]
    forward, backward = sum(steps[:peak]), sum(steps[peak:])
    stroke = span(wheel, "crown_s")
    check(round(forward, 2) == 377.78 and backward < -70, "Wheel rotation")
    check(abs(stroke - 38) < 0.01 and span(wheel, "valve") < 0.01, "Piston and lever")
    before = max(column(read("03-lever"), "lever_pivot_error"))
    after = max(column(lever, "lever_pivot_error"))
    check(round(before, 2) == 46.90 and after < 0.001, "Valve pivot")
    check(min(column(lever, "valve")) < -45 and max(column(lever, "valve")) > 45, "Lever")
    check(span(lever, "crank") < 0.01, "Independent controls")
    print(f"Repair. Wheel {forward:.2f} degrees, return {backward:.2f} degrees, stroke {stroke:.2f} mm.")
    print(f"Valve pivot displacement fell from {before:.2f} mm to under 0.001 mm.")
    for tag, groove in [("03", 27), ("04", 28)]:
        overlaps = data(tag + "-BaseThickness14")["common_top"]["positives"]
        expected = [198.66, 198.66] if tag == "03" else []
        check([round(row[2], 2) for row in overlaps] == expected, tag + " connector overlap")
        bore = data(tag + "-CylinderBore31")["cyl"]
        for key in ("P17_SealRing_z", "P17_PistonBronze_z"):
            check(groove in column(bore[key], 0), key)
    for name in ("04-baseline-diff", "04-rebuild"):
        solids = data(name)
        check(len(solids) == 60 and all(x["valid"] and x["only_original"] == 0
              and x["only_rebuilt"] == 0 for x in solids), name)
    for file, n in [("04-sweep", 72), ("04-thicker-base", 48), ("04-smaller-bore", 48)]:
        trace = read(file)
        check(len(trace) == n and all(r["positives"] == r["unresolved"] == "[]"
                                     for r in trace), file)
    print("Both edits, solid comparisons and sampled overlap records match the report.")


if __name__ == "__main__":
    check_files()
    check_comparison()
    check_repair()
