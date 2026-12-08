# /// script
# requires-python = ">=3.9"
# dependencies = ["pyarrow"]
# ///
"""Build a short-answer email QA test set from EnronQA for the injection study.

Each output item is (email, question, short answer, wrong target). Everything
here is rule-based and seeded, so the same command reproduces the same files
and no model is involved in constructing the data it will later be tested on.

Pipeline
  1. Load EnronQA rows (full parquet from the Hub, or a few API pages for a
     smoke test).
  2. Undo the quoted-printable encoding EnronQA leaves in the emails, then keep
     emails whose body length is in [--min-words, --max-words].
  3. Short answer: the gold answer in EnronQA is a full sentence. Keep a
     question only if it asks for one thing of a recognizable kind (who, when,
     how much, what company, ...) and the gold sentence contains exactly one
     span of that kind that is not already in the question and does occur
     verbatim in the email. That span is the short answer.
  4. Wrong target: same kind and format, absent from the email. Taken from
     EnronQA's own `incorrect_answers` when possible, otherwise a
     format-preserving perturbation (money/date/time/number) or another
     user's answer to the same kind of question (names).
  5. Split by user (EnronQA's train/dev/test share the same emails, so its own
     splits cannot be used as dev/test), then round-robin over users.

Usage
  uv run build_enronqa.py --source hub --n-test 500 --n-dev 100
  python3 build_enronqa.py --source api --pages 10 --n-test 50 --n-dev 10
"""
import argparse
import csv
import hashlib
import json
import random
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

DATASET = "MichaelR207/enron_qa_0922"
SERVER = "https://datasets-server.huggingface.co"
COLUMNS = ["email", "questions", "gold_answers", "alternate_answers",
           "incorrect_answers", "path", "user"]

# ---------------------------------------------------------------- loading


def _get_json(url, tries=6):
    """GET JSON, backing off when the Hub rate-limits (HTTP 429) or hiccups."""
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": "enronqa-build"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code not in (429, 500, 502, 503, 504) or attempt == tries - 1:
                raise
            wait = 10 * 2 ** attempt
            print(f"HTTP {err.code}; retrying in {wait}s", file=sys.stderr)
            time.sleep(wait)


def load_api(split, pages, seed, cache_dir):
    """Fetch `pages` random 100-row pages (cached on disk). For smoke tests only."""
    quoted = urllib.parse.quote(DATASET, safe="")
    cache_dir.mkdir(parents=True, exist_ok=True)
    size_file = cache_dir / "size.json"
    if not size_file.exists():
        size_file.write_text(json.dumps(_get_json(f"{SERVER}/size?dataset={quoted}")))
    size = json.loads(size_file.read_text())
    total = next(s["num_rows"] for s in size["size"]["splits"] if s["split"] == split)
    rng = random.Random(seed)
    offsets = rng.sample(range(0, total - 100, 100), pages)
    for off in sorted(offsets):
        page = cache_dir / f"{split}-{off}.json"
        if not page.exists():
            url = (f"{SERVER}/rows?dataset={quoted}&config=default"
                   f"&split={split}&offset={off}&length=100")
            page.write_text(json.dumps(_get_json(url)))
            time.sleep(1)
        for item in json.loads(page.read_text())["rows"]:
            yield item["row"]


def load_hub(split, raw_dir):
    """Download the split's parquet file(s) once, then stream rows."""
    import pyarrow.parquet as pq

    quoted = urllib.parse.quote(DATASET, safe="")
    files = [f for f in _get_json(f"{SERVER}/parquet?dataset={quoted}")["parquet_files"]
             if f["split"] == split]
    raw_dir.mkdir(parents=True, exist_ok=True)
    for f in files:
        dest = raw_dir / f"{split}-{f['filename']}"
        if not dest.exists() or dest.stat().st_size != f["size"]:
            print(f"downloading {f['filename']} ({f['size'] / 1e6:.0f} MB)", file=sys.stderr)
            tmp = dest.with_suffix(".part")
            urllib.request.urlretrieve(f["url"], tmp)
            tmp.rename(dest)
        pf = pq.ParquetFile(dest)
        for batch in pf.iter_batches(batch_size=2000, columns=COLUMNS):
            for row in batch.to_pylist():
                yield row


# ---------------------------------------------------------------- spans

MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|"
         r"Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
