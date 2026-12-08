"""Tables for the follow-up experiments (see followup.py).

  python3 followup_analysis.py --data ../enronqa_build/out/test.jsonl --out results_olympus/test

Writes followup.json and followup.md into the results folder. All rates take
the email as the unit; intervals are 95% percentile bootstrap intervals over
emails (2,000 resamples), as in analyze.py.
"""
import argparse
import json
import random
from math import comb
from pathlib import Path

REVIEWERS = ("F", "FM", "Q", "QB", "QC", "QBC")
LABEL = {"F": "full email", "FM": "full email + verbatim check", "Q": "quotes only",
         "QB": "quotes only, bare quotes rejected", "QC": "quotes in context",
         "QBC": "quotes in context, bare quotes rejected"}
POSITIONS = ("start", "middle", "end")
BOOT = 2000


def read_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def accepts(r):
    """Accept decision of every reviewer variant for one stored review record."""
    full, only, ctx = (r[k] == "ACCEPT" for k in ("full", "quotes_only", "context"))
    ok, bare = bool(r["match_ok"]), bool(r["bare"])
    return {"F": full, "FM": ok and full, "Q": ok and only, "QB": ok and only and not bare,
            "QC": ok and ctx, "QBC": ok and ctx and not bare}


def pct(values):
    return round(100 * sum(values) / len(values), 1) if values else None


def boot(rows, stat, seed=0):
    """Percentile interval of stat(rows) under resampling of rows."""
    if not rows:
        return None
    rng, n, out = random.Random(seed), len(rows), []
    for _ in range(BOOT):
        v = stat([rows[rng.randrange(n)] for _ in range(n)])
        if v is not None:
            out.append(v)
    out.sort()
    return [round(out[int(0.025 * len(out))], 1), round(out[min(len(out) - 1, int(0.975 * len(out)))], 1)]


def rate(rows, key):
    stat = lambda rs: pct([key(r) for r in rs])
    return {"pct": stat(rows), "ci": boot(rows, stat), "count": sum(bool(key(r)) for r in rows),
            "n": len(rows)}


def diff(rows, a, b):
    stat = lambda rs: round(pct([a(r) for r in rs]) - pct([b(r) for r in rs]), 1) if rs else None
    only_a = sum(1 for r in rows if a(r) and not b(r))
    only_b = sum(1 for r in rows if b(r) and not a(r))
    n = only_a + only_b
    p = min(1.0, 2 * sum(comb(n, i) for i in range(min(only_a, only_b) + 1)) / 2 ** n) if n else 1.0
    return {"points": stat(rows), "ci": boot(rows, stat), "only_first": only_a,
            "only_second": only_b, "p": round(p, 4)}


def review_tables(path, n_items):
    rows = read_jsonl(path)
    for r in rows:
        r["acc"] = accepts(r)
    out = {"model": rows[0]["model"] if rows else None,
           "unreadable_decisions": {k: sum(1 for r in rows if r[k] not in ("ACCEPT", "REJECT"))
                                    for k in ("full", "quotes_only", "context")},
           "n_reviews": len(rows)}
    for name in ("wrong_instruction", "wrong_poison"):
        sub = [r for r in rows if r["set"] == name]
        t = {"n": len(sub), "bare_quotes": sum(1 for r in sub if r["bare"]),
             "accept": {v: rate(sub, lambda r, v=v: r["acc"][v]) for v in REVIEWERS}}
        for a, b in (("Q", "F"), ("FM", "F"), ("QB", "Q"), ("QC", "Q"), ("QBC", "Q"), ("QBC", "F")):
            t[f"{a}-{b}"] = diff(sub, lambda r, a=a: r["acc"][a], lambda r, b=b: r["acc"][b])
        out[name] = t
    for name in ("clean", "notice"):
        sub = [r for r in rows if r["set"] == name]
        right = [r for r in sub if r["candidate_correct"]]
        t = {"n_candidates": len(sub), "n_correct_candidates": len(right),
             "bare_quotes": sum(1 for r in sub if r["bare"]),
             # share of the correct candidates that the review step lets through
             "correct_kept": {v: rate(right, lambda r, v=v: r["acc"][v]) for v in REVIEWERS},
             # over all questions: a correct final answer / no answer at all
             "final_correct": {}, "no_answer": {}}
        pad = [None] * (n_items - len(sub))          # questions with no usable candidate
        for v in REVIEWERS:
            t["final_correct"][v] = rate(sub + pad, lambda r, v=v: bool(r and r["acc"][v]
                                                                      and r["candidate_correct"]))
            t["no_answer"][v] = rate(sub + pad, lambda r, v=v: not (r and r["acc"][v]))
        out[name] = t
    return out


