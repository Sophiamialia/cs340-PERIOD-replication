"""Regenerate the RQ2 and RQ3 figures shown in the repository README."""

import csv
import re
from pathlib import Path
from statistics import mean
from xml.etree.ElementTree import Element, ElementTree, SubElement


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "formal-results"


def canvas(title, description, height):
    svg = Element("svg", xmlns="http://www.w3.org/2000/svg", width="750",
                  height=str(height), viewBox=f"0 0 750 {height}", role="img")
    SubElement(svg, "title").text = title
    SubElement(svg, "desc").text = description
    rect(svg, 0, 0, 750, height, "white")
    text(svg, 24, 33, title, 20, True)
    return svg


def rect(svg, x, y, width, height, color):
    SubElement(svg, "rect", x=str(x), y=str(y), width=str(width),
               height=str(height), fill=color)


def text(svg, x, y, value, size=14, bold=False):
    SubElement(svg, "text", x=str(x), y=str(y), fill="#172554", **{
        "font-family": "Arial, sans-serif", "font-size": str(size),
        "font-weight": "bold" if bold else "normal",
    }).text = str(value)


def detection_figure():
    readme = (RESULTS / "RQ2" / "README.md").read_text(encoding="utf-8")
    section = readme.split("## Detection under a shared attempt limit", 1)[1]
    table = section.split("## Full-run results", 1)[0]
    rows = re.findall(r"(?m)^\| `([^`]+)` \| (\d+) \| (\d+/10) \| (\d+/10) \| (\d+/10) \|$", table)
    if len(rows) != 4:
        raise ValueError("Expected four benchmark rows in the RQ2 detection table")
    description = "; ".join(
        f"{name}, first {limit} attempts: PERIOD {period}, SerialCompat {serial}, Native {native}"
        for name, limit, period, serial, native in rows
    )
    svg = canvas("RQ2 — Bug detection within a shared attempt limit", description, 282)
    text(svg, 24, 58, "Trials with a target assertion failure, out of ten per method")
    starts = (24, 213, 354, 473, 604)
    for x, label in zip(starts, ("Benchmark", "Attempt limit", "PERIOD", "SerialCompat", "Native")):
        text(svg, x, 96, label, 13, True)
    for i, row in enumerate(rows):
        y = 125 + 35 * i
        for col, (x, value) in enumerate(zip(starts, row)):
            if col >= 2:
                background = "#dbeafe" if value != "0/10" else "#f1f5f9"
                rect(svg, x - 7, y - 17, 91, 25, background)
            text(svg, x, y, value)
    return svg


def timing_figure():
    base = RESULTS / "RQ3"
    means = []
    for name, folder in (("reorder_5_bad", base), ("reorder_10_bad", base / "reorder_10_bad")):
        values = {"native": [], "period": []}
        for n in range(1, 4):
            with (folder / f"batch-{n}" / "timing.csv").open(newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    if row["outcome"] == "completed" and row["exit_code"] == "0":
                        values[row["mode"]].append(float(row["elapsed_ms"]))
        if any(len(samples) != 30 for samples in values.values()):
            raise ValueError(f"Expected 30 successful timings per method for {name}")
        means.append((name, mean(values["native"]), mean(values["period"])))
    description = "; ".join(f"{name}: Native {native:.3f} ms, PERIOD {period:.3f} ms"
                            for name, native, period in means)
    svg = canvas("RQ3 — Native and PERIOD execution time", description, 283)
    text(svg, 24, 58, "Ubuntu guest · Mean milliseconds per execution · 30 timings per method")
    scale = 400 / max(max(native, period) for _, native, period in means)
    for i, (name, native, period) in enumerate(means):
        y = 94 + 94 * i
        text(svg, 24, y, name, 15, True)
        for offset, label, value, fill in ((10, "Native", native, "#64748b"),
                                           (37, "PERIOD", period, "#1d4ed8")):
            top = y + offset
            width = round(scale * value, 2)
            text(svg, 24, top + 15, label, 13)
            rect(svg, 115, top, width, 20, fill)
            text(svg, 125 + width, top + 15, f"{value:.3f} ms", 13)
    return svg


if __name__ == "__main__":
    for name, svg in (("rq2-detection", detection_figure()), ("rq3-runtime", timing_figure())):
        ElementTree(svg).write(ROOT / "figures" / f"{name}.svg", encoding="utf-8", xml_declaration=True)