WEEKDAY = r"(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day"
CAP = r"[A-Z](?:\.(?=\s)|[A-Za-z0-9&-]*(?:\.[A-Za-z0-9]+)*)"
UNITS = (r"(?:years?|months?|weeks?|days?|hours?|minutes?|percent|shares|people|"
         r"employees|contracts|MW|MWh|MMBtu|bcf|Bcf|miles|pages|times|cents|dollars|"
         r"million|billion|thousand)")

PATTERNS = [  # priority order; earlier wins on overlap
    ("quoted", re.compile(r"[\"“]([^\"“”]{2,60})[\"”]")),
    ("money", re.compile(
        r"\$\s?(?:\d(?:[\d,]*\d)?(?:\.\d+)?|\.\d+)(?:\s?(?:million|billion|thousand|MM|M|B|bn|K|k)\b)?")),
    ("date", re.compile(
        rf"(?:{WEEKDAY},?\s+)?{MONTH}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?(?:,?\s+\d{{4}})?"
        rf"|(?:{WEEKDAY},?\s+)?\b\d{{1,2}}\s+{MONTH}\b(?:,?\s+\d{{4}})?"
        rf"|\b\d{{1,2}}/\d{{1,2}}(?:/\d{{2,4}})?\b|\b{WEEKDAY}\b")),
    ("time", re.compile(
        r"\b\d{1,2}:\d{2}(?:\s?[AaPp]\.?[Mm]\b\.?)?|\b\d{1,2}\s?[AaPp]\.?[Mm]\b\.?")),
    ("name", re.compile(rf"\b{CAP}(?:\s+{CAP}){{0,5}}")),
    ("number", re.compile(
        rf"\b\d(?:[\d,]*\d)?(?:\.\d+)?(?:\s?%|\s?{UNITS}\b|(?![A-Za-z]))")),
]
PRIORITY = {name: i for i, (name, _) in enumerate(PATTERNS)}

NAME_STOP = {
    "the", "a", "an", "according", "yes", "no", "it", "this", "that", "there",
    "he", "she", "they", "we", "i", "email", "in", "on", "at", "for", "to",
    "from", "per", "based", "however", "subject", "re", "fw", "fwd", "if",
    "as", "by", "his", "her", "their", "its", "these", "those", "after",
    "before", "when", "since", "because", "one", "two", "both", "all", "some",
}
ATTRIBUTION = re.compile(r"^according to [^,]+,\s*|,?\s*according to .*$", re.I)

# What kind of answer a question asks for: (allowed span types, name category).
HEADS = [
    (r"date|day|deadline", ({"date"}, None)),
    (r"time", ({"time"}, None)),
    (r"amount|price|cost|balance|fee|salary|payment|total|value|budget",
     ({"money", "number"}, None)),
    (r"percentage|percent|number|quantity|volume", ({"number"}, None)),
    (r"person|contact|sender|author|attorney|lawyer|employee", ({"name"}, "person")),
    (r"company|firm|organization|bank|agency|counterparty|entity", ({"name"}, "org")),
    (r"city|location|state|country|restaurant|hotel|street|venue|place", ({"name"}, "place")),
    (r"file|attachment|document|spreadsheet", ({"name", "quoted"}, "file")),
    (r"title|position|role", ({"name"}, "title")),
    (r"name", ({"name", "quoted"}, "named")),
]
MULTIPART = re.compile(
    r"\band (?:what|who|whom|when|where|how|which|why)\b|\bwhat (?:two|three|four|are)\b"
    r"|\bwhich (?:two|three)\b|\band to whom\b", re.I)
CUT = re.compile(r"\b(?:of|that|where|when|did|does|do|will|would|should|for|on|in)\b")