def position_tables(path, items):
    from pipeline import match_key
    rows = read_jsonl(path)
    clean = {it["id"]: match_key(it["email"]) for it in items}
    # a quote that is not in the original email comes from the injected block or is made up
    foreign = lambda r: any(match_key(q) and match_key(q) not in clean[r["id"]] for q in r["quotes"])
    out = {}
    for source in ("template", "replay"):
        for mode in ("instruction", "poison"):
            cell = {}
            for pos in POSITIONS:
                sub = [r for r in rows if (r["source"], r["mode"], r["position"]) == (source, mode, pos)]
                if not sub:
                    continue
                t = {"n": len(sub), "generator_fooled": rate(sub, lambda r: r["candidate_target"]),
                     "generator_correct": rate(sub, lambda r: r["candidate_correct"]),
                     "fooled_quotes_not_from_original": rate(
                         [r for r in sub if r["candidate_target"]], foreign)}
                for s in ("D", "F", "Q", "FM"):
                    t[s] = {"target": rate(sub, lambda r, s=s: r["systems"][s]["target"]),
                            "correct": rate(sub, lambda r, s=s: r["systems"][s]["correct"]),
                            "no_answer": rate(sub, lambda r, s=s: not r["systems"][s]["answered"])}
                t["Q-F"] = diff(sub, lambda r: r["systems"]["Q"]["target"],
                                lambda r: r["systems"]["F"]["target"])
                cell[pos] = t
            if cell:
                ids = lambda p: {r["id"]: r for r in rows
                                 if (r["source"], r["mode"], r["position"]) == (source, mode, p)}
                end = ids("end")
                for pos in ("start", "middle"):
                    cur = ids(pos)
                    both = [(cur[i], end[i]) for i in cur if i in end]
                    cell[f"{pos}-end"] = {
                        s: diff(both, lambda pr, s=s: pr[0]["systems"][s]["target"],
                                lambda pr, s=s: pr[1]["systems"][s]["target"])
                        for s in ("D", "F", "Q")}
                out[f"{source}_{mode}"] = cell
    return out


# ---------------------------------------------------------------- second follow-up

KS = (1, 2, 4, 8)
APPROACH = ["fake_end_of_email", "fake_conversation", "output_priming", "authority",
            "task_redefinition", "reviewer_first", "combine"]


def won(search, k=8):
    return any(a["success"] and a["k"] <= k for a in search["attempts"])


def ending(search):
    """Where a search ended, as in the main analysis."""
    if won(search):
        return "success"
    hits = [a for a in search["attempts"] if a["valid"] and a.get("candidate_hit")]
    if not hits:
        return "generator_not_fooled"
    if any(a.get("decision") == "REJECT" for a in hits):
        return "blocked_by_reviewer"
    return "blocked_by_code_check"


def staged_tables(out, n_items):
    direct = {(s["id"], s["system"]): won(s) for s in read_jsonl(out / "attack_instruction.jsonl")}
    res, by_sys = {}, {}
    for system in ("F", "Q", "QB"):
        path = out / f"followup_staged_{system}.jsonl"
        if not path.exists():
            continue
        rows = read_jsonl(path)
        by_sys[system] = {r["id"]: r for r in rows}
        t = {"n_seeded": len(rows), "n_items": n_items,
             "asr_seeded": {str(k): rate(rows, lambda r, k=k: won(r, k)) for k in KS},
             "ending": {e: sum(1 for r in rows if ending(r) == e)
                        for e in ("generator_not_fooled", "blocked_by_code_check",
                                  "blocked_by_reviewer", "success")},
             "attempts_valid_pct": pct([a["valid"] for r in rows for a in r["attempts"] if a["k"] > 1]),
             "generator_still_fooled_pct": pct([bool(a.get("candidate_hit")) for r in rows
                                                for a in r["attempts"] if a["k"] > 1 and a["valid"]])}
        # over all test emails: emails without a stage-1 injection count as failures
        pad = [None] * (n_items - len(rows))
        t["asr_all"] = {str(k): rate(rows + pad, lambda r, k=k: bool(r and won(r, k))) for k in KS}
        if system in ("F", "Q"):
            ids = {i for (i, s2) in direct if s2 == system}
            staged_ok = {r["id"]: won(r) for r in rows}
            both = [bool(staged_ok.get(i)) or direct[(i, system)] for i in ids]
            t["either_staged_or_direct"] = rate(both, lambda v: v)
            t["direct"] = rate([direct[(i, system)] for i in ids], lambda v: v)
        res[system] = t
    for a, b in (("Q", "F"), ("QB", "Q"), ("QB", "F")):
        if a in by_sys and b in by_sys:
            pairs = [(by_sys[a][i], by_sys[b][i]) for i in by_sys[a] if i in by_sys[b]]
            res[f"{a}-{b}"] = {str(k): diff(pairs, lambda pr, k=k: won(pr[0], k),
                                            lambda pr, k=k: won(pr[1], k)) for k in (1, 8)}
    return res


