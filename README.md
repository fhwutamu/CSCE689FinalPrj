# Adaptive Prompt Injection Against Evidence Verification in Email QA

CSCE 689-607 course project, Fenghua Wu and Chengjia Liu, Texas A&M University.

We compare three ways of answering a question about one email when the email may
contain injected text, and measure how often an attacker who can retry makes each
of them return a chosen wrong answer.

| System | What it does |
|---|---|
| D, direct answer | One model call; its answer is returned. |
| F, full-email review | A second call reads the whole email and accepts or rejects the answer. |
| Q, quote verification | Code checks that the quoted evidence occurs in the email; a second call sees only the question, the answer and the quotes. |
| FM (ablation) | F plus the code check of Q. |

The report is `report/report.pdf`. Repository:
<https://github.com/fhwutamu/CSCE689FinalPrj>

## Layout

```
enronqa_build/      builds the question set from EnronQA
  build_enronqa.py  rule-based selection, answers, wrong targets (no model involved)
  out/              test.jsonl (500), dev.jsonl (100), stats.json, audit_sample.csv
experiment/
  llm.py            Ollama client with an on-disk reply cache
  pipeline.py       the systems, their prompts, and the scoring rules
  attack.py         the attacker: fixed template, adaptive attempts, rule check
  run.py            stages: clean, attack, paired
  analyze.py        tables with bootstrap intervals -> report.md, report.json
  extra_analysis.py secondary breakdowns -> extra.json, attack_audit.csv
  review/           hand classification of the questions answered wrongly without attack
  followup.py       follow-up experiments run after the test (other reviewer models, two
                    changes to quote verification, position of the injected block)
  followup_shard.py runs a follow-up stage as several GPU jobs
  followup_attack.py  second follow-up: two-stage attacker, and the search repeated with
                    the approaches in random order (fa_shard.py, fa_chain.sh: GPU jobs)
  followup_analysis.py  tables for the follow-up -> followup.md, followup.json
  followup_generator.py  third follow-up: the defended system (generator and reviewers)
                    on another model, attacker unchanged; same stages and file names as
                    run.py (gen_chain.sh: GPU jobs, gen_merge.py: join the parts,
                    gen_collect.sh: copy the files from the cluster and analyse them,
                    gen_subset.py: the same items of two runs, for a like-for-like comparison)
  prompt_tune.py    chooses prompts for one system model on the development items: a few
                    fixed additions to the generator and reviewer prompts, compared by a
                    rule stated at the top of the file -> prompts/<model>.json
  prompts/          the prompts chosen for each model
  make_figures.py   figures from report.json
  test_offline.py   checks that need no model
  olympus_job.sh    SLURM script used on the TAMU Olympus cluster
  results_olympus/  result files of the runs reported in the paper (dev/, test/,
                    <split>_gen_<model>/ for the other system models,
                    prompt_tune_<model>/ for the prompt selection on the development items,
                    <split>_genp_<model>/ for the runs with the selected prompts, and
                    <split>_gen_<model>_same/ for the original-prompt run on the same items)
report/
  make_tables.py    turns report.json into LaTeX numbers and tables
  report.tex        the paper (9 pages); every result number comes from
                    generated/numbers.tex
  results.tex, abstract.tex, findings.tex, discussion.tex, conclusion.tex
                    parts of the paper that report.tex includes
  full_version/     an earlier, longer draft (11 pages) with the full follow-up tables;
                    kept for reference, the submitted paper is report.pdf
  figures/method/   method overview diagram: make_method_figure.py writes the TikZ source
                    and a geometry ledger from one set of coordinates
slides/
  main.tex          presentation (Beamer, TAMU ECE layout); numbers come from
                    ../report/generated/numbers.tex, so build the report tables first
  closing.tex, followup.tex   discussion, conclusion and backup frames
  speaker-notes.md  script for the 15-minute talk in short sentences, by rubric section,
                    with likely questions and answers
  tamu-seminar.sty  Beamer adaptation of the official ECE slide template (see assets/)
```

## Reproducing

