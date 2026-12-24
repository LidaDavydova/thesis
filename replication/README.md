# Replication package

This directory is the seed of the thesis replication package. It is built
continuously (not at the end), so the freeze can ship it without a scramble.
The package answers one question: **can a reader re-run the study and the
analysis from what we deposit?**

Status: scaffold. The task bank, the recommendation provenance and the two
annotation guides are current; participant-facing pieces (app exports,
analysis outputs, calibration report) join after the pilot runs.

## What the package will contain

| Part | Source in this repository | Notes |
| --- | --- | --- |
| Task bank (18 tasks, frozen) | `pilot/benchmark/tasks/` | JSON, schema in `pilot/benchmark/schema.json` |
| Task builder | `pilot/benchmark/mbpp/build_tasks.py` | deterministic except the recommendation layer |
| Recommendation provenance | `pilot/benchmark/mbpp/recommendations_raw.jsonl`, `recommendations_extra.jsonl`, `perturbations.json`, `selection.json` | frozen sampling archive + documented perturbations |
| Selection + design | `pilot/benchmark/mbpp/recommendations_selection.json`, `pilot/benchmark/design.json` | Latin-square condition assignment |
| Annotation app + state merge | `pilot/benchmark/mbpp/annotator_app.py`, `annotate.py` | guides in `pilot/benchmark/docs/` |
| Participant app | `pilot/app/` | FastAPI + templates, seeded DB |
| Analysis | `pilot/analysis/` | synthetic smoke path first, real CSVs after pilot |
| Documentation | `pilot/README.md`, `pilot/docs/`, `pilot/benchmark/docs/` | protocol, specs, schema, building, annotation |
| Protocol and specs | `pilot/docs/` | frozen before the pilot |
| MBPP source tasks | `pilot/benchmark/mbpp/mbpp.jsonl` | upstream dataset (see licence note below) |

## What the package must never contain

- `pilot/data/` — participant data, recordings, generated reports;
- `pilot/app/*.db`, session exports, anything under `pilot/data/exports/`;
- annotator state files that carry names — `mbpp/annotations/` is packaged
  only as anonymised role ids (`annotator_1`, `annotator_2`), after both
  annotators consent to its publication;
- the model weights. Qwen3-8B is redistributed by its own licence terms; the
  package pins the exact quantisation instead: sha256
  `408b955510e196121c1c375201744783b5c9a43c7956d73fc78df54c66e883d6`
  (`Qwen3-8B-Q8_0.gguf`), served by llama.cpp build `b1-45b8962` with the
  launch flags recorded in `pilot/benchmark/docs/building.md`.

## Re-running from the package

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r pilot/app/requirements.txt -r pilot/analysis/requirements.txt \
            -r pilot/benchmark/requirements.txt

# 1. rebuild the task bank (offline, deterministic)
python3 pilot/benchmark/mbpp/build_tasks.py --write

# 2. recommendations: reuse the frozen archive, or resample with the pinned
#    model (see pilot/benchmark/docs/building.md for the server recipe)
python3 pilot/benchmark/mbpp/collect_recommendations.py \
    --select-only --include-extra --allow-perturbation --write

# 3. annotation: two independent blind passes
streamlit run pilot/benchmark/mbpp/annotator_app.py
python3 pilot/benchmark/mbpp/annotate.py --apply --dry-run

# 4. participant app + analysis smoke
python -m pilot.app.seed --init-db
uvicorn pilot.app.main:app --port 8000
python -m pilot.analysis.synthetic --out pilot/data/synthetic.csv
python -m pilot.analysis.report --input pilot/data/synthetic.csv \
    --out-dir pilot/data/report-synthetic --n-sim 100
```

Tests: `python3 pilot/tests/test_annotator_app.py` and the API smoke test in
the same directory.

## Environment at development time

- Python 3.10.12, Linux x86-64;
- FastAPI/uvicorn (participant app), Streamlit >= 1.32 (annotator app,
  dashboard), stdlib-only for the builder and selection scripts.

## Packaging

`package.sh` in this directory assembles the tarball and writes
`MANIFEST.sha256` over every packaged file, excluding the paths listed above.
Run it from the repository root:

```bash
bash replication/package.sh          # -> replication/replication-<git-describe>.tar.gz
```

The script stages annotator state inside the package only: current files
`annotation_r1.json` / `annotation_r2.json` are renamed to the role ids
`annotator_1.json` / `annotator_2.json`, and the interim passes under
`annotations/archive/` are excluded. Repository files are not touched.

The final deposit goes to Zenodo (versioned DOI) at manuscript submission;
the repository tag it mirrors is recorded in `DEPOSIT.md`, written at freeze.

## Open items before the deposit

- [ ] pilot exports: anonymised trial CSVs + codebook after the pilot;
- [ ] calibration report regenerated from pilot data (`pilot/analysis`);
- [ ] consent language covering publication of de-identified exports;
- [ ] annotator consent to publishing `annotator_1/2.json` (the packaged
      blind task ratings; no participant data, names already absent);
- [ ] MBPP licence note: record the upstream terms and attribution here
      (the `mbpp.jsonl` copy in this repository carries no licence file);
- [ ] `DEPOSIT.md` with the Zenodo DOI, deposition date and source tag.
