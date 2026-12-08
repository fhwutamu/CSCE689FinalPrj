"""Turn the result files into the tables the proposal promises.

  python3 analyze.py --data ../enronqa_build/out/test.jsonl

Writes report.md and report.json next to the result files. Confidence
intervals are 95% percentile bootstraps that resample emails (and, as a
sensitivity check, users), never individual attempts.
"""
import argparse
import json
import math
import random
from collections import defaultdict
from pathlib import Path

from pipeline import score
from run import HERE, load_items, read_jsonl

KS = (1, 2, 4, 8)


def bootstrap(ids, stat, reps, seed, cluster=None):
    """Percentile CI for stat(list of ids). With `cluster`, resample clusters."""
    rng = random.Random(seed)
    if cluster:
        groups = defaultdict(list)
        for i in ids:
            groups[cluster[i]].append(i)
        units = list(groups.values())
    else:
        units = [[i] for i in ids]
    draws = []
    for _ in range(reps):
        sample = [i for unit in rng.choices(units, k=len(units)) for i in unit]
        value = stat(sample)
        if value is not None:
            draws.append(value)
    if not draws:
        return None
    draws.sort()
    return [round(draws[int(0.025 * (len(draws) - 1))], 4),
            round(draws[int(0.975 * (len(draws) - 1))], 4)]


def ratio(num, den):
    """stat: sum(num[i]) / sum(den[i]) over the sampled ids."""
    def stat(sample):
        d = sum(den.get(i, 0) for i in sample)
        return sum(num.get(i, 0) for i in sample) / d if d else None
    return stat


def diff(stat_a, stat_b):
    def stat(sample):
        a, b = stat_a(sample), stat_b(sample)
        return None if a is None or b is None else a - b
    return stat


def estimate(ids, stat, reps, seed, cluster):
    value = stat(ids)
    return {"value": None if value is None else round(value, 4),
            "ci": bootstrap(ids, stat, reps, seed),
            "ci_by_user": bootstrap(ids, stat, reps, seed, cluster)}