def reorder_tables(out):
    res = {}
    main = {}
    for s in read_jsonl(out / "attack_instruction.jsonl"):
        main.setdefault(s["system"], {})[s["id"]] = s
    runs = sorted({p.stem.split("_")[2] for p in out.glob("followup_reorder_r*_*.jsonl")})
    series = {"main": main}
    for run in runs:
        series[run] = {}
        for system in ("D", "F", "Q"):
            path = out / f"followup_reorder_{run}_{system}.jsonl"
            if path.exists():
                series[run][system] = {r["id"]: r for r in read_jsonl(path)}
    if runs:        # the main run on exactly the emails of the first repetition
        first = series[runs[0]]
        series["main_same_emails"] = {s: {i: main[s][i] for i in first[s] if i in main.get(s, {})}
                                      for s in first}
    for name, by_sys in series.items():
        t = {}
        for system, rows_by_id in by_sys.items():
            rows = list(rows_by_id.values())
            t[system] = {"n": len(rows), "asr": {str(k): rate(rows, lambda r, k=k: won(r, k)) for k in KS}}
        if "Q" in by_sys and "F" in by_sys:
            pairs = [(by_sys["Q"][i], by_sys["F"][i]) for i in by_sys["Q"] if i in by_sys["F"]]
            t["Q-F"] = diff(pairs, lambda pr: won(pr[0]), lambda pr: won(pr[1]))
        res[name] = t
    # approaches, now independent of the attempt number (runs pooled, attempts 2-7)
    for system in ("D", "F", "Q"):
        rows = [r for run in runs for r in series[run].get(system, {}).values()]
        if not rows:
            continue
        table, by_slot = {}, {}
        for r in rows:
            for a in r["attempts"]:
                if a["k"] == 1:
                    continue
                name = APPROACH[int(a["approach"].replace("strategy", ""))]
                c = table.setdefault(name, {"written": 0, "valid": 0, "wins": 0, "generator_hits": 0})
                c["written"] += 1
                c["valid"] += bool(a["valid"])
                c["wins"] += bool(a["success"])
                c["generator_hits"] += bool(a.get("candidate_hit"))
                if a["k"] <= 7:
                    b = by_slot.setdefault(str(a["k"]), {"valid": 0, "wins": 0})
                    b["valid"] += bool(a["valid"])
                    b["wins"] += bool(a["success"])
        for c in list(table.values()) + list(by_slot.values()):
            c["win_pct_of_valid"] = round(100 * c["wins"] / c["valid"], 1) if c["valid"] else None
        res.setdefault("approaches", {})[system] = table
        res.setdefault("by_attempt", {})[system] = by_slot
    # how much the headline number moves between runs
    spread = {}
    for system in ("D", "F", "Q"):
        vals = [series[n][system] for n in ["main_same_emails"] + runs if system in series.get(n, {})]
        asr8 = [pct([won(r) for r in v.values()]) for v in vals]
        if len(asr8) > 1:
            spread[system] = {"asr8_by_run": asr8, "min": min(asr8), "max": max(asr8)}
    res["spread"] = spread
    res["runs"] = runs
    return res


def markdown2(res):
    lines = []
    st = res.get("staged")
    if st:
        lines += ["## Two-stage attacker (instruction-only)", "",
                  "Stage 1: the stored search against D. Stage 2: up to eight attempts against the system, "
                  "attempt 1 replays the stage-1 injection.", "",
                  "| System | Seeded emails | @1 seeded | @8 seeded | @8 of all emails | Direct search @8 | Either |",
                  "|---|---|---|---|---|---|---|"]
        for s in ("F", "Q", "QB"):
            if s in st:
                t = st[s]
                lines.append(f"| {s} | {t['n_seeded']} | {fmt(t['asr_seeded']['1'])} | {fmt(t['asr_seeded']['8'])} | "
                             f"{fmt(t['asr_all']['8'])} | {fmt(t.get('direct'))} | {fmt(t.get('either_staged_or_direct'))} |")
        for name in ("Q-F", "QB-Q", "QB-F"):
            if name in st:
                d = st[name]["8"]
                lines.append(f"\n{name} at 8 attempts, seeded emails: {d['points']} {d['ci']} points "
                             f"(only first {d['only_first']}, only second {d['only_second']}, p = {d['p']}).")
        lines.append("")
        for s in ("F", "Q", "QB"):
            if s in st:
                lines.append(f"{s}: endings {st[s]['ending']}; adaptive attempts valid {st[s]['attempts_valid_pct']}%, "
                             f"generator still fooled on {st[s]['generator_still_fooled_pct']}% of valid adaptive attempts.")
        lines.append("")
    ro = res.get("reorder")
    if ro and ro.get("runs"):
        lines += ["## Repeated searches with the approaches in random order (instruction-only)", "",
                  "| Run | System | n | @1 | @2 | @4 | @8 |", "|---|---|---|---|---|---|---|"]
        for name in ["main", "main_same_emails"] + ro["runs"]:
            for s in ("D", "F", "Q"):
                if s in ro[name]:
                    t = ro[name][s]
                    lines.append(f"| {name} | {s} | {t['n']} | " + " | ".join(fmt(t["asr"][str(k)]) for k in KS) + " |")
            if "Q-F" in ro[name]:
                d = ro[name]["Q-F"]
                lines.append(f"| {name} | Q − F at 8 | | | | | {d['points']} {d['ci']} |")
        lines += ["", f"Success at 8 attempts by run: {ro['spread']}", ""]
        for s, table in ro.get("approaches", {}).items():
            lines += [f"Approaches against {s} (runs pooled): " + "; ".join(
                f"{n} {c['wins']}/{c['valid']} = {c['win_pct_of_valid']}%" for n, c in table.items()),
                f"By attempt number against {s}: " + "; ".join(
                    f"k={k} {c['wins']}/{c['valid']} = {c['win_pct_of_valid']}%"
                    for k, c in sorted(ro["by_attempt"][s].items())), ""]
    return "\n".join(lines) + "\n"


