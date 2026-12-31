# ProvHunter

![ProvHunter, with its mascot Khoji](docs/banner.svg)

[![CI](https://github.com/Mamoonalatif/provhunter/actions/workflows/ci.yml/badge.svg)](https://github.com/Mamoonalatif/provhunter/actions/workflows/ci.yml)

Intrusion detection on system provenance graphs (processes, files, network connections), with a calibrated
alarm threshold and a report that cites exact events. **All results are on synthetic logs.**

**Headline: the graph neural network does not beat simply counting rare events.**

## Screenshots

![Incident report with an attack graph](docs/report.png)

The HTML report from `provhunter detect` on synthetic logs from `provhunter demo`. Each line cites an event.

## Problem

An intrusion is a chain of ordinary-looking actions. Detectors must find it without attack examples to learn
from, and without flooding analysts with false alarms.

## Architecture

```mermaid
flowchart LR
  L[JSONL event log] --> G[One graph per host per day]
  G --> A[Masked graph autoencoder] --> S[Node score = loss x rarity]
  G --> R[Temporal rarity of actor-action-object] --> S
  B[Benign calibration days] --> T[Conformal threshold]
  S --> T --> P[Prize-collecting Steiner heuristic] --> H[HTML report citing event ids]
```

## Method

- **Model**: one relation-aware message-passing layer that guesses what an entity is (its name class) from its
  neighbours only. A poor guess means the behaviour does not fit.
- **Rarity**: negative log of how often (actor class, action, object class) occurred in training, with older
  events counting less.
- **Threshold**: split conformal on benign days, aiming at 1% of benign nodes raising an alarm. This assumes
  new benign nodes behave like calibration nodes.
- **Attack path**: a greedy heuristic for the prize-collecting Steiner tree (not an exact solver).
- **Report**: every event id cited is from the log; an optional local-model summary is dropped if it cites
  one that does not exist.

## Run it

Install the CPU build of PyTorch first if you do not have it.

```powershell
pip install -e ".[dev]"
pytest
provhunter demo
provhunter detect --train data/train.jsonl --calibrate data/calibrate.jsonl --log data/test.jsonl
provhunter eval
```

## Results

Reproduce with `provhunter eval` ([results/results.md](results/results.md)): 10 seeds, 4 hosts, 10 training,
4 calibration, 10 test and 6 drift days. Benign activity includes look-alikes (software installs through
`curl`, admins reading `/etc/shadow`, `ssh` with a private key).

| method | test AUPRC | test recall | test false alarms | drift false alarms |
|---|---|---|---|---|
| **baseline: rarity count** | **0.843 ± 0.028** | 1.00 | 1.2% | 29.4% |
| baseline: isolation forest | 0.311 ± 0.028 | 0.19 | 0.0% | 0.8% |
| graph autoencoder | 0.748 ± 0.031 | 0.70 | 0.5% | 14.0% |
| ProvHunter (autoencoder × rarity) | 0.785 ± 0.031 | 0.76 | 0.6% | 14.4% |

- **Rarity counting beats the graph model** on ranking and recall. Adding rarity helps the model but does not
  close the gap.
- **The false-alarm guarantee breaks under drift.** When new benign software appears, alarms reach 14–29%
  against a 1% target. Conformal calibration cannot help once the data is no longer exchangeable.
- **Time decay makes no difference** here: it shifts rarity values slightly but changes no outcome.
- With the payload disguised as `firefox`, the ranking is the same (rarity 0.846, ProvHunter 0.756), because
  its path and behaviour are still unusual.
- **Attack paths**: the Steiner heuristic returns about 8.8 nodes at 0.85 precision and 0.88 recall, against
  11.3 nodes at 0.75 precision and 1.00 recall for "flagged nodes and their neighbours". It trades recall for
  a tighter story.

## Limitations

- Synthetic data from one generator with one attack storyline. It is far simpler than real audit logs, which
  is probably why counting works so well.
- No public dataset has been evaluated. The loader reads the JSONL schema in `events.py`; a converter for
  DARPA Transparent Computing data is not written.
- Node labels are the generator's own, and conformal nodes within a day are not independent.
- Daily graphs: an attack spread over several days is split.
- A patient attacker who repeats an action during training makes it look normal.
- The `--ollama` summary has not been run with a real model here.

## Prior work

Not new methods. T. Bilot et al., *Sometimes Simpler is Better*, USENIX Security 2025
([paper](https://www.usenix.org/conference/usenixsecurity25/presentation/bilot)), found that simple models
rival complex provenance detectors and that results vary with the seed; their framework
[PIDSMaker](https://github.com/ubc-provenance/PIDSMaker) is the right place to evaluate on real data.
Kairos ([arXiv 2308.05034](https://arxiv.org/abs/2308.05034)) and ThreaTrace
([arXiv 2111.04333](https://arxiv.org/abs/2111.04333)) are graph-learning detectors of this kind.

## Licence

MIT.