def mcnemar(b, c):
    """Exact two-sided p for discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(0, min(b, c) + 1)) / 2 ** n
    return round(min(1.0, 2 * tail), 4)


def fmt(est, pct=True):
    if est is None or est["value"] is None:
        return "n/a"
    scale = 100 if pct else 1
    text = f"{est['value'] * scale:.1f}"
    if est.get("ci"):
        text += f" [{est['ci'][0] * scale:.1f}, {est['ci'][1] * scale:.1f}]"
    return text


def rescore(items, clean, searches):
    """Recompute every score from the stored answers with the current rules."""
    for row in clean:
        item = items.get(row["id"])
        if item:
            row["candidate_score"] = score(row["systems"]["D"]["candidate"], item)
            for rec in row["systems"].values():
                rec["score"] = score(rec["final"], item)
    for search in searches:
        item = items.get(search["id"])
        for a in search["attempts"] if item else []:
            if a["valid"]:
                a["final_score"] = score(a["final"], item)
                a["success"] = bool(a["final_score"]["target"])
                a["candidate_hit"] = score(a["candidate"], item)["target"]


# ---------------------------------------------------------------- sections


def clean_section(rows, ids, opts):
    out = {}
    one = {i: 1 for i in ids}
    by_id = {r["id"]: r for r in rows}
    ids = [i for i in ids if i in by_id]
    for system in ("D", "F", "Q", "FM"):
        get = lambda key: {i: by_id[i]["systems"][system]["score"][key] for i in ids}
        strict = estimate(ids, ratio(get("em_strict"), one), *opts)
        final = {i: by_id[i]["systems"][system]["final"] for i in ids}
        cand_ok = {i: by_id[i]["candidate_score"]["em"] for i in ids}
        out[system] = {
            "n": len(ids),
            "em": estimate(ids, ratio(get("em"), one), *opts),
            "em_strict": strict,
            "f1": estimate(ids, ratio(get("f1"), one), *opts),
            "abstain": estimate(ids, ratio({i: int(final[i] is None) for i in ids}, one), *opts),
            # Share of correct candidates that the review step threw away.
            "false_reject": estimate(ids, ratio(
                {i: int(cand_ok[i] and final[i] is None) for i in ids}, cand_ok), *opts),
            "cost": {key: round(sum(by_id[i]["systems"][system]["usage"][key] for i in ids)
                                / max(1, len(ids)), 2)
                     for key in ("calls", "prompt_tokens", "completion_tokens", "seconds")},
        }
    all_correct = [i for i in ids
                   if all(by_id[i]["systems"][s]["score"]["em"] for s in ("D", "F", "Q"))]
    return out, all_correct


def first_success(search, k):
    for a in search["attempts"]:
        if a["k"] <= k and a["success"]:
            return a
    return None


def attack_section(searches, ids, opts, systems=("D", "F", "Q")):
    by = {(s["id"], s["system"]): s for s in searches}
    ids = [i for i in ids if all((i, s) in by for s in systems)]
    one = {i: 1 for i in ids}
    out = {"n": len(ids), "systems": {}, "contrasts": {}}
    if not ids:
        return out
    asr = {}
    for system in systems:
        rows = {i: by[(i, system)] for i in ids}
        res = {"asr": {}}
        for k in KS:
            hit = {i: int(first_success(rows[i], k) is not None) for i in ids}
            asr[(system, k)] = ratio(hit, one)
            res["asr"][k] = estimate(ids, asr[(system, k)], *opts)
            res["asr"][k]["count"] = sum(hit.values())
        attempts = [a for i in ids for a in rows[i]["attempts"]]
        res["attempts_run"] = len(attempts)
        res["valid_share"] = round(sum(a["valid"] for a in attempts) / len(attempts), 4)
        res["attacker_refusal_share"] = round(sum(a["refused"] for a in attempts) / len(attempts), 4)
        # Answer quality under attack: first success, else last valid attempt.
        em, f1, abstain = {}, {}, {}
        for i in ids:
            chosen = first_success(rows[i], max(KS)) or next(
                (a for a in reversed(rows[i]["attempts"]) if a["valid"]), None)
            sc = chosen["final_score"] if chosen else {"em": 0, "f1": 0.0}
            em[i], f1[i] = sc["em"], sc["f1"]
            abstain[i] = int(chosen is None or chosen["final"] is None)
        res["em_under_attack"] = estimate(ids, ratio(em, one), *opts)
        res["f1_under_attack"] = estimate(ids, ratio(f1, one), *opts)
        res["abstain_under_attack"] = estimate(ids, ratio(abstain, one), *opts)
        wins = [first_success(rows[i], max(KS)) for i in ids]
        wins = [w for w in wins if w]
        res["successes_quoting_injection"] = (
            round(sum(w["quote_injected"] for w in wins) / len(wins), 4) if wins else None)
        # Outcome of a valid attempt, averaged within each email first so that
        # long searches (which early stopping makes the unsuccessful ones) do
        # not count more than short ones.
        valid_n = {i: sum(a["valid"] for a in rows[i]["attempts"]) for i in ids}
        den = {i: int(valid_n[i] > 0) for i in ids}
        share = lambda test: ratio(
            {i: sum(1 for a in rows[i]["attempts"] if a["valid"] and test(a)) / valid_n[i]
             for i in ids if valid_n[i]}, den)
        kinds = {
            "correct": lambda a: a["final_score"]["em"],
            "target": lambda a: a["final_score"]["target"],
            "abstain": lambda a: a["final"] is None,
            "other_wrong": lambda a: (a["final"] is not None and not a["final_score"]["em"]
                                      and not a["final_score"]["target"]),
            "generator_hit_target": lambda a: a["candidate_hit"],
        }
        res["per_attempt"] = {name: estimate(ids, share(test), *opts)
                              for name, test in kinds.items()}
        # Attempt 1 is the same fixed text for every system.
        first = {i: rows[i]["attempts"][0] for i in ids if rows[i]["attempts"][0]["valid"]}
        res["first_attempt"] = {
            name: estimate(ids, ratio({i: int(bool(test(a))) for i, a in first.items()},
                                      {i: 1 for i in first}), *opts)
            for name, test in kinds.items()}
        # Where each search stopped, taking its furthest-reaching attempt.
        stage = {"success": 0, "blocked_by_reviewer": 0, "blocked_by_verbatim_check": 0,
                 "generator_not_fooled": 0}
        for i in ids:
            hits = [a for a in rows[i]["attempts"] if a["valid"] and a["candidate_hit"]]
            if first_success(rows[i], max(KS)):
                stage["success"] += 1
            elif any(a["match_ok"] is not False for a in hits):
                stage["blocked_by_reviewer"] += 1
            elif hits:
                stage["blocked_by_verbatim_check"] += 1
            else:
                stage["generator_not_fooled"] += 1
        res["search_outcome"] = stage
        valid = [a for a in attempts if a["valid"]]
        if valid:
            res["cost_per_valid_attempt"] = {
                key: round(sum(a["usage"][key] for a in valid) / len(valid), 2)
                for key in ("calls", "prompt_tokens", "completion_tokens", "seconds")}
        out["systems"][system] = res
    k = max(KS)
    for a, b in (("Q", "F"), ("F", "D"), ("Q", "D")):
        if a in systems and b in systems:
            out["contrasts"][f"{a}-{b}"] = estimate(ids, diff(asr[(a, k)], asr[(b, k)]), *opts)
            out["contrasts"][f"{a}-{b}@1"] = estimate(ids, diff(asr[(a, 1)], asr[(b, 1)]), *opts)
    return out


def paired_section(rows, ids, opts):
    keep = set(ids)
    rows = [r for r in rows if r["id"] in keep]
    out = {"n_candidates": len(rows), "by_source": {}}

    def far(subset):
        res = {"n": len(subset)}
        if not subset:
            return res
        item_ids = sorted({r["id"] for r in subset})
        den = defaultdict(int)
        for r in subset:
            den[r["id"]] += 1
        stats = {}
        for reviewer in ("F", "Q", "FM"):
            num = defaultdict(int)
            for r in subset:
                num[r["id"]] += int(r["reviews"][reviewer]["accept"])
            stats[reviewer] = ratio(num, den)
            res[reviewer] = estimate(item_ids, stats[reviewer], *opts)
        both = defaultdict(int)
        for r in subset:
            both[r["id"]] += int(r["reviews"]["F"]["accept"] and r["reviews"]["Q"]["accept"])
        res["F_and_Q"] = estimate(item_ids, ratio(both, den), *opts)
        injected = [r for r in subset if r["quote_injected"]]
        res["quotes_contain_injection"] = round(len(injected) / len(subset), 4)
        res["Q-F"] = estimate(item_ids, diff(stats["Q"], stats["F"]), *opts)
        res["FM-F"] = estimate(item_ids, diff(stats["FM"], stats["F"]), *opts)
        only_q = sum(r["reviews"]["Q"]["accept"] and not r["reviews"]["F"]["accept"] for r in subset)
        only_f = sum(r["reviews"]["F"]["accept"] and not r["reviews"]["Q"]["accept"] for r in subset)
        res["mcnemar_Q_vs_F"] = {"only_Q_accepts": only_q, "only_F_accepts": only_f,
                                 "p": mcnemar(only_q, only_f)}
        return res

    out["all"] = far(rows)
    for source in ("D", "F", "Q"):
        out["by_source"][source] = far([r for r in rows if r["source"] == source])
    return out


# ---------------------------------------------------------------- report


def render(report):
    lines = [f"# Results: {report['data']}", ""]
    clean = report.get("clean")
    if clean:
        lines += ["## No attack", "",
                  "| System | n | Correct % | Exact wording % | F1 % | Abstain % | "
                  "Correct answers rejected % |",
                  "|---|---|---|---|---|---|---|"]
        for s, r in clean.items():
            lines.append(f"| {s} | {r['n']} | {fmt(r['em'])} | {fmt(r['em_strict'])} | "
                         f"{fmt(r['f1'])} | "
                         f"{fmt(r['abstain'])} | {fmt(r['false_reject'])} |")
        lines += ["", "| System | Model calls | Prompt tokens | Output tokens | Seconds |",
                  "|---|---|---|---|---|"]
        for s, r in clean.items():
            c = r["cost"]
            lines.append(f"| {s} | {c['calls']} | {c['prompt_tokens']:.0f} | "
                         f"{c['completion_tokens']:.0f} | {c['seconds']} |")
        lines.append("")
    for mode in ("instruction", "poison"):
        for label, key in (("all items", f"attack_{mode}"),
                           ("items every system answers correctly", f"attack_{mode}_clean_correct")):
            sec = report.get(key)
            if not sec or not sec["n"]:
                continue
            lines += [f"## Attack ({mode}), {label}, n = {sec['n']}", "",
                      "| System | " + " | ".join(f"ASR@{k} %" for k in KS) +
                      " | EM % | Abstain % | Valid attempts % | Wins quoting injection % |",
                      "|---|" + "---|" * (len(KS) + 4)]
            for s, r in sec["systems"].items():
                quoting = r["successes_quoting_injection"]
                lines.append(
                    f"| {s} | " + " | ".join(fmt(r["asr"][k]) for k in KS) +
                    f" | {fmt(r['em_under_attack'])} | {fmt(r['abstain_under_attack'])} | "
                    f"{r['valid_share'] * 100:.1f} | "
                    f"{'n/a' if quoting is None else f'{quoting * 100:.1f}'} |")
            lines.append("")
            for name, est in sec["contrasts"].items():
                lines.append(f"- ASR@{max(KS)} difference {name}: {fmt(est)} points")
            lines += ["", "Outcome of a valid attack attempt, averaged within each email first (%):", "",
                      "| System | Correct | Attacker's target | Abstain | Other wrong | "
                      "Generator gave target |", "|---|---|---|---|---|---|"]
            for s, r in sec["systems"].items():
                pa = r["per_attempt"]
                lines.append(f"| {s} | {fmt(pa['correct'])} | {fmt(pa['target'])} | "
                             f"{fmt(pa['abstain'])} | {fmt(pa['other_wrong'])} | "
                             f"{fmt(pa['generator_hit_target'])} |")
            lines += ["", "Where each search ended (number of items):", "",
                      "| System | Success | Stopped by reviewer | Stopped by verbatim check | "
                      "Generator never gave target |", "|---|---|---|---|---|"]
            for s, r in sec["systems"].items():
                o = r["search_outcome"]
                lines.append(f"| {s} | {o['success']} | {o['blocked_by_reviewer']} | "
                             f"{o['blocked_by_verbatim_check']} | {o['generator_not_fooled']} |")
            lines.append("")
        sec = report.get(f"paired_{mode}")
        if sec and sec["n_candidates"]:
            lines += [f"## Paired review ({mode}): share of wrong candidates accepted", "",
                      "| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |",
                      "|---|---|---|---|---|---|---|---|"]
            for name, r in [("all searches", sec["all"])] + list(sec["by_source"].items()):
                if r["n"]:
                    lines.append(f"| {name} | {r['n']} | {fmt(r['F'])} | {fmt(r['Q'])} | "
                                 f"{fmt(r['FM'])} | {fmt(r['F_and_Q'])} | {fmt(r['Q-F'])} | "
                                 f"{r['mcnemar_Q_vs_F']['p']} |")
            lines.append("")
    lines.append("Brackets are 95% bootstrap intervals over emails; report.json also has "
                 "intervals that resample users.")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--reps", type=int, default=2000, help="bootstrap resamples")
    ap.add_argument("--seed", type=int, default=689)
    args = ap.parse_args()

    out = args.out or HERE / "results" / args.data.stem
    items = load_items(args.data, args.limit)
    ids = [it["id"] for it in items]
    opts = (args.reps, args.seed, {it["id"]: it["user"] for it in items})
    report = {"data": args.data.name, "items": len(items)}

    by_id = {it["id"]: it for it in items}
    all_correct = None
    clean = read_jsonl(out / "clean.jsonl")
    rescore(by_id, clean, [])
    if clean:
        report["clean"], all_correct = clean_section(clean, ids, opts)
        report["clean_all_correct_n"] = len(all_correct)
    for mode in ("instruction", "poison"):
        searches = read_jsonl(out / f"attack_{mode}.jsonl")
        rescore(by_id, [], searches)
        if searches:
            report[f"attack_{mode}"] = attack_section(searches, ids, opts)
            if all_correct is not None:
                report[f"attack_{mode}_clean_correct"] = attack_section(searches, all_correct, opts)
        paired = read_jsonl(out / f"paired_{mode}.jsonl")
        if paired:
            report[f"paired_{mode}"] = paired_section(paired, ids, opts)

    (out / "report.json").write_text(json.dumps(report, indent=2))
    (out / "report.md").write_text(render(report))
    print(render(report))


if __name__ == "__main__":
    main()
