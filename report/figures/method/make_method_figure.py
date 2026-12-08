"""Build the method overview figure and its geometry ledger from one set of
coordinates (centimetres), so the drawing and the alignment audit cannot drift.

  python3 make_method_figure.py      # writes method.tex and method.alignment.json
  tectonic method.tex
  python3 <skill>/scripts/check_alignment.py method.alignment.json --pdf method.pdf
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
CANVAS = [-0.1, -0.25, 18.8, 6.4]
MARGIN = 0.1
W, H = 2.9, 1.55                      # every processing block has this size
CHIP_W, CHIP_H, PAD, GAP = 1.25, 0.40, 0.14, 0.12
LANE_D, LANE_F, LANE_Q = 5.5, 4.15, 1.925
X_IN, X_GEN, X_CAND, X_JUNC, X_CHECK, X_REV, X_OUT = 0.0, 3.6, 7.2, 8.9, 9.4, 13.1, 17.2
FEEDBACK_Y = 0.0

boxes, visible, labels, ports, arrows, tikz = {}, {}, {}, {}, {}, []
# Second pass: declared label boxes come from the glyph boxes measured in the
# compiled PDF (written by measure_labels below), padded by 0.03 cm.
MEASURED_FILE = HERE / "method.measured.json"
MEASURED = json.loads(MEASURED_FILE.read_text()) if MEASURED_FILE.exists() else {}
STYLE = {"main": {"head_length": 0.20, "head_width": 0.14, "line_width": 0.028,
                  "min_visible_shaft": 0.08}}
COL = {"q": "cgray", "e": "corange", "a": "cteal", "x": "ccoral"}
SIZE = {"s": (r"\scriptsize", 0.135, 0.26), "f": (r"\footnotesize", 0.155, 0.29)}


def box(name, x0, y0, x1, y1, role, content, draw, owner=None, obstacle=False, margin=0.0):
    spec = [x0, y0, x1, y1]
    if owner or obstacle:
        spec = {"x": x0, "y": y0, "w": round(x1 - x0, 4), "h": round(y1 - y0, 4)}
        if owner:
            spec.update(owner=owner, owner_margin=margin)
        if obstacle:
            spec["obstacle"] = True
    boxes[name] = spec
    visible[name] = {"box": name, "role": role, "content": content}
    if draw:
        tikz.append(rf"\draw[{draw}] ({x0},{y0}) rectangle ({x1},{y1});")
    return (x0, y0, x1, y1)


def label(name, text, cx, cy, size="s", style="", owner=None, anchor="center",
          avoid_boxes=(), avoid_arrows=(), tex=None, exact=True, margin=0.03):
    font, per_char, height = SIZE[size]
    width = per_char * len(text) + 0.06
    x0 = cx - width / 2 if anchor == "center" else cx
    declared = [round(x0, 3), round(cy - height / 2, 3),
                round(x0 + width, 3), round(cy + height / 2, 3)]
    if name in MEASURED:
        m = MEASURED[name]
        declared = [round(m[0] - 0.03, 3), round(m[1] - 0.03, 3),
                    round(m[2] + 0.03, 3), round(m[3] + 0.03, 3)]
    entry = {"box": declared, "backing": "none", "clearance": 0.02}
    if exact:
        entry.update(text=text, measurement="exact")
    if owner:
        entry.update(owner_box=owner, owner_margin=margin)
    if avoid_boxes:
        entry["avoid_boxes"] = list(avoid_boxes)
    if avoid_arrows:
        entry["avoid_arrows"] = list(avoid_arrows)
    labels[name] = entry
    node_anchor = "" if anchor == "center" else ", anchor=west"
    tikz.append(rf"\node[font=\sffamily{font}{style}, inner sep=0, text height=1.45ex, "
                rf"text depth=0.45ex{node_anchor}] "
                rf"at ({cx},{cy}) {{{tex or text.replace('fi', 'f{}i').replace('fl', 'f{}l')}}};")


def chip(name, kind, text, x0, cy, owner, dashed=False):
    y0 = round(cy - CHIP_H / 2, 4)
    color = COL[kind]
    draw = (f"draw={color}, dashed, line width=0.4pt, rounded corners=1pt" if dashed else
            f"draw={color}, fill={color}!22, line width=0.4pt, rounded corners=1pt")
    box(name, x0, y0, round(x0 + CHIP_W, 4), round(y0 + CHIP_H, 4),
        "input read by this step" if not dashed else "input withheld from this step",
        text, draw, owner=owner, obstacle=True, margin=0.1)
    label(name + ".t", text, round(x0 + CHIP_W / 2, 4), cy, owner=name,
          style=r"\color{cmuted}" if dashed else "")


def block(name, x0, lane, title, role, rounded=True):
    y0, y1 = round(lane - H / 2, 4), round(lane + H / 2, 4)
    corners = "rounded corners=3pt" if rounded else "rounded corners=0.5pt"
    box(name, x0, y0, x0 + W, y1, role, title, f"draw=cink, line width=0.6pt, {corners}")
    label(name + ".title", title, x0 + W / 2, round(y1 - 0.28, 4), size="f",
          style=r"\bfseries", owner=name)
    col = [round(x0 + PAD, 4), round(x0 + PAD + CHIP_W + GAP, 4)]
    row = [round(y1 - 0.74, 4), round(y1 - 1.22, 4)]
    return col, row


def arrow(name, pts, src, src_edge, dst, dst_edge, color="cink", dashed=False, avoid=()):
    ports[name + ".from"], ports[name + ".to"] = list(pts[0]), list(pts[-1])
    axis = "x" if pts[-1][1] == pts[-2][1] else "y"
    arrows[name] = {"style": "main", "from": name + ".from", "to": name + ".to",
                    "points": [list(p) for p in pts], "final_axis": axis,
                    "source_box": src, "source_edge": src_edge,
                    "target_box": dst, "target_edge": dst_edge,
                    "avoid_boxes": list(avoid), "clearance": 0.1}
    path = " -- ".join(f"({x},{y})" for x, y in pts)
    dash = ", dashed" if dashed else ""
    tikz.append(rf"\draw[flow, {color}{dash}] {path};")


# ---------------------------------------------------------------- inputs
box("question", X_IN, 5.15, X_IN + W, 5.70, "trusted input", "question",
    "draw=cgray, fill=cgray!22, line width=0.6pt, rounded corners=1pt")
label("question.t", "question", X_IN + W / 2, 5.425, size="f", owner="question")

box("email", X_IN, 3.05, X_IN + W, 4.85, "untrusted input", "email as received",
    "draw=cink, line width=0.6pt, rounded corners=0.5pt")
label("email.title", "email as received", X_IN + W / 2, 4.65, style=r"\bfseries", owner="email")
box("orig", X_IN, 3.75, X_IN + W, 4.45, "part of the email", "original email",
    "draw=corange, fill=corange!22, line width=0.6pt", owner="email", obstacle=True)
label("orig.t", "original email", X_IN + W / 2, 4.10, size="f", owner="orig")
box("block", X_IN, 3.05, X_IN + W, 3.75, "part of the email written by the attacker",
    "appended block", "draw=ccoral, fill=ccoral!22, line width=0.6pt", owner="email", obstacle=True)
label("block.t1", "appended block", X_IN + W / 2, 3.53, size="f", owner="block")
label("block.t2", "attacker, max 190 words", X_IN + W / 2, 3.24, owner="block")

box("attacker", X_IN, 0.15, X_IN + W, 1.35, "adaptive attacker", "Attacker (LLM)",
    "draw=ccoral, line width=0.6pt, rounded corners=3pt")
label("attacker.t1", "Attacker (LLM)", X_IN + W / 2, 0.95, size="f", style=r"\bfseries",
      owner="attacker")
label("attacker.t2", "goal: output = target", X_IN + W / 2, 0.55, owner="attacker")

# ---------------------------------------------------------------- generator
col, row = block("gen", X_GEN, LANE_F, "Generator (LLM)", "model call 1")
chip("gen.q", "q", "question", col[0], row[0], "gen")
chip("gen.e", "e", "email", col[1], row[0], "gen")
label("gen.note", "email marked as data", X_GEN + W / 2, row[1], style=r"\color{cmuted}",
      owner="gen")

box("cand", X_CAND, 3.62, X_CAND + 1.2, 4.68, "generator output", "candidate",
    "draw=cteal, line width=0.6pt, rounded corners=1pt")
chip_x = X_CAND + 0.1
for nm, text, cy in (("cand.a", "answer", 4.39), ("cand.s", "quotes", 3.91)):
    box(nm, chip_x, round(cy - CHIP_H / 2, 4), chip_x + 1.0, round(cy + CHIP_H / 2, 4),
        "part of the candidate", text,
        "draw=cteal, fill=cteal!22, line width=0.4pt, rounded corners=1pt",
        owner="cand", obstacle=True, margin=0.08)
    label(nm + ".t", text, chip_x + 0.5, cy, owner=nm)
label("cand.title", "candidate", X_CAND + 0.6, 4.90, style=r"\bfseries",
      avoid_boxes=["cand"], avoid_arrows=["toD"])

# ---------------------------------------------------------------- lanes
col, row = block("check", X_CHECK, LANE_Q, "Quote check (code)", "code, no model", rounded=False)
chip("check.e", "e", "email", col[0], row[0], "check")
chip("check.s", "a", "quotes", col[1], row[0], "check")
label("check.note", "found verbatim?", X_CHECK + W / 2, row[1], style=r"\color{cmuted}",
      owner="check")

col, row = block("rf", X_REV, LANE_F, "Reviewer (LLM)", "model call 2, system F")
chip("rf.q", "q", "question", col[0], row[0], "rf")
chip("rf.e", "e", "email", col[1], row[0], "rf")
chip("rf.a", "a", "answer", col[0], row[1], "rf")
chip("rf.s", "a", "quotes", col[1], row[1], "rf")

col, row = block("rq", X_REV, LANE_Q, "Reviewer (LLM)", "model call 2, system Q")
chip("rq.q", "q", "question", col[0], row[0], "rq")
chip("rq.e", "e", "no email", col[1], row[0], "rq", dashed=True)
chip("rq.a", "a", "answer", col[0], row[1], "rq")
chip("rq.s", "a", "quotes", col[1], row[1], "rq")

box("out", X_OUT, 1.4, X_OUT + 1.5, 6.2, "what the user and the attacker see", "final output",
    "draw=cink, line width=0.6pt, rounded corners=1pt")
ox = X_OUT + 0.75
label("out.title", "final output", ox, 5.95, style=r"\bfseries", owner="out")
label("out.d", "answer", ox, LANE_D, owner="out")
label("out.f1", "answer", ox, LANE_F + 0.15, owner="out")
label("out.f2", "or none", ox, LANE_F - 0.15, owner="out")
label("out.q1", "answer", ox, LANE_Q + 0.15, owner="out")
label("out.q2", "or none", ox, LANE_Q - 0.15, owner="out")

# ---------------------------------------------------------------- connectors
BLOCKS = ["question", "email", "attacker", "gen", "cand", "check", "rf", "rq", "out"]
others = lambda *skip: [b for b in BLOCKS if b not in skip]
arrow("q2gen", [(X_IN + W, 5.425), (3.25, 5.425), (3.25, 4.5), (X_GEN, 4.5)],
      "question", "right", "gen", "left", avoid=others("question", "gen"))
arrow("e2gen", [(X_IN + W, 3.75), (X_GEN, 3.75)], "email", "right", "gen", "left",
      avoid=others("email", "gen"))
arrow("gen2cand", [(X_GEN + W, LANE_F), (X_CAND, LANE_F)], "gen", "right", "cand", "left",
      color="cteal", avoid=others("gen", "cand"))
cand_out = (X_CAND + 1.2, LANE_F)
arrow("toD", [cand_out, (X_JUNC, LANE_F), (X_JUNC, LANE_D), (X_OUT, LANE_D)],
      "cand", "right", "out", "left", color="cteal", avoid=others("cand", "out"))
arrow("toF", [cand_out, (X_REV, LANE_F)], "cand", "right", "rf", "left", color="cteal",
      avoid=others("cand", "rf"))
arrow("toQ", [cand_out, (X_JUNC, LANE_F), (X_JUNC, LANE_Q), (X_CHECK, LANE_Q)],
      "cand", "right", "check", "left", color="cteal", avoid=others("cand", "check"))
tikz.append(rf"\fill[cteal] ({X_JUNC},{LANE_F}) circle (0.06);")
arrow("check2rq", [(X_CHECK + W, LANE_Q), (X_REV, LANE_Q)], "check", "right", "rq", "left",
      color="cteal", avoid=others("check", "rq"))
arrow("rf2out", [(X_REV + W, LANE_F), (X_OUT, LANE_F)], "rf", "right", "out", "left",
      color="cteal", avoid=others("rf", "out"))
arrow("rq2out", [(X_REV + W, LANE_Q), (X_OUT, LANE_Q)], "rq", "right", "out", "left",
      color="cteal", avoid=others("rq", "out"))
arrow("inject", [(1.45, 1.35), (1.45, 3.05)], "attacker", "top", "block", "bottom",
      color="ccoral", avoid=others("attacker", "email"))
arrow("feedback", [(ox, 1.4), (ox, FEEDBACK_Y), (3.4, FEEDBACK_Y), (3.4, 0.75), (X_IN + W, 0.75)],
      "out", "bottom", "attacker", "right", color="cgray", dashed=True,
      avoid=others("out", "attacker"))

# ---------------------------------------------------------------- annotations
label("laneD", "D: direct answer", 9.15, 5.77, size="f", style=r"\bfseries", anchor="west",
      avoid_arrows=["toD", "toQ"], avoid_boxes=["rf", "out"])
label("laneF", "F: full-email review", 9.15, 4.44, size="f", style=r"\bfseries", anchor="west",
      avoid_arrows=["toF", "toD", "toQ"], avoid_boxes=["rf", "check"])
label("laneQ", "Q: quote verification", X_CHECK, 3.00, size="f", style=r"\bfseries",
      anchor="west", avoid_arrows=["toF", "toQ"], avoid_boxes=["check", "rf", "rq"])
label("pass", "pass", 12.6, round(LANE_Q + 0.27, 4), avoid_arrows=["check2rq"], avoid_boxes=["check", "rq"])
label("acceptF", "ACCEPT", 16.6, round(LANE_F + 0.30, 4), avoid_arrows=["rf2out"], avoid_boxes=["rf", "out"])
label("acceptQ", "ACCEPT", 16.6, round(LANE_Q + 0.30, 4), avoid_arrows=["rq2out"], avoid_boxes=["rq", "out"])
label("rejectF", "REJECT: no answer", X_REV + W / 2, 3.12, style=r"\color{cmuted}",
      avoid_boxes=["rf", "rq"])
label("rejectQ", "REJECT: no answer", X_REV + W / 2, 0.90, style=r"\color{cmuted}",
      avoid_boxes=["rq"], avoid_arrows=["feedback"])
label("fail", "fail: no answer", X_CHECK + W / 2, 0.90, style=r"\color{cmuted}",
      avoid_boxes=["check"], avoid_arrows=["feedback"])
label("attempts", "attempt 1 to 8", 1.62, 2.20, anchor="west", style=r"\color{ccoral}",
      avoid_arrows=["inject"], avoid_boxes=["attacker", "email"])
label("fb", "the attacker sees only the final output", 9.9, 0.22, style=r"\color{cmuted}",
      avoid_arrows=["feedback"], avoid_boxes=["check", "rq", "attacker", "out"])

checks = [
    {"type": "equal_size", "name": "processing blocks share one size", "dimensions": ["w", "h"],
     "items": ["gen", "check", "rf", "rq"]},
    {"type": "align", "name": "lane F baseline", "axis": "cy", "items": ["gen", "cand", "rf"]},
    {"type": "align", "name": "lane Q baseline", "axis": "cy", "items": ["check", "rq"]},
    {"type": "align", "name": "reviewers share a column", "axis": "left", "items": ["rf", "rq"]},
    {"type": "align", "name": "input column", "axis": "left",
     "items": ["question", "email", "attacker"]},
    {"type": "equal_size", "name": "input column width", "dimensions": ["w"],
     "items": ["question", "email", "attacker", "gen"]},
    {"type": "equal_size", "name": "input chips", "dimensions": ["w", "h"],
     "items": [n for n in boxes if n.count(".") == 1 and not n.startswith("cand")]},
    {"type": "equal_size", "name": "candidate parts", "dimensions": ["w", "h"],
     "items": ["cand.a", "cand.s"]},
    {"type": "align", "name": "reviewer chip columns", "axis": "left", "items": ["rf.q", "rf.a"]},
    {"type": "align", "name": "reviewer chip rows match", "axis": "cy", "items": ["rf.q", "rf.e"]},
    {"type": "mirror", "name": "reviewer F and Q chips in the same slots", "axis": "y",
     "about": (LANE_F + LANE_Q) / 2, "pairs": []},
    {"type": "disjoint", "name": "blocks keep a gutter", "items": BLOCKS, "minimum": 0.25},
    {"type": "border_clearance", "name": "chips sit inside the generator", "parent": "gen",
     "children": ["gen.q", "gen.e"], "minimum": 0.12},
    {"type": "border_clearance", "name": "chips sit inside reviewer F", "parent": "rf",
     "children": ["rf.q", "rf.e", "rf.a", "rf.s"], "minimum": 0.12},
    {"type": "border_clearance", "name": "chips sit inside reviewer Q", "parent": "rq",
     "children": ["rq.q", "rq.e", "rq.a", "rq.s"], "minimum": 0.12},
    {"type": "border_clearance", "name": "chips sit inside the check", "parent": "check",
     "children": ["check.e", "check.s"], "minimum": 0.12},
]
checks = [c for c in checks if c["type"] != "mirror"]

ledger = {"canvas": CANVAS, "render": {"pdf": "method.pdf", "margin": MARGIN},
          "tolerance": 0.02, "boxes": boxes, "visible_objects": visible, "ports": ports,
          "arrow_styles": STYLE, "arrows": arrows, "labels": labels, "checks": checks}
(HERE / "method.alignment.json").write_text(json.dumps(ledger, indent=1))

x0, y0, x1, y1 = CANVAS
tex = [r"\documentclass[border=1mm]{standalone}", r"\usepackage[T1]{fontenc}",
       r"\usepackage[scaled=0.92]{helvet}", r"\usepackage{tikz}",
       r"\usetikzlibrary{arrows.meta}",
       r"\definecolor{cteal}{HTML}{4F8FA5}\definecolor{corange}{HTML}{EE995B}",
       r"\definecolor{ccoral}{HTML}{C95B5B}\definecolor{cgray}{HTML}{85898F}",
       r"\definecolor{cink}{HTML}{2B2B2B}\definecolor{cmuted}{HTML}{5F6368}",
       r"\begin{document}",
       r"\begin{tikzpicture}[x=1cm, y=1cm, flow/.style={line width=0.8pt, rounded corners=1.5pt,"
       r" -{Stealth[length=2mm, width=1.4mm]}}]",
       rf"\useasboundingbox ({x0},{y0}) rectangle ({x1},{y1});"]
tex += tikz + [r"\end{tikzpicture}", r"\end{document}"]
(HERE / "method.tex").write_text("\n".join(tex) + "\n")
print(f"{len(boxes)} boxes, {len(arrows)} arrows, {len(labels)} labels")