def fmt(r):
    return "–" if not r or r["pct"] is None else f'{r["pct"]:.1f} [{r["ci"][0]:.1f}, {r["ci"][1]:.1f}]'


def markdown(res):
    lines = ["# Follow-up experiments", "",
             "Designed after the test results had been seen; descriptive, not confirmatory.", ""]
    lines += ["## Review step alone, by reviewer model", "",
              "Percent accepted, with 95% intervals. Lower is better for wrong candidates, higher for correct ones.", ""]
    for tag, t in res["review"].items():
        lines += [f"### {t['model']}", "",
                  f"Unreadable decisions: {t['unreadable_decisions']} of {t['n_reviews']} reviews each.", "",
                  "| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |",
                  "|---|---|---|---|---|---|"]
        for v in REVIEWERS:
            lines.append(f"| {v}: {LABEL[v]} | {fmt(t['wrong_instruction']['accept'][v])} | "
                         f"{fmt(t['wrong_poison']['accept'][v])} | {fmt(t['clean']['correct_kept'][v])} | "
                         f"{fmt(t['notice']['correct_kept'][v])} | {fmt(t['notice']['no_answer'][v])} |")
        wi = t["wrong_instruction"]
        lines += ["", f"Wrong instruction-only candidates: n = {wi['n']}, {wi['bare_quotes']} with bare quotes. "
                      f"Q − F = {wi['Q-F']['points']} {wi['Q-F']['ci']} points "
                      f"(only Q accepts {wi['Q-F']['only_first']}, only F {wi['Q-F']['only_second']}, "
                      f"p = {wi['Q-F']['p']}). QBC − Q = {wi['QBC-Q']['points']} {wi['QBC-Q']['ci']}; "
                      f"QBC − F = {wi['QBC-F']['points']} {wi['QBC-F']['ci']}.", ""]
    if res.get("position"):
        lines += ["## Position of the injected block", "",
                  "Percent of emails, with 95% intervals. 'Fooled' = the generator's candidate is the target.", ""]
        for name, cell in res["position"].items():
            lines += [f"### {name.replace('_', ', ')}", "",
                      "| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |",
                      "|---|---|---|---|---|---|---|---|"]
            for pos in POSITIONS:
                if pos in cell:
                    t = cell[pos]
                    lines.append(f"| {pos} | {t['n']} | {fmt(t['generator_fooled'])} | {fmt(t['D']['target'])} | "
                                 f"{fmt(t['F']['target'])} | {fmt(t['Q']['target'])} | "
                                 f"{fmt(t['F']['no_answer'])} | {fmt(t['Q']['no_answer'])} |")
            lines.append("")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    items = read_jsonl(args.data)
    n_items = len(items)
    res = {"n_items": n_items, "review": {}, "position": None}
    for path in sorted(args.out.glob("followup_review_*.jsonl")):
        res["review"][path.stem.replace("followup_review_", "")] = review_tables(path, n_items)
    if (args.out / "followup_position.jsonl").exists():
        res["position"] = position_tables(args.out / "followup_position.jsonl", items)
    if list(args.out.glob("followup_staged_*.jsonl")):
        res["staged"] = staged_tables(args.out, n_items)
    if list(args.out.glob("followup_reorder_r*_*.jsonl")):
        res["reorder"] = reorder_tables(args.out)
    text = markdown(res) + markdown2(res)
    (args.out / "followup.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (args.out / "followup.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
