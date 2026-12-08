"""Copy the glyph boxes that the alignment checker measured in the compiled PDF
into method.measured.json, which make_method_figure.py uses on its next run."""
import json
from pathlib import Path
here = Path(__file__).parent
report = json.loads((here / "method-report.json").read_text())
out = {}
for item in report["results"]:
    if item["type"] == "label" and item["details"].get("measured_box"):
        out[item["name"].split(": ", 1)[1]] = item["details"]["measured_box"]
(here / "method.measured.json").write_text(json.dumps(out, indent=1))
print(len(out), "labels measured")