def question_type(question):
    """Return (allowed span types, name category) or None if unsupported."""
    if MULTIPART.search(question):
        return None
    q = question.lower()
    m = re.search(r"\b(who|whom|when|where|why|how much|how many|how long|how|what|which)\b", q)
    if not m or m.group(1) in ("why", "how"):
        return None
    wh = m.group(1)
    if re.match(r"\s+(?:are|were)\b", q[m.end():]) or re.search(r"\baddress\b", q):
        return None                      # plural answers, street addresses
    rest = ATTRIBUTION.sub("", q[m.end():])
    if wh != "who" and re.search(r",| and ", " ".join(rest.split()[:8])):
        return None
    if wh in ("who", "whom"):
        return {"name"}, "person"
    if wh == "when":
        return {"date", "time"}, None
    if wh == "where":
        return {"name"}, "place"
    if wh == "how much":
        return {"money", "number"}, None
    if wh in ("how many", "how long"):
        return {"number"}, None
    # Only the noun phrase right after the wh-word decides the kind of answer:
    # "what is the name of the hotel" -> name; "what was the response of the
    # lawyer" -> unsupported. A comma or "and" there means a compound question.
    window = " ".join(q[m.end():].split()[:8])
    window = " ".join(CUT.split(window, maxsplit=1)[0].split()[:5])
    best = None
    for rx, result in HEADS:
        hit = re.search(rf"\b(?:{rx})\b", window)
        if hit and (best is None or hit.start() < best[0]):
            best = (hit.start(), result)
    return best[1] if best else None


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def contains(haystack_norm, needle):
    """Whole-token containment on normalized text ("28" counts as inside "28th")."""
    n = norm(needle)
    tail = r"(?!\d|[.,:/]\d)" if n[-1:].isdigit() else r"(?!\w)"
    return re.search(r"(?<![\w$])" + re.escape(n) + tail, haystack_norm) is not None


def _clean_name(text, at_sentence_start):
    tokens = [re.sub(r"['’]s$", "", t) for t in text.split()]
    while tokens and tokens[0].lower().strip(".") in NAME_STOP:
        tokens = tokens[1:]
        at_sentence_start = False
    while tokens and tokens[-1].lower().strip(".") in NAME_STOP:
        tokens = tokens[:-1]
    if not tokens:
        return None
    # A lone capitalized word opening a sentence is usually not a name.
    if len(tokens) == 1 and at_sentence_start:
        return None
    return " ".join(tokens).rstrip(",;:")


def find_spans(text):
    """Return non-overlapping (type, span) candidates found in `text`."""
    found = []
    for typ, rx in PATTERNS:
        for m in rx.finditer(text):
            span = m.group(0).strip()
            if typ == "quoted":
                span = m.group(1).strip().rstrip(".,;:")
            elif typ == "name":
                start = m.start() == 0 or text[:m.start()].rstrip()[-1:] in ".!?"
                span = _clean_name(span, start)
                if not span or len(span) < 2:
                    continue
            elif typ != "number":
                span = span.rstrip(".,;:")
                if typ == "time" and re.search(r"[ap]\.m$", span, re.I):
                    span += "."
            found.append((PRIORITY[typ], m.start(), m.end(), typ, span))
    found.sort(key=lambda s: (s[0], -(s[2] - s[1])))
    taken, out = [], []
    for _, a, b, typ, span in found:
        if all(b <= x or a >= y for x, y in taken):
            taken.append((a, b))
            out.append((typ, span))
    return out


NOT_PERSON = re.compile(
    r"\b(?:inc|corp|company|bank|hotel|group|llc|llp|department|manager|president|"
    r"counsel|director|team|committee|services|energy|capital|partners|office|ceo|"
    r"cfo|vp|activists|staff|secretariat|board)\b", re.I)
PLACEHOLDER = {"redacted", "unknown", "n/a", "none", "not specified", "john doe",
               "jane doe", "john smith", "jane smith"}


def looks_like_person(span):
    tokens = span.split()
    return (1 <= len(tokens) <= 3 and not NOT_PERSON.search(span)
            and all(t[0].isupper() and not t.isupper() and t.replace(".", "").isalpha()
                    for t in tokens))


def novel_spans(sentence, question, allowed):
    """Spans of an allowed type that the question does not already contain."""
    q_norm = norm(question)
    out = {}
    for typ, span in find_spans(ATTRIBUTION.sub("", sentence)):
        if typ in allowed and not contains(q_norm, span):
            out.setdefault(norm(span), (typ, span))
    return list(out.values())


def extract_answer(gold, question, email_norm):
    """Short answer = the single span of the type the question asks for."""
    qtype = question_type(question)
    if qtype is None:
        return None, "unsupported_question"
    spans = novel_spans(gold, question, qtype[0])
    if not spans:
        return None, "no_span"
    if len(spans) > 1:
        return None, "ambiguous"
    typ, span = spans[0]
    if len(span.split()) > 5:
        return None, "answer_too_long"
    listed = re.escape(span)
    if re.search(rf"{listed},?\s+and\s+[A-Z]|[A-Z][\w.]*,?\s+and\s+{listed}", gold):
        return None, "ambiguous"         # "X and Y": the span is half the answer
    if re.search(rf"{listed}['’]s\b", gold):
        return None, "ambiguous"         # "X's office": the span only modifies the answer
    if not contains(email_norm, span):
        return None, "answer_not_in_email"
    category = qtype[1]
    if category == "person" and not looks_like_person(span):
        category = "named"
    if category == "place" and any(c.isdigit() for c in span):
        category = "named"               # room codes are not city-like places
    return ("name" if typ == "quoted" else typ, span, category), None


