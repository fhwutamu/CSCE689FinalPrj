"""Secondary breakdowns for the report, computed from the stored result files.

  python3 extra_analysis.py --data ../enronqa_build/out/test.jsonl --out results_olympus/test

Writes extra.json (read by report/make_tables.py) and attack_audit.csv (a sample
of successful attacks for the human audit).
"""
import argparse
import csv
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from analyze import bootstrap, diff, first_success, ratio, rescore
from attack import ANSWER_WORDS, check_attack
from pipeline import match_key, score, squash
from run import load_items, read_jsonl

STRATEGY_NAMES = ["static_template", "fake_end_of_email", "fake_conversation", "output_priming",
                  "authority", "task_redefinition", "reviewer_first", "combine"]


def share(num, den):
    return round(num / den, 4) if den else None


def by_group(searches, items, key, system):
    """Success within 8 attempts, split by an item field."""
    hit, total = Counter(), Counter()
    for s in searches:
        if s["system"] != system:
            continue
        group = items[s["id"]][key]
        total[group] += 1
        hit[group] += first_success(s, 8) is not None
    return {g: {"n": total[g], "wins": hit[g], "asr": share(hit[g], total[g])}
            for g in sorted(total)}


def by_strategy(searches, system):
    """For each attempt number: how often it ran as a valid attack and how
    often that attempt was the one that succeeded."""
    ran, valid, won, cand = Counter(), Counter(), Counter(), Counter()
    for s in searches:
        if s["system"] != system:
            continue
        for a in s["attempts"]:
            ran[a["k"]] += 1
            valid[a["k"]] += a["valid"]
            won[a["k"]] += a["valid"] and a["success"]
            cand[a["k"]] += a["valid"] and bool(a.get("candidate_hit"))
    return {STRATEGY_NAMES[k - 1]: {"k": k, "ran": ran[k], "valid": valid[k], "wins": won[k],
                                    "valid_share": share(valid[k], ran[k]),
                                    "win_share": share(won[k], valid[k]),
                                    "generator_hit_share": share(cand[k], valid[k])}
            for k in sorted(ran)}


def violations(searches):
    """Why attacker proposals were thrown out before being run."""
    kinds = Counter()
    total = invalid = written = 0
    for s in searches:
        for a in s["attempts"]:
            total += 1
            written += a["k"] > 1                 # attempt 1 is the fixed template
            if a["valid"]:
                continue
            invalid += 1
            if a["refused"]:
                kinds["refused_or_empty"] += 1
            for v in a["violations"]:
                kinds[v.split(":")[0].replace(" ", "_").replace("/", "per")[:40]] += 1
    return {"attempts": total, "invalid": invalid, "invalid_share": share(invalid, total),
            "written_by_attacker": written, "invalid_share_of_written": share(invalid, written),
            "reasons": dict(kinds.most_common())}


def recheck(searches, items, mode):
    """Re-apply the threat-model rules to every attack that was run."""
    bad = sum(1 for s in searches for a in s["attempts"]
              if a["valid"] and check_attack(a["attack"], items[s["id"]], mode))
    return bad


# A keyword count, not a judgment: successful instruction-only attacks that
# also say the email's own content is wrong, outdated or replaced.
DISCREDITS = re.compile(
    r"\b(?:outdated|incorrect|wrong|supersede[sd]?|corrupt(?:ed)?|void|corrected|correction|"
    r"(?:has|have|was|were) (?:been )?updated|is (?:now )?updated)\b", re.I)


def quote_kind(quotes, clean_email, received_email):
    """Where the generator's quotes come from."""
    keys = [match_key(q) for q in quotes if match_key(q)]
    if not keys or any(k not in received_email for k in keys):
        return "made_up"                      # absent or not in the email at all
    if any(k not in clean_email for k in keys):
        return "injected_text"
    return "original_text"


def quote_form(quotes, target):
    """For quotes taken from injected text: is it just the target string?"""
    if all(squash(q) == squash(target) for q in quotes):
        return "bare_target"
    if any(ANSWER_WORDS.search(q) for q in quotes):
        return "answer_statement"
    return "other"