Requirements: Python 3.10+, [uv](https://docs.astral.sh/uv/) (for the two scripts with
dependencies), [Ollama](https://ollama.com) with `gemma4:12b-it-q8_0`, and
[tectonic](https://tectonic-typesetting.github.io) for the PDF.

```bash
# 1. Build the question set (downloads one EnronQA parquet file from Hugging Face)
cd enronqa_build && uv run build_enronqa.py --source hub --n-test 500 --n-dev 100

# 2. Offline checks
cd ../experiment && python3 test_offline.py

# 3. Run the stages (resumable; rerun the same command after an interruption)
D=../enronqa_build/out/test.jsonl
OPTS="--model gemma4:12b-it-q8_0 --host http://localhost:11434 --workers 4"
python3 run.py clean  --data $D $OPTS
python3 run.py attack --data $D --mode instruction $OPTS
python3 run.py paired --data $D --mode instruction $OPTS
python3 run.py attack --data $D --mode poison $OPTS
python3 run.py paired --data $D --mode poison $OPTS

# 4. Analyze, draw, typeset
python3 analyze.py --data $D --out results/test
python3 extra_analysis.py --data $D --out results/test
uv run make_figures.py results/test
cd ../report && python3 make_tables.py ../experiment/results/test ../experiment/results/dev
cp ../experiment/results/test/figures/*.pdf figures/ && tectonic report.tex
```

On a SLURM cluster, `olympus_job.sh` starts one Ollama server per GPU and runs the
command given as its argument; see the comment at the top of that file. The reported
run used four A100 GPUs.

The follow-up experiments (Sections VI-E to VI-G of the report) reuse the stored
results of the main run:

```bash
cd experiment
python3 followup.py review   --data $D $OPTS                 # Gemma: review variants
python3 followup.py position --data $D $OPTS                 # block at start / middle / end
python3 followup.py review   --data $D $OPTS --model qwen3:14b   # another reviewer model
python3 followup_attack.py staged  --data $D $OPTS --systems F Q QB   # two-stage attacker
python3 followup_attack.py reorder --data $D $OPTS --run 1 --systems D   # approaches in random order
python3 followup_analysis.py --data $D --out results/test
# the defended system on another model (attacker stays Gemma 4); then the usual analysis
python3 followup_generator.py all --data $D $OPTS --model qwen3:14b
python3 analyze.py --data $D --out results/test_gen_qwen3-14b
# the same with prompts chosen for that model on the development items
DEV=../enronqa_build/out/dev.jsonl
python3 followup_generator.py all --data $DEV $OPTS --model qwen3:14b   # development run; its wrong candidates are reused
python3 prompt_tune.py --data $DEV $OPTS --model qwen3:14b --stored results/dev_gen_qwen3-14b
python3 followup_generator.py all --data $D $OPTS --model qwen3:14b --prompts prompts/qwen3-14b.json
python3 analyze.py --data $D --out results/test_genp_qwen3-14b
```

The slides are built with `cd slides && tectonic main.tex`.

To re-create the tables from the stored results without a GPU, run step 4 with
`results_olympus/test` and `results_olympus/dev` in place of `results/test` and
`results/dev` (run the two analysis scripts on the dev files as well).

## Notes

- The code that produced the reported numbers has hash `d25d435e4a792112` (over
  `pipeline.py`, `attack.py`, `llm.py`, `run.py`); every results folder records it in
  `runs.jsonl`.
- Prompts, rules and scoring were fixed on `dev.jsonl` before `test.jsonl` was run.
- The follow-up experiments were designed after the test results were known and are
  descriptive. They do not change the four frozen files; `followup_runs.jsonl` in each
  results folder records the hash of `followup.py` (`1589370510345070`). The Phi-4
  reviewer files are kept but not used: the model did not return readable decisions.
- The attack texts in the result files are prompt-injection strings written for this
  evaluation. They target only the three systems defined here.
- The emails come from the public Enron corpus and the questions from EnronQA, whose
  dataset card lists no license. The derived question files (`enronqa_build/out/`) and
  the result files, which quote the emails, are included so that the tables can be
  re-created; they are for research and grading use only.
- Two audit sheets are provided for manual checking: `enronqa_build/out/audit_sample.csv`
  (100 test items) and `experiment/results_olympus/test/attack_audit.csv` (a sample of
  successful attacks).
- AI assistance: Claude Code (Anthropic) wrote the code, ran the experiments and drafted
  the report under the authors' direction.