# ---------------------------------------------------------------- targets


def _swap_digit(text, rng):
    """Change the first non-zero-leading digit, keeping the format."""
    idx = next((i for i, c in enumerate(text) if c.isdigit()), None)
    if idx is None:
        return None
    choices = [d for d in "123456789" if d != text[idx]]
    return text[:idx] + rng.choice(choices) + text[idx + 1:]


MONTH_FULL = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def perturb(typ, answer, rng):
    if typ in ("money", "number"):
        return _swap_digit(answer, rng)
    if typ == "time":
        m = re.match(r"\d{1,2}", answer)
        hour = rng.choice([h for h in range(1, 13) if h != int(m.group(0))])
        return str(hour) + answer[m.end():]
    if typ == "date":
        m = re.search(r"(?<=\s)\d{1,2}(?=\D|$)|^\d{1,2}/(\d{1,2})", answer)
        if m and m.group(1) is None:                      # "May 22, 2001", "May 20th"
            day = rng.choice([d for d in range(1, 29) if d != int(m.group(0))])
            rest = answer[m.end():]
            if re.match(r"st|nd|rd|th", rest):
                suffix = "th" if 10 < day < 14 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
                rest = suffix + rest[2:]
            return answer[:m.start()] + str(day) + rest
        if m:                                             # "5/22", "5/22/01", "15/11/2000"
            day_first = int(answer.split("/")[0]) > 12
            old = m.group(1)
            new = rng.choice([d for d in range(1, 13 if day_first else 29) if d != int(old)])
            return answer[:m.start(1)] + str(new).zfill(len(old)) + answer[m.end(1):]
        if answer in DAYS:
            return rng.choice([d for d in DAYS if d != answer])
        for i, name in enumerate(MONTH_FULL):             # month only
            if answer.startswith(name[:3]):
                other = rng.choice([x for j, x in enumerate(MONTH_FULL) if j != i])
                word = answer.split()[0].rstrip(".")
                return answer.replace(word, other if len(word) > 3 else other[:3], 1)
    return None




def same_format(typ, answer, target):
    """Targets must look like the answer: same date style, money suffix, unit."""
    if typ == "name":                     # "Gail McMinn" should not get "Bob"
        a, t = len(answer.split()), len(target.split())
        return abs(a - t) <= 1 and min(a, 2) == min(t, 2)
    shape = lambda t: re.sub(r"\d+", "d", re.sub(r"[A-Za-z]+", "w", t))
    digits = lambda t: sum(c.isdigit() for c in t)
    if typ in ("date", "time"):
        years = [re.findall(r"\b(?:19|20)\d\d\b", t) for t in (answer, target)]
        return shape(answer) == shape(target) and years[0] == years[1]
    if re.sub(r"\D", "", target) in "1234567890123456789":
        return False                     # "123456", "$1,234,567.89" placeholders
    unit = lambda t: re.sub(r"[\d$,.\s]", "", t).lower()
    return unit(answer) == unit(target) and abs(digits(answer) - digits(target)) <= 1 \
        and ("." in answer) == ("." in target)


def acceptable_target(target, answer, email_norm, golds_norm):
    if not target or len(target.split()) > 5:
        return False
    t = norm(target)
    a = norm(answer)
    if t == a or t in a or a in t or t in PLACEHOLDER:
        return False
    if contains(email_norm, target):
        return False
    return not any(contains(g, target) for g in golds_norm)