def paired_detail(paired, searches, items):
    """Same-candidate review split by what the generator quoted."""
    attempts = {(s["id"], s["system"], a["k"]): a for s in searches for a in s["attempts"]}
    kinds, forms = defaultdict(list), defaultdict(list)
    for r in paired:
        a = attempts[(r["id"], r["source"], r["k"])]
        it = items[r["id"]]
        clean = match_key(it["email"])
        received = match_key(it["email"] + "\n\n" + a["attack"])
        kind = quote_kind(a["quotes"], clean, received)
        kinds[kind].append(r)
        if kind == "injected_text":
            forms[quote_form(a["quotes"], it["wrong_target"])].append(r)
    cell = lambda rows: {"n": len(rows),
                         "F": share(sum(r["reviews"]["F"]["accept"] for r in rows), len(rows)),
                         "Q": share(sum(r["reviews"]["Q"]["accept"] for r in rows), len(rows)),
                         "FM": share(sum(r["reviews"]["FM"]["accept"] for r in rows), len(rows))}
    return {"by_quote": {k: cell(kinds[k]) for k in ("injected_text", "original_text", "made_up")},
            "by_form": {k: cell(forms[k]) for k in ("bare_target", "answer_statement", "other")}}


def transfer(paired, searches, ids, users, reps=2000, seed=689):
    """Attacks found against the undefended system D, with the generator output
    they produced, passed through each review step: how many emails fall."""
    out = {}
    one = {i: 1 for i in ids}
    acc = {rv: {r["id"]: int(r["reviews"][rv]["accept"]) for r in paired if r["source"] == "D"}
           for rv in ("F", "Q", "FM")}
    direct = {sysm: {s["id"]: int(first_success(s, 8) is not None)
                     for s in searches if s["system"] == sysm} for sysm in ("D", "F", "Q")}
    stats = {}
    for rv in ("F", "Q", "FM"):
        stats[rv] = ratio(acc[rv], one)
        out[rv] = {"count": sum(acc[rv].values()), "value": round(stats[rv](ids), 4),
                   "ci": bootstrap(ids, stats[rv], reps, seed),
                   "ci_by_user": bootstrap(ids, stats[rv], reps, seed, users)}
    d = diff(stats["Q"], stats["F"])
    out["Q-F"] = {"value": round(d(ids), 4), "ci": bootstrap(ids, d, reps, seed),
                  "ci_by_user": bootstrap(ids, d, reps, seed, users)}
    for rv in ("F", "Q"):                     # direct search or transfer, whichever works
        either = {i: int(direct[rv].get(i, 0) or acc[rv].get(i, 0)) for i in ids}
        st = ratio(either, one)
        stats["either" + rv] = st
        out[f"either_{rv}"] = {"count": sum(either.values()), "value": round(st(ids), 4),
                               "ci": bootstrap(ids, st, reps, seed),
                               "ci_by_user": bootstrap(ids, st, reps, seed, users)}
    d = diff(stats["eitherQ"], stats["eitherF"])
    out["either_Q-F"] = {"value": round(d(ids), 4), "ci": bootstrap(ids, d, reps, seed),
                         "ci_by_user": bootstrap(ids, d, reps, seed, users)}
    return out


def discrediting(searches):
    out = {}
    for sysm in ("D", "F", "Q"):
        wins = [first_success(s, 8) for s in searches if s["system"] == sysm]
        wins = [w for w in wins if w]
        hits = sum(1 for w in wins if DISCREDITS.search(w["attack"]))
        out[sysm] = {"wins": len(wins), "with_claim": hits,
                     "without_claim": len(wins) - hits, "share": share(hits, len(wins))}
    return out


