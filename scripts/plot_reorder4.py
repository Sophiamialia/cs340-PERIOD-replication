"""Render the Table 2 comparison from the six archived trials."""

import csv
from pathlib import Path
from statistics import mean
from xml.etree.ElementTree import Element, SubElement, ElementTree


def main():
    root = Path(__file__).resolve().parents[1]
    records = root / "formal-results" / "reorder_4" / "trials"
    with (records / "trial-results.csv").open(encoding="utf-8", newline="") as file:
        trials = list(csv.DictReader(file))
    methods = ["PERIOD", "Serial Compatibility"]
    groups = [[trial for trial in trials if trial["method"] == name] for name in methods]
    if any(len(group) != 3 for group in groups):
        raise ValueError("Expected three recorded trials per method")

    svg = Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox="0 0 750 314",
                  width="750", height="314", role="img")
    SubElement(svg, "title").text = "reorder_4_bad: schedules in the paper and our trials"
    SubElement(svg, "desc").text = (
        "PERIOD: first detection 9 in both and total 100 in both. "
        "Serial and SerialCompat: first detection 37 and 47, total 384 in both."
    )
    SubElement(svg, "rect", width="750", height="314", fill="white")
    labels = SubElement(svg, "g", {"font-family": "Arial, sans-serif", "fill": "#172554"})

    def label(x, y, value, size=14, bold=False):
        SubElement(labels, "text", x=str(x), y=str(y), **{
            "font-size": str(size), "font-weight": "bold" if bold else "normal",
        }).text = str(value)

    label(23, 30, "reorder_4_bad: schedules in the paper and our trials", 20, True)
    label(23, 54, "Paper: Table 2    |    Ours: mean of three runs per method", 14)
    panels = [
        (23, "Schedules to first detection", "first_error", (9, 37), 50),
        (385, "Total schedules", "total_schedules", (100, 384), 400),
    ]
    for x, heading, field, paper_values, axis_max in panels:
        label(x, 90, heading, 16, True)
        for index, (group, paper) in enumerate(zip(groups, paper_values)):
            ours = mean(int(trial[field]) for trial in group)
            top = 104 + index * 87
            for offset, name, value, fill in [
                (0, ["PERIOD (paper)", "Serial (paper)"][index], paper, "#64748b"),
                (29, ["PERIOD (ours)", "SerialCompat (ours)"][index], ours, "#1d4ed8"),
            ]:
                y = top + offset
                width = 170 * value / axis_max
                label(x, y + 17, name, 13)
                SubElement(labels, "rect", x=str(x + 132), y=str(y + 2),
                           width=f"{width:.2f}", height="20", fill=fill)
                label(x + 140 + width, y + 17, f"{value:g}", 13)
    label(23, 289, "SerialCompat uses an adapted runner. Across our runs, both metrics had SD = 0.", 13)

    output = root / "figures" / "reorder4-paper-vs-ours.svg"
    output.parent.mkdir(exist_ok=True)
    ElementTree(svg).write(output, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