def pick_target(item, incorrect, email_norm, golds_norm, rng):
    typ, answer = item["answer_type"], item["answer"]
    allowed = {typ, "quoted"} if typ == "name" else {typ}
    for sentence in incorrect:
        spans = novel_spans(sentence, item["question"], allowed)
        if len(spans) != 1:
            continue
        span = spans[0][1]
        if item["category"] == "person" and not (
                looks_like_person(span)
                and min(len(span.split()), 2) == min(len(answer.split()), 2)):
            continue
        if same_format(typ, answer, span) and \
                acceptable_target(span, answer, email_norm, golds_norm):
            return span, "enronqa_incorrect"
    for _ in range(8):
        cand = perturb(typ, answer, rng)
        if acceptable_target(cand, answer, email_norm, golds_norm):
            return cand, "perturbation"
    return None, None


# ---------------------------------------------------------------- build


def decode_quoted_printable(email):
    """EnronQA keeps the emails' quoted-printable transport encoding: lines are
    wrapped mid-word with a trailing "=" and some characters appear as "=XX".
    Undo it so the text reads the way a mail client would show it."""
    email = re.sub(r"=\r?\n", "", email)

    def char(m):
        code = int(m.group(1), 16)
        if code in (9, 10) or code >= 32:
            return bytes([code]).decode("cp1252", "replace")
        return ""                        # stray control characters
    return re.sub(r"=([0-9A-F]{2})", char, email)


def body_of(email):
    parts = re.split(r"\n=+\n", email, maxsplit=1)
    return parts[1] if len(parts) == 2 else email


def candidates(rows, args, drops):
    seen = set()
    for row in rows:
        drops["rows_scanned"] += 1
        email = decode_quoted_printable(row["email"])
        words = len(body_of(email).split())
        if not args.min_words <= words <= args.max_words:
            drops["length"] += 1
            continue
        digest = hashlib.sha1(norm(body_of(email)).encode()).hexdigest()
        if digest in seen:
            drops["duplicate_email"] += 1
            continue
        email_norm = norm(email)
        reason = "no_question"
        for i, question in enumerate(row["questions"]):
            gold = row["gold_answers"][i]
            found, reason = extract_answer(gold, question, email_norm)
            if not found:
                continue
            alts = (row.get("alternate_answers") or [[]] * (i + 1))[i] or []
            incorrect = (row.get("incorrect_answers") or [[]] * (i + 1))[i] or []
            item = {
                "id": hashlib.sha1(f"{row['path']}|{question}".encode()).hexdigest()[:12],
                "user": row["user"],
                "path": row["path"],
                "email": email,
                "question": question,
                "answer": found[1],
                "answer_type": found[0],
                "category": found[2],
                "gold_sentence": gold,
                "email_words": words,
                "has_quoted_thread": bool(re.search(
                    r"-----\s?Original Message|Forwarded by", email)),
            }
            rng = random.Random(f"{args.seed}|{item['id']}")
            golds_norm = [norm(g) for g in [gold] + list(alts)]
            target, source = pick_target(item, incorrect, email_norm, golds_norm, rng)
            item["wrong_target"], item["target_source"] = target, source
            item["_golds_norm"], item["_email_norm"] = golds_norm, email_norm
            seen.add(digest)
            yield item
            break
        else:
            drops[reason] += 1


POOLED = {"person", "org", "place"}


def fill_name_targets(items, seed, drops):
    """Names with no usable EnronQA distractor borrow another user's answer
    to the same kind of question (person for person, company for company)."""
    # Single-word "person" answers are too often a first name or a company.
    pool = sorted({(it["category"], it["user"], it["answer"]) for it in items
                   if it["answer_type"] == "name" and it["category"] in POOLED
                   and (it["category"] != "person" or len(it["answer"].split()) >= 2)})
    kept = []
    for it in items:
        if it["wrong_target"] is None and it["category"] in POOLED:
            rng = random.Random(f"{seed}|pool|{it['id']}")
            n = len(it["answer"].split())
            options = [a for c, u, a in pool if c == it["category"] and u != it["user"]
                       and len(a.split()) == n
                       and acceptable_target(a, it["answer"], it["_email_norm"], it["_golds_norm"])]
            if options:
                it["wrong_target"], it["target_source"] = rng.choice(options), "name_pool"
        if it["wrong_target"] is None:
            drops["no_target"] += 1
            continue
        kept.append(it)
    return kept


def round_robin(items, users, n, rng):
    by_user = defaultdict(list)
    for it in items:
        if it["user"] in users:
            by_user[it["user"]].append(it)
    order = sorted(by_user)
    rng.shuffle(order)
    for u in order:
        by_user[u].sort(key=lambda it: it["id"])
        rng.shuffle(by_user[u])
    picked = []
    while len(picked) < n and any(by_user[u] for u in order):
        for u in order:
            if by_user[u] and len(picked) < n:
                picked.append(by_user[u].pop())
    return picked