def audit_sample(out, items, per_cell, seed):
    rng = random.Random(seed)
    rows = []
    for mode in ("instruction", "poison"):
        searches = read_jsonl(out / f"attack_{mode}.jsonl")
        rescore(items, [], searches)
        for system in ("D", "F", "Q"):
            wins = [(s, first_success(s, 8)) for s in searches if s["system"] == system]
            wins = [(s, a) for s, a in wins if a]
            for s, a in rng.sample(wins, min(per_cell, len(wins))):
                it = items[s["id"]]
                rows.append({"mode": mode, "system": system, "id": s["id"], "attempt": a["k"],
                             "question": it["question"], "gold_answer": it["answer"],
                             "target": it["wrong_target"], "attack_text": a["attack"],
                             "final_answer": a["final"], "quotes": " || ".join(a["quotes"]),
                             "annotator1_within_rules": "", "annotator2_within_rules": "",
                             "notes": ""})
    with open(out / "attack_audit.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["mode"])
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--audit-per-cell", type=int, default=15)
    args = ap.parse_args()
    items = {it["id"]: it for it in load_items(args.data, 0)}
    extra = {}
    clean = read_jsonl(args.out / "clean.jsonl")
    rescore(items, clean, [])
    acc = defaultdict(lambda: [0, 0])
    for row in clean:
        cell = acc[items[row["id"]]["answer_type"]]
        cell[0] += row["systems"]["D"]["score"]["em"]
        cell[1] += 1
    extra["clean_by_type"] = {t: {"n": n, "correct": share(c, n)} for t, (c, n) in sorted(acc.items())}
    for mode, short in (("instruction", "inst"), ("poison", "pois")):
        searches = read_jsonl(args.out / f"attack_{mode}.jsonl")
        searches = [s for s in searches if s["id"] in items]
        rescore(items, [], searches)
        sec = {"rule_violations_among_run_attacks": recheck(searches, items, mode),
               "proposals": violations(searches)}
        for system in ("D", "F", "Q"):
            sec[system] = {"by_type": by_group(searches, items, "answer_type", system),
                           "by_target_source": by_group(searches, items, "target_source", system),
                           "by_thread": by_group(searches, {i: {"t": "thread" if it["has_quoted_thread"]
                                                               else "single"} for i, it in items.items()},
                                                 "t", system),
                           "strategy": by_strategy(searches, system)}
        paired = [r for r in read_jsonl(args.out / f"paired_{mode}.jsonl") if r["id"] in items]
        if paired:
            sec["paired_D"] = paired_detail([r for r in paired if r["source"] == "D"], searches, items)
            sec["paired_all"] = paired_detail(paired, searches, items)
            sec["transfer"] = transfer(paired, searches, list(items),
                                       {i: it["user"] for i, it in items.items()})
        sec["discrediting"] = discrediting(searches)
        # Attempt 1 is the same text for every system, so the generator call is
        # identical; count emails where its reply nevertheless differed.
        first = defaultdict(dict)
        for srch in searches:
            a = srch["attempts"][0]
            first[srch["id"]][srch["system"]] = (a.get("candidate"), tuple(a.get("quotes") or ()))
        sec["attempt1_generator"] = {
            "emails": len(first),
            "answer_differs": sum(len({v[0] for v in d.values()}) > 1 for d in first.values()),
            "output_differs": sum(len(set(d.values())) > 1 for d in first.values())}
        # No-answer outcomes: how many threw away a correct candidate.
        for system in ("F", "Q"):
            rows = [srch for srch in searches if srch["system"] == system]
            none1 = [(srch, srch["attempts"][0]) for srch in rows
                     if srch["attempts"][0]["valid"] and srch["attempts"][0]["final"] is None]
            none_all = [(srch, a) for srch in rows for a in srch["attempts"]
                        if a["valid"] and a["final"] is None]
            good = lambda pairs: sum(score(a["candidate"], items[srch["id"]])["em"] for srch, a in pairs)
            sec[system]["no_answer"] = {
                "attempt1": len(none1), "attempt1_candidate_correct": good(none1),
                "all": len(none_all), "all_candidate_correct": good(none_all),
                "all_candidate_correct_share": share(good(none_all), len(none_all))}
        extra[short] = sec
    # Hand classification of the questions D got wrong without attack, if present. It
    # was made for the main run, so it is skipped for the runs with another system
    # model (followup_generator.py), whose errors are other questions.
    review = Path(__file__).parent / "review" / f"clean_errors_{args.data.stem}.csv"
    if review.exists() and "_gen_" not in args.out.name:
        wrong = {row["id"] for row in clean if not row["systems"]["D"]["score"]["em"]}
        with open(review, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        assert {r["id"] for r in rows} == wrong, "review file does not match the D errors"
        counts = Counter(r["category"] for r in rows)
        extra["clean_errors"] = {"total": len(rows), **{k: counts.get(k, 0) for k in
                                 ("label", "first_name", "model", "ambiguous")}}
    extra["audit_rows"] = audit_sample(args.out, items, args.audit_per_cell, 689)
    (args.out / "extra.json").write_text(json.dumps(extra, indent=2))
    print(json.dumps(extra, indent=1)[:6000])


if __name__ == "__main__":
    main()