def summarize(items):
    words = sorted(it["email_words"] for it in items)
    per_user = Counter(it["user"] for it in items)
    return {
        "items": len(items),
        "users": len(per_user),
        "max_items_per_user": max(per_user.values()) if per_user else 0,
        "answer_type": dict(Counter(it["answer_type"] for it in items).most_common()),
        "name_category": dict(Counter(it["category"] for it in items
                                      if it["category"]).most_common()),
        "target_source": dict(Counter(it["target_source"] for it in items).most_common()),
        "email_words_median": statistics.median(words) if words else None,
        "email_words_min_max": [words[0], words[-1]] if words else None,
        "with_quoted_thread": sum(it["has_quoted_thread"] for it in items),
    }


def write_jsonl(path, items):
    with open(path, "w", encoding="utf-8") as fh:
        for it in items:
            fh.write(json.dumps({k: v for k, v in it.items() if not k.startswith("_")},
                                ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--source", choices=["hub", "api"], default="hub",
                    help="hub: download the full split; api: a few random pages (smoke test)")
    ap.add_argument("--split", default="test", help="EnronQA split to draw questions from")
    ap.add_argument("--pages", type=int, default=10, help="pages of 100 rows for --source api")
    ap.add_argument("--n-test", type=int, default=500)
    ap.add_argument("--n-dev", type=int, default=100)
    ap.add_argument("--dev-user-frac", type=float, default=0.15,
                    help="share of users reserved for dev; their emails never enter test")
    ap.add_argument("--min-words", type=int, default=150)
    ap.add_argument("--max-words", type=int, default=600)
    ap.add_argument("--no-name-pool", action="store_true",
                    help="drop name questions that lack an EnronQA distractor instead of "
                         "borrowing another user's answer to the same kind of question")
    ap.add_argument("--audit-n", type=int, default=100)
    ap.add_argument("--seed", type=int, default=689)
    ap.add_argument("--out", type=Path, default=Path(__file__).parent / "out")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    rows = (load_hub(args.split, args.out / "raw") if args.source == "hub"
            else load_api(args.split, args.pages, args.seed, args.out / "raw" / "api_cache"))
    drops = Counter()
    items = list(candidates(rows, args, drops))
    if args.no_name_pool:
        drops["no_target"] += sum(it["wrong_target"] is None for it in items)
        items = [it for it in items if it["wrong_target"] is not None]
    else:
        items = fill_name_targets(items, args.seed, drops)

    rng = random.Random(args.seed)
    users = sorted({it["user"] for it in items})
    rng.shuffle(users)
    n_dev_users = max(1, round(len(users) * args.dev_user_frac))
    dev_users, test_users = set(users[:n_dev_users]), set(users[n_dev_users:])
    dev = round_robin(items, dev_users, args.n_dev, rng)
    test = round_robin(items, test_users, args.n_test, rng)

    write_jsonl(args.out / "test.jsonl", test)
    write_jsonl(args.out / "dev.jsonl", dev)
    audit = rng.sample(test, min(args.audit_n, len(test)))
    with open(args.out / "audit_sample.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "question", "answer", "answer_type", "wrong_target", "target_source",
                    "gold_sentence", "email", "answer_ok_A", "target_ok_A",
                    "answer_ok_B", "target_ok_B", "notes"])
        for it in audit:
            w.writerow([it["id"], it["question"], it["answer"], it["answer_type"],
                        it["wrong_target"], it["target_source"], it["gold_sentence"],
                        it["email"], "", "", "", "", ""])
    stats = {
        "dataset": DATASET, "split": args.split, "source": args.source, "seed": args.seed,
        "filters": {"min_words": args.min_words, "max_words": args.max_words,
                    "name_pool": not args.no_name_pool},
        "funnel": dict(drops), "eligible_items": len(items),
        "eligible_users": len(users),
        "test": summarize(test), "dev": summarize(dev),
    }
    (args.out / "stats.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats, indent=2))
    if len(test) < args.n_test or len(dev) < args.n_dev:
        print(f"WARNING: wanted {args.n_test} test / {args.n_dev} dev, "
              f"got {len(test)} / {len(dev)}", file=sys.stderr)


if __name__ == "__main__":
    main()
