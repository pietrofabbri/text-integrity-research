# Research Registry

## Purpose

The Research Registry records scientific and technical sources relevant
to the project.

It is not itself a requirements document.

Research findings must not automatically become normative requirements.

---

# Source Categories

- WATERMARKING
- PROVENANCE
- AI-DETECTION
- ADVERSARIAL-ROBUSTNESS
- TEXT-TRANSFORMATION
- SEMANTIC-PRESERVATION
- MULTILINGUAL
- EVALUATION
- SECURITY
- REPRODUCIBILITY
- OTHER

---

# Evidence Status

- UNREVIEWED
- REVIEWED
- RELEVANT
- PARTIALLY_RELEVANT
- SUPERSEDED
- REJECTED
- INCONCLUSIVE

---

# Source Template

## R-XXXX — Title

### Citation

Full bibliographic citation.

### Source

Canonical source.

### Publication Date

YYYY-MM-DD

### Category

CATEGORY

### Languages

Relevant languages, if applicable.

### Claims Relevant to Project

Short factual summary.

### Methodology

Summary of methodology.

### Limitations

Known limitations.

### Relevance

Why this matters.

### Potential Project Impact

Possible affected areas.

### Reproducibility

Available / Partial / Unknown.

### Status

UNREVIEWED

---

# Initial Sources

## R-0001 — A Watermark for Large Language Models

### Citation

Kirchenbauer et al.

### Source

arXiv:2301.10226

### Category

WATERMARKING

### Claims Relevant to Project

The work describes a statistical watermarking mechanism for
language-model-generated text and a statistical detection procedure.

### Relevance

This is a foundational reference for understanding:

- statistical watermark construction;
- detection assumptions;
- statistical significance;
- entropy-related considerations;
- robustness questions.

### Limitations

The mechanism represents one watermarking family and must not be
treated as representative of every current or future watermarking
approach.

### Status

REVIEWED

---

## R-0002 — GLTR: Statistical Detection and Visualization of Generated Text

### Citation

Gehrmann, Strobelt, Rush, "GLTR: Statistical Detection and Visualization of
Generated Text," ACL 2019 (System Demonstrations).

### Source

arXiv:1906.04043 / ACL Anthology P19-3019

### Publication Date

2019-06-01 (approximate, per arXiv submission)

### Category

AI-DETECTION

### Claims Relevant to Project

Describes a zero-shot statistical method that visualizes token-rank under a
reference language model; an early example of the perplexity/likelihood
detection family.

### Methodology

Colors each token by how predictable it was under a reference LM; no
classifier training on labeled human/AI text.

### Limitations

Predates modern instruction-tuned LLMs; a visualization/research tool, not
a calibrated production classifier.

### Relevance

Establishes the statistical/zero-shot detection family referenced in R04 §3.

### Potential Project Impact

Research, Scientific Specification (detection-family taxonomy)

### Reproducibility

Available (open research tool)

### Status

REVIEWED

---

## R-0003 — DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature

### Citation

Mitchell, Lee, Khazatsky, Manning, Finn, "DetectGPT," ICML 2023.

### Source

arXiv:2301.11305

### Publication Date

2023-01-01 (approximate)

### Category

AI-DETECTION

### Claims Relevant to Project

Zero-shot method using "probability curvature": perturbs a passage with a
mask-filling model and tests whether the original sits at a local
probability maximum relative to perturbations.

### Methodology

Requires many perturbation queries against a scoring model per evaluated
text; no training on labeled AI/human text.

### Limitations

Computationally expensive (many model queries per decision); accuracy under
paraphrasing attack is separately documented as poor (see R-0021).

### Relevance

Foundational zero-shot detection method; baseline for later work
(Fast-DetectGPT, Binoculars).

### Potential Project Impact

Research, Scientific Specification, Validation (candidate detector for
evaluation-profile composition)

### Reproducibility

Available (open source, code linked from paper)

### Status

REVIEWED

---

## R-0004 — Fast-DetectGPT: Efficient Zero-Shot Detection via Conditional Probability Curvature

### Citation

Bao, Zhao, Teng, Yang, Zhang, "Fast-DetectGPT," ICLR 2024.

### Source

arXiv:2310.05130

### Category

AI-DETECTION

### Claims Relevant to Project

Replaces DetectGPT's expensive perturbation step with sampled conditional
probability curvature.

### Methodology

Zero-shot; no training on labeled AI/human text.

### Limitations

Speed/accuracy improvement figures (~75% relative accuracy gain, ~340x
speedup) are author-reported in the paper's own benchmark and were not
independently corroborated during this research pass — treat as
UNVERIFIED CLAIM pending independent replication.

### Relevance

Practical zero-shot alternative to DetectGPT; relevant if the project needs
a compute-cheap offline-compatible detector (per DEC-001, offline-core
requirement).

### Potential Project Impact

Research, Architecture (offline detector candidate)

### Reproducibility

Available (open source)

### Status

PARTIALLY_RELEVANT — methodology reviewed, quantitative claims unverified

---

## R-0005 — Spotting LLMs With Binoculars: Zero-Shot Detection of Machine-Generated Text

### Citation

Hans, Schwarzschild, Cherepanova, et al., "Binoculars," ICML 2024.

### Source

arXiv:2401.12070

### Category

AI-DETECTION

### Claims Relevant to Project

Zero-shot detector comparing perplexity of text under two related pretrained
LLMs ("observer"/"performer"); claims generalization to generator models
never seen during design.

### Methodology

No training on generator-specific labeled data; requires only two
off-the-shelf pretrained LLMs at detection time.

### Limitations

The reported figure (detects >90% of LLM samples at 0.01% false-positive
rate) is the authors' own benchmark result — not independently replicated
in every setting found during this research pass. Treat as
AUTHOR-REPORTED, not independently verified.

### Relevance

Strong zero-shot candidate; offline-compatible (no API dependency on the
generating model).

### Potential Project Impact

Research, Architecture, Validation

### Reproducibility

Available (open source)

### Status

PARTIALLY_RELEVANT — methodology reviewed, headline accuracy figure
unverified

---

## R-0006 — OpenAI RoBERTa GPT-2 Output Detector

### Citation

OpenAI, "GPT-2: 1.5B release" (Nov 2019); model cards for
roberta-base-openai-detector / roberta-large-openai-detector.

### Source

https://openai.com/index/gpt-2-1-5b-release/ ;
https://huggingface.co/openai-community/roberta-base-openai-detector

### Publication Date

2019-11-01

### Category

AI-DETECTION

### Claims Relevant to Project

A fine-tuned RoBERTa classifier trained specifically to discriminate GPT-2
outputs from human text.

### Limitations

Specific to GPT-2-era text; not designed for, and not expected to
generalize to, modern instruction-tuned LLM output. Documents the
"detector obsolescence as generation models change" risk already tracked
in KB-001.

### Relevance

Historical baseline; illustrates that classifier-based detectors are
generator-specific and require re-training/re-validation as models change.

### Potential Project Impact

Research, Scientific Specification (§29 Effectiveness Profiles must be
generator-version-scoped)

### Reproducibility

Available (open source)

### Status

REVIEWED

---

## R-0007 — OpenAI's 2023 AI Text Classifier (Launched and Withdrawn)

### Citation

OpenAI, "New AI classifier for indicating AI-written text" (Jan 2023);
TechCrunch, "OpenAI scuttles AI-written text detector over 'low rate of
accuracy'" (Jul 25, 2023).

### Source

https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/ ;
https://techcrunch.com/2023/07/25/openai-scuttles-ai-written-text-detector-over-low-rate-of-accuracy/

### Publication Date

2023-01-01 (launch); 2023-07-25 (withdrawal)

### Category

AI-DETECTION

### Claims Relevant to Project

OpenAI publicly launched, then approximately six months later withdrew, its
own general-purpose AI-text classifier, citing "low rate of accuracy."

### Limitations

None beyond the fact itself — this is a direct, low-ambiguity primary/news
source pairing.

### Relevance

The single cleanest documented case of a detector vendor judging its own
tool inadequate; directly supports DEC-007 (effectiveness must be
versioned) and the project's general skepticism toward treating any one
detector as ground truth (SPECIFICATION-MAP.md §17).

### Potential Project Impact

Scientific Specification §17 (AI-Detection-Related Requirements),
Certification (do not imply permanent validity of a detector-based gate)

### Reproducibility

N/A (historical/news event, not an experiment)

### Status

REVIEWED

---

## R-0008 — RADAR: Robust AI-Text Detection via Adversarial Learning

### Citation

Hu, Chen, Ho, "RADAR," NeurIPS 2023.

### Source

arXiv:2307.03838

### Category

AI-DETECTION

### Claims Relevant to Project

Trains a detector adversarially against a co-trained paraphraser
specifically to improve robustness to paraphrasing attacks.

### Methodology

Adversarial (GAN-like) co-training of detector and paraphraser; evaluated
against 8 LLMs across 4 datasets per the paper.

### Limitations

Author-reported superiority claims not independently re-verified in this
pass.

### Relevance

Directly relevant to the project's transformation/detection interaction
(R06) since it is a detector explicitly designed around the
paraphrase-evasion failure mode documented in R-0021.

### Potential Project Impact

Research, Validation (candidate for paraphrase-robustness evaluation
profile)

### Reproducibility

Available (open source, IBM)

### Status

REVIEWED

---

## R-0009 — GPTZero: Robust Detection of LLM-Generated Texts (Technical Report)

### Citation

Adam, Cui, Thomas, et al., "GPTZero: Robust Detection of LLM-Generated
Texts," 2026.

### Source

arXiv:2602.13042 ; vendor methodology pages at gptzero.me

### Category

AI-DETECTION

### Claims Relevant to Project

Describes GPTZero (a widely used commercial detector) as using a
"hierarchical, multi-task architecture"; historically marketed around
perplexity/burstiness signals.

### Limitations

Vendor-authored technical report; claims of state-of-the-art accuracy and
paraphrase robustness are not independently corroborated. Specific
accuracy numbers could not be extracted from the abstract during this
research pass.

### Relevance

Represents the commercial/product detector family; relevant for any
comparison against open research methods.

### Potential Project Impact

Research (detector portfolio), Validation

### Reproducibility

Unknown (closed/commercial system)

### Status

PARTIALLY_RELEVANT — vendor source, unverified accuracy claims

---

## R-0010 — Pangram AI-Generated Text Classifier (Technical Reports)

### Citation

Emi & Spero, "Technical Report on the Pangram AI-Generated Text
Classifier," arXiv:2402.14873 (2024); Glickenhaus, Thai, Russell, et al.,
"Pangram 4 Technical Report," arXiv:2607.27183 (2026).

### Source

arXiv:2402.14873 ; arXiv:2607.27183

### Category

AI-DETECTION

### Claims Relevant to Project

Transformer classifier trained with "hard negative mining with synthetic
mirrors"; claims very low false-positive/false-negative rates (Pangram 4:
self-reported AUROC 0.9916, FPR 0.0041%, FNR 0.3396%) and claims no bias
against non-native English speakers.

### Limitations

**Conflict of interest: the authors are Pangram's founders.** All
comparative-superiority and bias-absence claims are vendor-authored and
were not independently verified in this research pass. Do not cite the
specific accuracy figures as established fact without independent
corroboration.

### Relevance

Represents the commercial detector family; the "no bias" claim is directly
relevant to, and should be checked against, the independent bias findings
in R-0023 and R-0025 before being relied upon.

### Potential Project Impact

Research (detector portfolio) — flag for OPEN-QUESTIONS if used in any
validation profile

### Reproducibility

Unknown (closed/commercial system; underlying claims not independently
reproducible from the paper alone)

### Status

PARTIALLY_RELEVANT — vendor-authored, conflict of interest noted

---

## R-0011 — DAMAGE: Detecting Adversarially Modified AI Generated Text

### Citation

Masrour, Emi, Spero, "DAMAGE," arXiv:2501.03437.

### Source

arXiv:2501.03437

### Category

ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Evaluates 19 distinct "AI humanizer" tools and finds many existing
detectors fail against their output; proposes a detector trained with
augmented data to generalize across humanizers.

### Limitations

Same Pangram-team conflict of interest as R-0010 — the proposed detector is
benchmarked as the winner by its own authors.

### Relevance

Documents a concrete, real evasion-tooling ecosystem ("AI humanizers") that
the project's robustness requirements (SPECIFICATION-MAP.md §23) must
account for.

### Potential Project Impact

Research, Scientific Specification §23 (Robustness Specification)

### Reproducibility

Partial (methodology described; humanizer tools are third-party commercial
products)

### Status

PARTIALLY_RELEVANT — conflict of interest noted; existence of humanizer
evasion risk is the load-bearing claim, not the specific comparative
numbers

### Update (2026-12-24, publication check)

Publisher record verified: "DAMAGE: Detecting Adversarially Modified AI
Generated Text," Proceedings of the 1st Workshop on GenAI Content Detection
(GenAIDetect), January 2025, https://aclanthology.org/2025.genaidetect-1.9/.

---

## R-0012 — Testing of Detection Tools for AI-Generated Text (Independent Multi-Tool Study)

### Citation

Weber-Wulff, Anohina-Naumeca, Bjelobaba, Foltýnek, Guerrero-Dib, Popoola,
Šigut, Waddington, "Testing of detection tools for AI-generated text,"
International Journal for Educational Integrity, 2023.

### Source

https://link.springer.com/article/10.1007/s40979-023-00146-z ;
arXiv:2306.15666

### Publication Date

2023-01-01 (approximate)

### Category

AI-DETECTION

### Claims Relevant to Project

Independent (non-vendor) test of 14 free + 2 commercial tools: all scored
below 80% accuracy overall, only 5 exceeded 70%; ~20% of AI-generated text
misclassified as human, rising to ~50% after obfuscation; machine-translated
human text triggered false positives in multiple tools; false-positive
risk ranged 0%–50% by tool. Authors concluded tools are "neither accurate
nor reliable" for high-stakes use.

### Methodology

Independent academic evaluation, not vendor-sponsored.

### Limitations

2023-era tools and models; results will not directly transfer to current
detector versions or current-generation LLMs (temporal validity — see
RESEARCH-MAP.md §26 "Research Freshness").

### Relevance

The strongest non-vendor corroboration found for the project's core
skepticism toward single-detector ground truth
(SPECIFICATION-MAP.md §17–18); directly supports DEC-002/DEC-007.

### Potential Project Impact

Scientific Specification §17-18, Certification (do not gate on a single
commercial detector)

### Reproducibility

Partial (methodology described; commercial tools are black-box)

### Status

REVIEWED

---

## R-0013 — Robust Distortion-free Watermarks for Language Models

### Citation

Kuditipudi, Thickstun, Hashimoto, Liang, arXiv:2307.15593.

### Source

arXiv:2307.15593

### Category

WATERMARKING

### Claims Relevant to Project

An alternative watermarking scheme designed so the watermark does not
change the model's output distribution, using a secret pseudorandom
sequence and Levenshtein-distance-based detection for edit robustness.

### Relevance

A second watermarking family distinct from R-0001 (Kirchenbauer);
important for the project's own rule (SPECIFICATION-MAP.md §16) that a
future watermark must not be assumed covered merely by belonging to the
same broad category as a previously studied mechanism.

### Potential Project Impact

Research (watermark taxonomy), Scientific Specification §16

### Reproducibility

Available (open source)

### Status

REVIEWED

---

## R-0014 — Scalable Watermarking for Identifying Large Language Model Outputs (SynthID)

### Citation

Dathathri, See, Ghaisas, Huang, McAdam, Welbl, Bachani, Kaskasoli, et al.,
Nature, 2024.

### Source

https://www.nature.com/articles/s41586-024-08025-4

### Publication Date

2024-01-01 (approximate)

### Category

WATERMARKING

### Claims Relevant to Project

Describes SynthID, a production-deployed text watermark (shipped in
Google's Gemini) using tournament sampling; open-sourced October 2024.

### Limitations

Cooperative-generator watermarking only works if the generating model
embeds the signal — it provides no information about text from
non-cooperating models. This is a structural limitation, not a
performance limitation.

### Relevance

The clearest real-world, production-scale example of watermarking's core
scope limitation; directly informs SPECIFICATION-MAP.md §16 (watermark
requirements must be derived from validated evidence, not assumed to
generalize).

### Potential Project Impact

Scientific Specification §16, Architecture (watermark-detection module
scope boundary)

### Reproducibility

Available (open-sourced by Google DeepMind)

### Status

REVIEWED

---

## R-0015 — Watermark Stealing in Large Language Models

### Citation

Jovanović, Staab, Vechev, ICML 2024.

### Source

arXiv:2402.19361

### Category

ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Shows an attacker can approximate a deployed watermark's rules from API
queries alone, then either scrub the watermark from AI text or spoof it
onto human text.

### Relevance

Demonstrates that watermark-based detection carries a false-accusation
risk (spoofing onto human text), not only an evasion risk — directly
relevant to the project's fidelity/fairness concerns
(S04-fidelity-requirements.md) and to security boundary definitions
(06-security).

### Potential Project Impact

Scientific Specification, Security (06-security), Research

### Reproducibility

Available (open source, project site + code)

### Status

REVIEWED

---

## R-0016 — HC3: How Close is ChatGPT to Human Experts?

### Citation

Guo et al., arXiv:2301.07597; follow-up "HC3 Plus," arXiv:2309.02731.

### Source

arXiv:2301.07597 ; arXiv:2309.02731 ;
github.com/Hello-SimpleAI/chatgpt-comparison-detection

### Category

AI-DETECTION

### Claims Relevant to Project

A parallel human-vs-ChatGPT answer corpus (open-domain QA, finance,
medicine, law, psychology) used both to study human/AI differences and to
train/evaluate detectors.

### Relevance

A named, citable benchmark dataset for the project's benchmark registry
(R08 / DATA-MAP.md).

### Update (2026-08-24, R08 literature pass)

License confirmed via the HF dataset card (`Hello-SimpleAI/HC3`):
**CC-BY-SA-4.0, with an explicit inheritance clause** — "if the source
datasets used in this corpus has a specific license which is stricter
than CC-BY-SA, our products follow the same," meaning actual
redistribution terms are source-corpus-dependent (Reddit ELI5, medical/
finance QA, Wikipedia), not a flat guarantee. Storage size confirmed:
147MB, 48,644 rows. See R08 §69.1 and Q-007.

### Potential Project Impact

Research, Data (07-data), Validation

### Reproducibility

Available (public dataset)

### Status

REVIEWED

---

## R-0017 — TURINGBENCH: A Benchmark Environment for Turing Test in the Age of Neural Text Generation

### Citation

Uchendu, Ma, Le, Zhang, Lee, EMNLP Findings 2021.

### Source

arXiv:2109.13296

### Category

AI-DETECTION

### Claims Relevant to Project

Pairs human text with outputs from ~19 pre-ChatGPT generation models across
two tasks: binary Turing Test and multi-class Authorship Attribution
(which model generated it).

### Limitations

Pre-dates current-generation instruction-tuned LLMs; primarily useful as a
historical/methodological reference, not for evaluating current detectors.

### Relevance

Establishes the "authorship attribution" (which model, not just
human-vs-AI) task framing, relevant to future capability design.

### Potential Project Impact

Research, Data

### Reproducibility

Available (public dataset)

### Status

PARTIALLY_RELEVANT — methodology relevant, dataset temporally dated

---

## R-0018 — MGTBench: Benchmarking Machine-Generated Text Detection

### Citation

He, Shen, Zhang, Backes, Zhang, ACM CCS 2024.

### Source

arXiv:2303.14822

### Category

AI-DETECTION

### Claims Relevant to Project

A benchmarking framework comparing both metric-based zero-shot methods and
trained classifiers under a common evaluation protocol.

### Relevance

A candidate methodological template for the project's own evaluation
framework (R07 / S03-experimental-model.md).

### Potential Project Impact

Research, Validation

### Reproducibility

Available (open source)

### Status

REVIEWED

---

## R-0019 — M4: Multi-generator, Multi-domain, and Multi-lingual Black-Box Machine-Generated Text Detection

### Citation

Wang, Mansurov, Ivanov, et al., EACL 2024.

### Source

arXiv:2305.14902

### Category

MULTILINGUAL

### Claims Relevant to Project

A benchmark explicitly covering multiple generator models, multiple
domains, and multiple languages for black-box detection.

### Limitations

Exact language list/count was not extracted during this research pass —
a follow-up read of the paper body is needed before citing specific
language coverage as fact.

### Relevance

Directly relevant to the project's 13-language multilingual requirement
(SPECIFICATION-MAP.md §20); one of the few multilingual-by-design
detection benchmarks found.

### Potential Project Impact

Research (R05 multilingual), Data, Validation

### Reproducibility

Available (public dataset, per paper)

### Status

PARTIALLY_RELEVANT — relevance confirmed, coverage details need
verification

---

## R-0020 — RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors

### Citation

Dugan, Hwang, Trhlik, Zhu, Ludan, Xu, Ippolito, Callison-Burch, ACL 2024.

### Source

arXiv:2405.07940

### Category

AI-DETECTION

### Claims Relevant to Project

A large-scale benchmark built specifically to stress-test detector
robustness: adversarial/obfuscated variants, multiple domains, multiple
decoding strategies, multiple generator models.

### Relevance

The most directly relevant existing benchmark for the project's own
robustness specification work (SPECIFICATION-MAP.md §23); a strong
candidate to adopt rather than building an equivalent from scratch.

### Update (2026-08-24, R08 literature pass)

License confirmed: **MIT** (GitHub repo `liamdugan/raid` and HF dataset
card agree). Storage: **16.7 GB** on the HF hub; paper states 6,287,820
texts including adversarial attacks. The only stated content-filtering
step is a post-2023 date filter for arXiv abstracts (to avoid
pretraining-memorized text) — **no formal deduplication methodology
(MinHash/LSH or otherwise) is described**. The `raid-bench` pip package
has frequent version releases (v0.0.2–v0.2.0), but these are software/
tooling releases (dependency bumps, metric additions), not dataset
content refreshes — do not conflate the two. The paper's own Limitations
section states an *intent* to release updated versions as generators
age, but no evidence was found that a new-generator dataset refresh has
actually shipped. See R08 §69.1-69.3.

### Potential Project Impact

Research, Data, Validation, Development (candidate to adopt as an
evaluation-profile component)

### Reproducibility

Available (public benchmark)

### Status

REVIEWED

---

## R-0021 — BLUFF: Benchmarking the Detection of False and Synthetic Content Across 58 Low-Resource Languages

### Citation

Lucas, Murtagh-White, Uchendu, Al-Lawati, Yamashita, Macko, Srba, Moro,
Lee, arXiv:2603.00634 (2026); accepted KDD 2026 Datasets and Benchmarks
Track.

### Source

arXiv:2603.00634

### Category

MULTILINGUAL

### Claims Relevant to Project

A large, low-resource-language-focused benchmark (~78-79 languages
across sources, ~20 high-resource / 58-59 low-resource — exact counts
disagree between sources); reports substantial cross-lingual performance
degradation from high- to low-resource languages.

### Limitations

**Specific quantitative figures (cross-lingual macro-F1 gap of ~9.9
points, multiclass degradation up to ~25.3 F1 points, exact language
counts) are drawn from the paper's abstract and secondary summaries only —
the full paper text could not be extracted during this research pass.
Treat these numbers as PROVISIONAL pending direct verification against the
paper's tables.** See KB item on primary-source verification.

### Relevance

The most directly relevant, most recent evidence found for the project's
own multilingual capability-state framework (SPECIFICATION-MAP.md §22);
directly informs KB-006/KB-007 discussions on realistic multilingual
coverage expectations.

### Potential Project Impact

Research (R05), Scientific Specification §20-22, Data, Validation

### Reproducibility

Unknown (benchmark described in abstract; full paper not directly read)

### Status

INCONCLUSIVE — existence and relevance confirmed, specific figures require
primary-source verification

---

## R-0022 — GPT Detectors Are Biased Against Non-Native English Writers

### Citation

Liang, Yuksekgonul, Mao, Wu, Zou, Cell Patterns, 2023.

### Source

arXiv:2304.02819 ; https://www.sciencedirect.com/science/article/pii/S2666389923001307

### Publication Date

2023-07-01 (approximate)

### Category

AI-DETECTION

### Languages

English (non-native vs. native English writers)

### Claims Relevant to Project

Evaluated widely-used GPT detectors on TOEFL essays from non-native
English speakers vs. native-speaker essays; found detectors consistently
misclassify non-native writing as AI-generated while accurately
classifying native writing. Simple prompting strategies were shown to
both mitigate the bias and help evade detection.

### Limitations

**Update (2026-08-24, R05 literature pass):** the paper was fetched
directly (not via secondary summary) during the R05 research pass. The
figure is confirmed as **61.22%** overall false-positive rate on TOEFL
essays (not the previously-circulated "61.3%", which was a
secondary-source rounding/transcription artifact) — EVIDENCE tier. Also
confirmed directly: 89/91 (97.80%) TOEFL essays flagged by at least one
of 7 detectors, 18/91 (19.78%) flagged unanimously by all 7; after
prompting an LLM to "linguistically enhance" the non-native essays, FPR
fell to 11.77% (a 49.45-point drop). No extension of this finding to any
non-English language pair was found in the R05 pass (searched
specifically for German/French/Spanish/Chinese non-native-writer-bias
studies) — this remains an English-only finding; do not generalize to
"AI detectors are biased against non-native writers in general" without
further evidence. See KB-009 (updated) and R05 §47.4.

### Relevance

This is the canonical, most-cited finding on detector bias; directly
relevant to any use of AI-detection as an integrity signal that could
affect real people (educational, professional, or publishing contexts) —
a fairness/safety-relevant finding for whatever product surface this
project eventually builds.

### Potential Project Impact

Scientific Specification (fairness must be an explicit evaluation
dimension, not merely accuracy), Certification, Security/Ethics boundary

### Reproducibility

Available (methodology described; TOEFL corpus subject to its own access
terms)

### Governance Note (2026-08-24, R08 literature pass)

Correction to "TOEFL corpus subject to its own access terms" above: the
paper's own methodology states its 91 human-written essays were
**scraped from a Chinese educational forum (toefl.zhan.com)**, not drawn
from the officially licensed ETS Corpus of Non-Native Written English
(LDC2014T06, R-0103). No ethics/IRB approval or consent statement was
found in the paper for this scraped collection. This is a documented
governance gap in the field's own most-cited detector-bias study, not a
challenge to its findings — flagged because this project's own dataset
provenance requirements (R08 §4, §22) would not accept an equivalent
collection without documenting its ethics basis. See R08 §69.7.

### Status

REVIEWED — core finding and specific figures confirmed directly against
primary source (2026-08-24)

---

## R-0023 — Identifying Bias in Machine-Generated Text Detection

### Citation

Stowe, Afanaseva, Raimundo, Sun, Patil (Pindrop), ACL 2026.

### Source

arXiv:2512.09292

### Category

AI-DETECTION

### Claims Relevant to Project

Built a ~41,700-essay dataset and tested 16 commercial/research detectors
for bias across gender, race/ethnicity, English-language-learner (ELL)
status, and socioeconomic status. Found only 12 of 64 attribute×model
combinations showed statistically significant and meaningfully sized
effects; ELL essays were more likely flagged by most models; non-White
ELL essays were disproportionately flagged relative to White ELL essays
(7 of 16 models vs. 1 of 16); economically disadvantaged students were not
more likely to be falsely flagged; human annotators scored near chance
(45-53%) with no significant demographic bias; higher-performing
detectors generally showed lower bias.

### Limitations

Single research team's dataset and detector selection; company-affiliated
(Pindrop) but methodology and findings are more nuanced/self-critical than
typical vendor marketing (mixed evidence of bias, not a blanket claim).

### Relevance

A more recent, more granular companion finding to R-0022 — separates
ELL-status bias from race/ethnicity bias, and shows bias is correlated
with but distinct from raw accuracy. Directly relevant to fairness
requirements alongside R-0022.

### Potential Project Impact

Scientific Specification (fairness dimension), Certification

### Reproducibility

Partial (dataset construction described; some tested detectors are
closed/commercial)

### Status

REVIEWED

### Update (2026-12-24, publication check)

Publisher record verified: "Identifying Bias in Machine-generated Text
Detection," Proceedings of the 64th Annual Meeting of the Association for
Computational Linguistics (Volume 1: Long Papers), July 2026,
https://aclanthology.org/2026.acl-long.109/, DOI
10.18653/v1/2026.acl-long.109. The abstract confirms the ACL 2026 venue
already cited.

---

## R-0024 — Paraphrasing Evades Detectors of AI-Generated Text, But Retrieval Is an Effective Defense

### Citation

Krishna, Song, Karpinska, Wieting, Iyyer, NeurIPS 2023.

### Source

arXiv:2303.13408

### Category

ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Built DIPPER, an 11B-parameter paraphrase model, and showed it evades
watermarking, GPTZero, DetectGPT, and OpenAI's classifier applied to
GPT3.5-davinci-003 outputs. Confirmed specific figure: DIPPER paraphrasing
drops DetectGPT's detection accuracy from 70.3% to 4.6% at a fixed 1%
false-positive rate. Proposes a retrieval-based defense (matching against
a ~15-million-generation database) recovering 80-97% detection of
paraphrased text at ~1% false-positive rate on human text — but this
defense requires the generating service to log/retain its own outputs.

### Relevance

The single most concrete, best-documented robustness failure found in this
research pass; the specific 70.3%→4.6% figure is confirmed from the
paper itself (not secondary-sourced). Directly relevant to
SPECIFICATION-MAP.md §23 (Robustness) and to R06 (paraphrasing as a
transformation condition).

### Update (2026-08-24, R06 literature pass)

Re-fetched for R06's semantic-preservation-metric question: DIPPER's own
semantic-similarity metric is **P-SP** (Wieting et al. 2022 paraphrastic
sentence embeddings), with a threshold of **0.76** (the average P-SP
score of real human paraphrase pairs) used as the bar for "meaning
preserved"; 88-99% of DIPPER outputs exceed this threshold across the
paper's diversity settings, falling to 88.4-94.6% at maximum diversity.
Also confirmed: watermark (Kirchenbauer et al./R-0001) detection accuracy
drops from 100% to 57.2% on GPT2-XL open-ended generations under DIPPER
paraphrasing — a separate, watermark-specific figure from the
DetectGPT 70.3%→4.6% figure already registered above. See R06 §58.2.

### Potential Project Impact

Scientific Specification §23, Research (R06), Architecture (retrieval
defense has a strong operational/data-retention assumption relevant to
06-security and 07-data)

### Reproducibility

Available (open source, DIPPER model and code)

### Status

REVIEWED

---

## R-0025 — Can AI-Generated Text Be Reliably Detected?

### Citation

Sadasivan, Kumar, Balasubramanian, Wang, Feizi, arXiv:2303.11156.

### Source

arXiv:2303.11156

### Category

AI-DETECTION

### Claims Relevant to Project

Establishes a theoretical bound relating the best-possible detector's
AUROC to the total-variation distance between human-text and AI-text
distributions, implying no detector can maintain high accuracy as LLM
output converges toward human writing. Demonstrates a recursive
paraphrasing attack reducing detection with only marginal quality loss.
Separately shows watermark signatures can potentially be inferred/spoofed
without white-box model access.

### Limitations

This is a theoretical/adversarial position paper, not an empirical
detector evaluation; its conclusions are contested — see R-0026 for the
counter-position. The project should represent both positions rather than
treating either as settled.

### Relevance

Directly relevant to SPECIFICATION-MAP.md §27 ("No Universal Success
Claim") — provides theoretical grounding for why the project already
requires effectiveness to be evaluated against versioned profiles rather
than claimed universally.

### Potential Project Impact

Scientific Specification §27-29, Research (frame the R04 "detectability
limit" open question explicitly)

### Reproducibility

Partial (theoretical bound is derivable; recursive-attack demonstration
has associated code)

### Status

REVIEWED

---

## R-0026 — Position: On the Possibilities of AI-Generated Text Detection

### Citation

Chakraborty, Bedi, Zhu, An, Manocha, Huang, ICML 2024.

### Source

arXiv:2304.04736

### Category

AI-DETECTION

### Claims Relevant to Project

Argues, counter to R-0025, that with enough independent text samples,
reliable detection remains possible even as LLMs approach human-level
fluency.

### Limitations

Like R-0025, largely theoretical; the empirical detectors evaluated in
R-0012/R-0027 suggest the practical gap between "theoretically possible"
and "reliable in deployment" is currently large.

### Relevance

Necessary counterweight to R-0025 — this is a live, unsettled scientific
debate and the project's documentation must not silently pick a side
(per DOCUMENT-AUTHORITY-MATRIX.md "Never resolve an authority conflict by
assumption" and NO-INVENTION-RULES "Ambiguous Information").

### Potential Project Impact

Scientific Specification §27, Open Questions (frame explicitly as
contested, not resolved)

### Reproducibility

N/A (theoretical position paper)

### Status

REVIEWED

---

## R-0027 — A Practical Examination of AI-Generated Text Detectors for Large Language Models

### Citation

Tufts, Zhao, Li, arXiv:2412.05139.

### Source

arXiv:2412.05139

### Category

AI-DETECTION

### Languages

English, Spanish, French, Chinese

### Claims Relevant to Project

Independent test of RADAR, "Detection in the Wild," T5Sentinel (trained
detectors) and Fast-DetectGPT, GPTID, LogRank, Binoculars (zero-shot)
across 7 tasks (QA, summarization, dialogue, code, abstract writing,
reviews, translation) against Llama-3-Instruct, Mistral, Phi-3, GPT-4o.
Key finding: true-positive rate at a fixed 1% false-positive rate
(TPR@0.01) can be as low as 0% for some detector/task/model combinations,
i.e., high headline AUROC can mask near-total failure at the
low-false-positive operating points that matter for real deployment
decisions.

### Relevance

The most important independent corrective found to headline
AUROC-style claims from R-0004, R-0005, R-0009, R-0010 — directly
supports the project's own rule (SPECIFICATION-MAP.md §25 Acceptance
Criteria) that a transformation/detection result must not be accepted
solely because it satisfies one measurement.

### Update (2026-08-24, R07 literature pass)

Confirmed this paper's abstract explicitly argues TPR@FPR (specifically
TPR@1%FPR) is the field-relevant metric, not accuracy/AUROC, precisely
because accuracy/AUROC can mask near-total failure at low-FPR operating
points — an explicit methodological argument, not just a reporting
convention. This practice is independently corroborated by other
zero-shot detector papers already registered (R-0005/Binoculars). See
R07 §80.1.

### Potential Project Impact

Scientific Specification §17-18, §25, Validation (operating-point
selection, not just headline metric)

### Reproducibility

Available (methodology described)

### Status

REVIEWED

### Update (2026-12-24, publication check)

Publisher record verified: "A Practical Examination of AI-Generated Text
Detectors for Large Language Models," Findings of the Association for
Computational Linguistics: NAACL 2025, April 2025,
https://aclanthology.org/2025.findings-naacl.271/, DOI
10.18653/v1/2025.findings-naacl.271.

---

## R-0028 — Base Models Look Human To AI Detectors

### Citation

Xu, Zhong, Raghunathan, Fang, Kolter, arXiv:2605.19516 (2026).

### Source

arXiv:2605.19516

### Category

AI-DETECTION

### Claims Relevant to Project

Shows commercial detectors (GPTZero, Pangram) judge base (non-instruction-
tuned) LLM outputs as overwhelmingly human while flagging text from the
same underlying model family after instruction-tuning; also shows detector
sensitivity to whether preceding context was human- or AI-written. Implies
detectors track statistical fingerprints of the post-training procedure,
not an invariant "AI-ness" property.

### Relevance

The best mechanistic (not merely anecdotal) evidence found for why
detector effectiveness should be expected to drift as model training
recipes evolve — directly grounds KB-001 (effectiveness must be
versioned) with a causal mechanism rather than just a general concern.

### Potential Project Impact

Scientific Specification §29 (Evolution of Effectiveness), Research
(explains R04 §15/§16 Detector Drift / Model Drift)

### Reproducibility

Partial (methodology described; commercial detectors tested are
closed-box)

### Status

REVIEWED

---

## R-0029 — AI-Generated Text Detection in Low-Resource Languages: A Case Study on Urdu

### Citation

Ammar, Hadi, Butt, arXiv:2510.16573 (2025).

### Source

arXiv:2510.16573

### Category

MULTILINGUAL

### Languages

Urdu

### Claims Relevant to Project

Built a balanced 1,800/1,800 human/AI Urdu dataset (AI text from Gemini,
GPT-4o-mini, Kimi AI); best model (mDeBERTa-v3-base, a multilingual
encoder) achieved F1 91.29 / accuracy 91.26% on this specific dataset.

### Limitations

Small, single-dataset, single-study result — an existence proof that
Urdu detection research exists and one encoder performs well on this
specific constructed dataset, not evidence of general robustness on
naturalistic or adversarial Urdu text. Urdu is not currently one of the
project's 13 target languages (SPECIFICATION-MAP.md §20) — registered for
completeness and possible future language-expansion reference.

### Relevance

Illustrates both that low-resource-language detection research exists and
how thin it is (single small studies rather than mature benchmarks).

### Potential Project Impact

Research (R05), informs realistic expectations for target languages with
similarly limited literature (e.g., Indonesian, Polish, Turkish)

### Reproducibility

Available (dataset/methodology described)

### Status

PARTIALLY_RELEVANT — language not currently in project scope

---

## R-0030 — Turnitin Self-Disclosed False-Positive Rates

### Citation

Turnitin, "Understanding the false positive rate for sentences of our AI
writing detection capability" (blog).

### Source

https://www.turnitin.com/blog/understanding-the-false-positive-rate-for-sentences-of-our-ai-writing-detection-capability

### Category

AI-DETECTION

### Claims Relevant to Project

Vendor self-reports a document-level false-positive rate of "less than 1%"
for documents with ≥20% AI-written content, but a sentence-level
false-positive rate of "around 4%," with 54% of sentence-level false
positives occurring adjacent to actual AI-written sentences (boundary
confusion in mixed human/AI documents).

### Limitations

Vendor-published, not independently audited; but notably self-critical
(discloses a limitation rather than only marketing accuracy), which this
research pass judged as somewhat more credible than typical vendor
accuracy claims — still flagged as vendor-sourced.

### Relevance

The mixed human/AI document / sentence-boundary failure mode is directly
relevant to the project's own "Hybrid Text" research question (R04 §7)
and to any per-span (rather than per-document) evaluation the project's
S04 fidelity requirements might require.

### Potential Project Impact

Research (R04 §7 Hybrid Text), Scientific Specification (segment-level
evaluation, cf. S04 FID-084)

### Reproducibility

Unknown (vendor-internal methodology, not published in full)

### Status

PARTIALLY_RELEVANT — vendor-sourced, self-disclosed limitation

---

## R-0031 — Originality.ai: Does AI Translation Impact AI Detection? (Vendor Study)

### Citation

Originality.ai, "Does AI Translation Impact AI Detection?" (vendor blog
study).

### Source

https://originality.ai/blog/ai-translation-impact-ai-detection-study

### Category

AI-DETECTION

### Languages

English, Spanish, Portuguese

### Claims Relevant to Project

498 human + 498 GPT-4o-generated English samples translated to
Spanish/Portuguese (Google Translate), tested direct and round-trip
translation. Reported: false-positive rate on genuinely human text rose
from 0.40% (original English) to 28.02% (round-tripped via Spanish) /
27.84% (round-tripped via Portuguese); direct one-way translation caused a
smaller rise (2.21% Spanish, 0.40% Portuguese); GPT-4o content was
detected at "100%" across all translation conditions in their test.

### Limitations

Single vendor, self-reported, only 2 target languages, only Google
Translate as the translation engine, only their own detector evaluated.
Should be presented as one directionally suggestive study, not a general
law about translation and detection.

### Relevance

The most concrete (if narrow) evidence found on translation as a
false-positive source for human text — relevant to the project's
"Translation" research question (R04 §8) and to the 13-language
multilingual requirement, where translated text may be common input.

### Potential Project Impact

Research (R04 §8, R05), Scientific Specification (translation as a
robustness condition, SPECIFICATION-MAP.md §23)

### Reproducibility

Partial (methodology described; vendor detector is closed-box)

### Status

PARTIALLY_RELEVANT — vendor-sourced, narrow scope

---

## R-0032 — Provable Robust Watermarking for AI-Generated Text (Unigram Watermark)

### Citation

Zhao, Ananth, Li, Wang, ICLR 2024.

### Source

arXiv:2306.17439

### Category

WATERMARKING

### Claims Relevant to Project

Extends the green/red-list idea by fixing the same list partition across
every token position instead of re-hashing a rolling window of prior
tokens; comes with formal (provable) guarantees on generation quality and
detection correctness.

### Methodology

Requires generation-time cooperation (modifies sampling), same as
Kirchenbauer's approach (R-0001).

### Relevance

A second concrete watermark family beyond R-0001/R-0013; the
context-independence is offered as a robustness advantage against editing
and paraphrasing — relevant to comparing families in R02 §mechanism
taxonomy.

### Potential Project Impact

Research (R02 taxonomy)

### Reproducibility

Available (open source)

### Status

REVIEWED

---

## R-0033 — A Semantic Invariant Robust Watermark for Large Language Models (SIR)

### Citation

Liu et al., ICLR 2024; related: Wu et al., "A Robust Semantics-based
Watermark for Large Language Model against Paraphrasing," NAACL Findings
2024.

### Source

arXiv:2310.06356 ; aclanthology.org/2024.findings-naacl.40

### Category

WATERMARKING

### Claims Relevant to Project

Anchors the watermark signal to a semantic embedding of preceding tokens
(via an auxiliary embedding model) rather than surface token hashes, aimed
specifically at surviving synonym substitution and paraphrasing.

### Methodology

Requires generation-time cooperation plus an auxiliary trained watermark
model and embedding model.

### Relevance

Directly targets the paraphrase-evasion weakness documented for
context-hash watermarks (see R-0039); a concrete example of the
security/robustness design trade-off SPECIFICATION-MAP.md §16 asks the
project to track per-mechanism rather than assume uniformly.

### Potential Project Impact

Research (R02), Scientific Specification §16

### Reproducibility

Available (open source, per paper)

### Status

REVIEWED

---

## R-0034 — Undetectable Watermarks for Language Models

### Citation

Christ, Gunn, Zamir, COLT 2024 / IACR ePrint 2023/763.

### Source

arXiv:2306.09194 ; eprint.iacr.org/2023/763

### Category

WATERMARKING

### Claims Relevant to Project

A cryptographic construction (from one-way functions) framing
"undetectability" as computational indistinguishability: without the
secret key, distinguishing watermarked from non-watermarked output is
computationally intractable even under adaptive querying, with no
detectable change to the output distribution.

### Limitations

A security-theoretic/cryptographic framing rather than an empirical
statistical one; the generation-time cooperation requirement for the
underlying sampler was not fully specified in the material reviewed.

### Relevance

The strongest theoretical undetectability guarantee found among reviewed
mechanisms; relevant to the project's distinction between
"experimentally observed signals" and "theoretical" properties
(SPECIFICATION-MAP.md §16).

### Potential Project Impact

Research (R02), Scientific Specification §16

### Reproducibility

Partial (theoretical construction; not evaluated as an empirical system in
the material reviewed)

### Status

REVIEWED

---

## R-0035 — Publicly-Detectable Watermarking for Language Models

### Citation

Fairoze, Garg, Jha, Mahloujifar, Mahmoody, Wang, arXiv:2310.18491; related:
"An Unforgeable Publicly Verifiable Watermark for Large Language Models,"
arXiv:2307.16230.

### Source

arXiv:2310.18491 ; arXiv:2307.16230

### Category

WATERMARKING

### Claims Relevant to Project

Embeds a publicly-verifiable cryptographic signature via rejection
sampling, with error-correction to survive low-entropy generation
stretches; detection requires no secret — anyone with a public key can
verify, unlike the private-key schemes above (R-0001, R-0032, R-0033).

### Relevance

A structurally distinct detection-authority model (public vs. private key)
directly relevant to the project's own question of who can/should be able
to verify a watermark — relevant to 06-security boundary design.

### Potential Project Impact

Research (R02/R03), Security (06-security — detection-authority model)

### Reproducibility

Partial (cryptographic construction described; not evaluated as a deployed
system)

### Status

REVIEWED

---

## R-0036 — PostMark: A Robust Blackbox Watermark for Large Language Models

### Citation

Chang, Krishna, Karpinska, Houmansadr, Wieting, Iyyer, EMNLP 2024.

### Source

arXiv:2406.14517

### Category

WATERMARKING

### Claims Relevant to Project

A post-hoc watermark applied after decoding is complete: an
input-dependent set of words (chosen via semantic-embedding similarity) is
inserted into already-generated text. Explicitly requires no access to
model logits or the sampling process — "can be implemented by a third
party."

### Limitations

Author-reported improved paraphrase-robustness over 8 baselines comes with
an explicit text-quality/robustness trade-off per the authors.

### Relevance

The only reviewed mechanism that does NOT require generation-time
cooperation from whoever runs the model — structurally different from
every other watermark family registered here, and relevant if the
project ever needs to watermark text from a model it does not control.

### Potential Project Impact

Research (R02), Architecture (watermarking module scope — cooperative vs.
non-cooperative)

### Reproducibility

Available (open source)

### Status

REVIEWED

---

## R-0037 — Three Bricks to Consolidate Watermarks for Large Language Models

### Citation

Fernandez, Chaffin, Tit, Chappelier, Furon, WIFS 2023.

### Source

arXiv:2308.00113

### Category

WATERMARKING

### Claims Relevant to Project

Provides statistical tests with guarantees valid at very low false-positive
rates (<10⁻⁶), and a multi-key/multi-message detection framework: for M
possible keys, the detector tests each independently and reports the
lowest p-value, corrected via global p ≈ 1-(1-p)^M; secret vectors for
each key are generated cheaply as circular shifts of one base vector.

### Relevance

The concrete statistical mechanism for "detect which of several watermarks
is present" (R04/R03's "cross-detector methodology" and "detector version
registry" outputs) — directly usable as a methodological reference for the
project's own validation framework.

### Potential Project Impact

Research (R03), Scientific Specification (S03-experimental-model.md,
statistical methodology)

### Reproducibility

Available (methodology fully described)

### Status

REVIEWED

---

## R-0038 — WaterSeeker: Efficient Detection of Watermarked Segments in Large Documents

### Citation

(Authors per arXiv listing), NAACL Findings 2025.

### Source

arXiv:2409.05112

### Category

WATERMARKING

### Claims Relevant to Project

Addresses detection when only part of a document is watermarked (mixed
human/AI text): a cheap anomaly-extraction pass flags suspicious regions,
then local full-text verification localizes the watermarked span
precisely.

### Relevance

Directly relevant to R04 §7 (Hybrid Text) and R03's need for detection
methods that don't assume whole-document watermarking — realistic for the
project's actual expected input (mixed content, not clean single-origin
text).

### Potential Project Impact

Research (R03), Scientific Specification (segment-level evaluation, cf.
S04 FID-084)

### Reproducibility

Available (methodology described)

### Status

REVIEWED

### Update (2026-12-24, publication check)

Publisher record verified: "WaterSeeker: Pioneering Efficient Detection of
Watermarked Segments in Large Documents," Findings of the Association for
Computational Linguistics: NAACL 2025, April 2025,
https://aclanthology.org/2025.findings-naacl.156/, DOI
10.18653/v1/2025.findings-naacl.156. The published title reads "Pioneering
Efficient Detection".

---

## R-0039 — Watermark Under Fire: A Robustness Evaluation of LLM Watermarking (WaterPark)

### Citation

(Authors per arXiv listing), EMNLP Findings 2025.

### Source

arXiv:2411.13425

### Category

ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Systematic evaluation of watermark schemes against linguistic variation,
lexical editing, text-mixing, paraphrasing (including machine
round-trip-translation), gradient-based edits, and LLM-based rewriting.
Found distortion-free/context-free schemes most resilient overall, some
schemes collapsed under text-mixing/paraphrasing, and — the strongest
single finding — **all evaluated watermarking schemes' detection rates
fell below 0.3 after a single ChatGPT-paraphrasing pass.**

### Limitations

Author-reported experimental results from one systematic study; schemes
and paraphrasers evolve, so this should be treated as a snapshot, not a
permanent property (per RESEARCH-MAP.md §26 Research Freshness).

### Relevance

The strongest documented evidence that LLM-based paraphrasing is close to
a universal removal attack against current watermarking schemes — a
critical input to any claim the project might consider making about
watermark-based detection reliability (SPECIFICATION-MAP.md §27 "No
Universal Success Claim").

### Potential Project Impact

Scientific Specification §16, §23, §27; Research (R02/R03)

### Reproducibility

Partial (methodology described; specific paraphraser versions matter)

### Status

REVIEWED

### Update (2026-12-24, publication check)

Publisher record verified: "Watermark under Fire: A Robustness Evaluation of
LLM Watermarking," Findings of the Association for Computational
Linguistics: EMNLP 2025, November 2025,
https://aclanthology.org/2025.findings-emnlp.1148/, DOI
10.18653/v1/2025.findings-emnlp.1148.

---

## R-0040 — No Free Lunch in LLM Watermarking: Trade-offs in Watermarking Design Choices

### Citation

(Authors per NeurIPS 2024 proceedings listing).

### Source

proceedings.neurips.cc/paper_files/paper/2024 (paper ID
fa86a9c7b9f341716ccb679d1aeb9afa)

### Category

ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Reports that more-robust watermarks make "piggyback spoofing" easier
(inserting toxic/incorrect content while keeping the watermark detectable,
>90% author-reported success with only slight perplexity increase); using
many watermark keys defends against stealing but 7+ keys reportedly drove
removal-attack success to 97%+; public detection APIs reportedly enable
oracle-style removal/spoofing using as few as ~3 queries per token.

### Limitations

**All figures in this entry are author-reported from a single paper, not
independently replicated — treat every specific percentage here as
UNVERIFIED pending corroboration.** The load-bearing, better-supported
claim is qualitative: these trade-offs appear structural (a design choice
that helps one failure mode tends to worsen another), not fixable by
simple parameter tuning.

### Relevance

Directly relevant to any future project decision about exposing a public
watermark-detection API (06-security) — the "oracle query" finding implies
such an API is itself an attack surface.

### Potential Project Impact

Security (06-security — public detection API risk), Scientific
Specification §16

### Reproducibility

Unknown (specific attack parameters not verified in this pass)

### Status

INCONCLUSIVE — qualitative trade-off claim credible, specific figures
unverified

---

## R-0041 — SoK: Are Watermarks in LLMs Ready for Deployment?

### Citation

(Authors per arXiv listing), 2025/2026.

### Source

arXiv:2506.05594

### Category

WATERMARKING

### Claims Relevant to Project

Systematization-of-knowledge paper concluding current watermarking methods
are "not ready for real-world deployments" due to utility/robustness
trade-offs. Reports (method-specific, author-reported) perplexity
increases of 9-2066% depending on technique, and MMLU accuracy drops of up
to 2.3% for some schemes; flags numeric fields (dates, quantities) as
especially vulnerable to unintended semantic drift from watermark-driven
token substitution. Also states OpenAI built but did not ship a
watermarking system, citing user-adoption and fairness concerns (see
R-0043).

### Limitations

Perplexity/accuracy figures are method-specific and author-reported —
useful as an order-of-magnitude signal, not as a general constant.

### Relevance

Directly relevant to S04-fidelity-requirements.md (numeric/factual
preservation, FID-008/FID-045) and to any decision to actually deploy
watermarking in this project's own architecture — the quality cost is
real and technique-dependent, not negligible by default.

### Potential Project Impact

Scientific Specification (S04 fidelity, transformation-quality trade-off),
Architecture, Decision Log (if the project ever decides to build/adopt a
watermark)

### Reproducibility

Partial (survey/synthesis paper; underlying primary studies vary in
reproducibility)

### Status

REVIEWED

---

## R-0042 — Anthropic Text Watermarking Deployment (August 2026)

### Citation

Anthropic, "How Claude's text watermarking works" (official announcement,
Aug 2026); Anthropic Help Center, "How Claude marks AI-generated content";
TechCrunch, "Anthropic says it will watermark text generated by its AI
models" (Aug 11, 2026).

### Source

anthropic.com/news/claude-text-watermark ;
support.claude.com/en/articles/16266773 ;
techcrunch.com/2026/08/11/anthropic-says-it-will-watermark-text-generated-by-its-ai-models/

### Publication Date

2026-08-11

### Category

WATERMARKING

### Claims Relevant to Project

Anthropic states it uses the SynthID-Text approach (R-0014) to bias
low-stakes word-choice randomness, checkable only with a detection key.
Deployment trigger: the EU AI Act's Transparency Code (effective 2026-08-02);
Anthropic signed the EU Code of Practice on Transparency of AI-Generated
Content in July 2026. Scope: new Claude models watermark globally at
launch across API/Claude.ai/Claude Code/Cowork/Claude Tag; older models
retrofitted over subsequent months. Stated limitations (from Anthropic's
own disclosure): extensive rewrites remove the watermark; light editing
typically preserves it; Claude-performed translations retain it; the
watermark is sparser on factual/precise content (numbers, code); detection
confidence is lower on short passages. Separately, non-text outputs (e.g.
images) get C2PA content-credential metadata, a different mechanism.

### Limitations

None beyond the fact itself — this is a primary-source vendor
announcement, current as of this project's own operating context (this
session runs inside a Claude-based product), so it is directly and
unusually self-relevant. Not independently audited by a third party at
time of this research pass.

### Relevance

The single most current, most concrete real-world watermarking deployment
found — and notably, Anthropic's own disclosed limitations (numeric
content, short passages, rewrite-removal) closely match this project's own
fidelity concerns (S04 FID-003 Factual Preservation, FID-082 Short-Text
Caution). Directly relevant if this project's software will ever need to
detect or account for Claude-originated watermarked text specifically.

### Potential Project Impact

Research (R02/R03), Scientific Specification (S04, cross-reference to
short-text and numeric-content caveats), Architecture (a concrete,
named, currently-deployed target for watermark-detection capability)

### Reproducibility

Unknown (production system; detection key not public)

### Status

REVIEWED

---

## R-0043 — OpenAI Built But Did Not Deploy Text Watermarking

### Citation

Wall Street Journal reporting (Seetharaman, Barnum), Aug 2024, as
aggregated via Techmeme and Thurrott; corroborated in R-0041 (SoK paper).

### Source

techmeme.com/240804/p4 ;
thurrott.com/a-i/306664/openai-built-text-watermarking-solution-to-detect-ai-generated-content-but-may-not-release-it

### Publication Date

2024-08-04

### Category

WATERMARKING

### Claims Relevant to Project

OpenAI built an internal text-watermarking system for ChatGPT but chose
not to ship it, reportedly citing concerns about ambiguous penalties for
users and survey feedback that ~1/3 of users would use the product less if
watermarking were deployed. A "99.9% reliability" figure for the internal
detector is press-reported, not independently verified.

### Limitations

Press-sourced (WSJ via secondary aggregators, primary WSJ article not
directly fetched); the "99.9%" figure is explicitly UNVERIFIED. No 2026
primary-source statement was found confirming or denying continued
non-deployment as of this research pass — "still undeployed" is the
best-supported current understanding, not a certainty.

### Relevance

A documented real-world case where a lab chose not to deploy an existing
detection-relevant technology for adoption/fairness reasons rather than
technical ones — relevant context for why the project should not assume
watermarking will become universal across generators (SPECIFICATION-MAP.md
§16 "future-watermark must not be assumed covered").

### Potential Project Impact

Research (R02), Scientific Specification §16 (do not assume universal
future watermark adoption)

### Reproducibility

N/A (historical/news event)

### Status

PARTIALLY_RELEVANT — core fact credible, specific reliability figure
unverified

---

## R-0044 — Is Multilingual LLM Watermarking Truly Multilingual? (STEAM)

### Citation

(Authors per arXiv listing), 2025.

### Source

arXiv:2510.18019

### Category

MULTILINGUAL

### Claims Relevant to Project

Evaluated across 133 candidate languages (high/medium/low-resource);
found existing multilingual watermarking methods fail to remain robust
under translation attacks in medium- and low-resource languages despite
prior claims of cross-lingual robustness. Root cause identified:
semantic-clustering watermark approaches break down when a language's
tokenizer under-represents full-word tokens (heavy subword fragmentation).
Proposes STEAM, a back-translation-search detection method with
author-reported improvements (+0.23 AUC, +37% TPR at 1% FPR — UNVERIFIED,
single-paper).

### Limitations

Proposed-method improvement figures are author-reported and not
independently replicated in this pass; core negative finding (existing
methods are not robustly multilingual) is the load-bearing claim.

### Relevance

The most direct, largest-scope evidence found that watermark robustness
claims do not transfer uniformly across languages — directly reinforces
KB-008 (multilingual AI-detection evidence gap) with a watermarking-specific
parallel finding, and is relevant to essentially all 13 of the project's
target languages to varying degrees depending on tokenizer
characteristics.

### Potential Project Impact

Research (R02/R05), Scientific Specification §20-22 (per-language
capability states), KB-008 cross-reference

### Reproducibility

Partial (methodology described; 133-language evaluation scope not
independently re-verified)

### Status

REVIEWED — core negative finding credible, proposed-fix figures unverified

### Update (2026-12-24, publication check)

Publisher record verified: "Is Multilingual LLM Watermarking Truly
Multilingual? Scaling Robustness to 100+ Languages via Back-Translation,"
Findings of the Association for Computational Linguistics: EMNLP 2026,
October 2026, https://aclanthology.org/2026.findings-emnlp.1115/, DOI
10.18653/2026.findings-emnlp.1115. Peer review is now confirmed. The
published abstract speaks of 126 candidate languages for the
back-translation search, while this entry says 133: both are preserved, to
be checked in the full text. The improvement figures (+0.23 AUC, +37 points
TPR at 1% FPR) are in the published abstract and remain AUTHOR-REPORTED.

---

## R-0045 — Watermarking Makes Language Models Radioactive

### Citation

Meta AI Research (authors per publication listing).

### Source

ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/

### Category

WATERMARKING

### Claims Relevant to Project

A distinct question from per-text detection: whether a downstream model
was fine-tuned on watermarked synthetic data ("radioactive" contamination)
is detectable, reportedly with p<10⁻⁵ even when only ~5% of fine-tuning
text was watermarked — reportedly more reliable than membership-inference
baselines.

### Limitations

Author-reported figures, not independently replicated in this pass; this
is a training-data-provenance question, not per-text detection accuracy —
must not be conflated with the rest of R02/R03's per-text findings.

### Relevance

A provenance/data-lineage capability distinct from real-time text
detection; relevant to 07-data (dataset contamination/provenance) rather
than to the transformation/detection pipeline directly.

### Potential Project Impact

Data (07-data — training-data provenance/contamination), Research (R02,
noted as a distinct sub-question)

### Reproducibility

Unknown (Meta-internal experiments, not independently reproduced in this
pass)

### Status

PARTIALLY_RELEVANT — distinct question from per-text detection, registered
for completeness

---

## R-0046 — M4: Multi-generator, Multi-domain, and Multi-lingual Black-Box Machine-Generated Text Detection

### Citation

Wang, Mansurov, Ivanov, Su, Shelmanov, Tsvigun, Whitehouse, Mohammed
Afzal, Mahmoud, Puccetti, Sasaki, Arnold, Aji, Habash, Gurevych, Nakov;
EACL 2024 (Best Resource Paper).

### Source

arXiv:2305.14902

### Publication Date

2023 (EACL 2024 publication)

### Category

AI-DETECTION, MULTILINGUAL

### Languages

English, Chinese, Urdu, Bulgarian, Indonesian, plus other languages in
extended releases; exact per-language breakdown not extracted in this
pass.

### Claims Relevant to Project

Foundational multilingual, multi-generator, multi-domain machine-generated
text detection dataset/benchmark; underlies SemEval-2024 Task 8 (R-0047).
Directly contradicts the prior project finding (KB-008) that Indonesian
has no independently verified detection evidence — Indonesian is a
training-set language here.

### Methodology

Large-scale black-box detection dataset construction across multiple LLM
generators, domains, and languages; EACL "Best Resource Paper" award
indicates peer recognition of dataset quality.

### Limitations

Per-language numeric detection results not extracted in this pass —
benchmark-inclusion is confirmed, but this is not the same as a deep
per-language performance study.

### Relevance

Directly revises KB-008: benchmark-inclusion-level evidence exists for
Indonesian (and others) where the R04 pass found none.

### Potential Project Impact

Research (R05), Scientific Specification §20-22 (capability-state
defaults), Knowledge Backlog (KB-008 correction)

### Reproducibility

Available (dataset released)

### Status

RELEVANT

---

## R-0047 — M4GT-Bench: Evaluation Benchmark for Black-Box Machine-Generated Text Detection

### Citation

Wang et al., ACL 2024.

### Source

aclanthology.org/2024.acl-long.218

### Publication Date

2024

### Category

AI-DETECTION, MULTILINGUAL

### Claims Relevant to Project

Extended multilingual/multi-generator benchmark building on M4 (R-0046);
finding that detection needs same-domain/same-generator training data to
generalize well — a generalization-gap finding relevant to §26
(Distribution Shift) in R03/R04.

### Methodology

Benchmark extension and evaluation across detection methods.

### Limitations

No per-language F1 table retrieved in this pass.

### Relevance

Reinforces the general finding (also seen in R-0028/R-0049) that detector
generalization across domain/generator boundaries is unreliable — now
also documented for the multilingual case specifically.

### Potential Project Impact

Research (R04, R05), Scientific Specification (generalization
requirements)

### Reproducibility

Available (benchmark released)

### Status

RELEVANT

---

## R-0048 — SemEval-2024 Task 8: Multidomain, Multimodel and Multilingual Machine-Generated Text Detection

### Citation

Wang et al., SemEval-2024 shared task; arXiv:2404.14183;
aclanthology.org/2024.semeval-1.279.

### Source

arXiv:2404.14183

### Publication Date

2024

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Subtask A multilingual: English, Chinese, Urdu, Bulgarian, Indonesian
(train); Arabic, Russian, German (dev); Italian added as an unseen
"surprise" test language.

### Claims Relevant to Project

62-team shared task; top team (USTC-BUPT) achieved 95.99% overall
accuracy across the multilingual test set (2nd/3rd: 95.85%/95.00%).
Directly contradicts KB-008's claim of no evidence for German, Italian,
and Russian (in addition to Indonesian via R-0046): all three appear in
this peer-reviewed, multi-team shared task.

### Methodology

Shared task with 62 participating teams; blind test set including a
deliberately unseen "surprise" language (Italian) to test generalization.

### Limitations

No per-language accuracy breakdown was retrievable in this pass — only
aggregate scores and the training/dev/test language partition are
confirmed. The broad multi-team participation adds some corroboration
beyond a single-author claim, but this is still benchmark-inclusion-level
evidence, not a dedicated deep per-language study.

### Relevance

The single most important correction to KB-008 found in the R05 pass:
directly places German, Italian, and Russian in a real, peer-reviewed,
multi-team evaluation, contradicting the "no evidence found" prior
conclusion for those languages.

### Potential Project Impact

Research (R05), Scientific Specification §20-22, Knowledge Backlog
(KB-008 correction)

### Reproducibility

Available (shared task data released)

### Status

RELEVANT

---

## R-0049 — MULTITuDE: Large-Scale Multilingual Machine-Generated Text Detection Benchmark

### Citation

Macko, Moro, Uchendu, Lucas, Yamashita, Pikuliak, Srba, Le, Lee, Simko,
Bielikova; EMNLP 2023.

### Source

arXiv:2310.13606

### Publication Date

2023

### Category

AI-DETECTION, MULTILINGUAL

### Languages

11 languages: Arabic, Catalan, Czech, German, English, Spanish, Dutch,
Portuguese, Russian, Ukrainian, Chinese.

### Claims Relevant to Project

74,081 texts, 8 LLM generators. English-trained detectors drop from
0.9292 F1 (English) to 0.6903 F1 average on non-English (~26% relative
decline) — a quantified cross-lingual generalization gap. Russian-trained
detectors transferred well within Cyrillic script (Ukrainian 0.9387,
Russian 0.9522 F1); Spanish-trained transferred well to Romance languages
(Portuguese 0.8944, Catalan 0.8747 F1). Directly contradicts KB-008 for
German, Dutch, Portuguese, and Russian.

### Methodology

Large multilingual dataset construction and cross-lingual transfer
experiments across 11 languages and 8 generators, EMNLP peer-reviewed.

### Limitations

A specific figure (LLaMA-65B language-modeling accuracy ~85% for
Arabic/Chinese vs ~95%+ for other languages) could only be partially
confirmed via an AI-summarized fetch, not a direct table read — treat
that specific number as UNVERIFIED pending direct verification; the F1
transfer figures above were extracted with higher confidence.

### Relevance

Best single source found for German, Dutch, Portuguese, and Russian
detection evidence; also documents a script/resource-clustering effect
(Cyrillic languages transfer well to each other) relevant to R05 §20
(Cross-Language Transfer).

### Update (2026-08-24, R08 literature pass)

License confirmed via Zenodo: **CC-BY-4.0** for both v1 (record 10013755,
2023-10-17) and v2 (record 13846588, **2024-09-27**). **This is a real,
dated benchmark-refresh example**: v2 explicitly extends v1 with texts
obfuscated via 10 authorship-obfuscation methods, shifting scope from
plain detection to adversarial-robustness evaluation — one of the few
confirmed instances of an AI-detection benchmark actually being
versioned and refreshed in practice, relevant to R08 §41-43 (Benchmark
Aging, Refresh, Versioning). Storage sizes stated on Zenodo: 44.7GB (v1),
29.8GB (v2) — AUTHOR-REPORTED and unusually large for text data; not
cross-checked against the paper's own document/token counts, flag before
citing as fact.

### Potential Project Impact

Research (R05), Scientific Specification §20-22, Knowledge Backlog
(KB-008 correction), Research (R08 §41-43 Benchmark Versioning)

### Reproducibility

Available (dataset released)

### Status

RELEVANT

---

## R-0050 — MultiSocial: Multilingual Benchmark of Machine-Generated Text Detection of Social-Media Texts

### Citation

Macko, Kopal, Moro, Srba.

### Source

arXiv:2406.12549

### Publication Date

2024

### Category

AI-DETECTION, MULTILINGUAL

### Languages

22 languages including Dutch, German, Polish, Portuguese, Russian,
Chinese, plus test-only Scottish Gaelic and Slovenian.

### Claims Relevant to Project

Fine-tuned detector AUC-ROC 0.78-1.00 (most ≥0.95); zero-shot
cross-lingual transfer shows a persistent English-vs-non-English gap;
Chinese and the two test-only unseen languages underperform (~0.90-0.95
AUC vs English ~0.99).

### Methodology

22-language social-media-domain MGT detection benchmark, fine-tuned and
zero-shot evaluation.

### Limitations

Preprint on an anonymized host; peer-review status not confirmed in this
pass.

### Relevance

Further corroborates KB-008 correction for Dutch, German, Polish,
Portuguese, Russian; social-media domain is a distinct genre from the
news/academic domains covered by other sources.

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction)

### Reproducibility

Available (benchmark released)

### Status

PARTIALLY_RELEVANT — peer-review status unconfirmed

### Update (2026-12-24, publication check)

Publisher record verified: "MultiSocial: Multilingual Benchmark of
Machine-Generated Text Detection of Social-Media Texts," Proceedings of the
63rd Annual Meeting of the Association for Computational Linguistics (Volume
1: Long Papers), July 2025, https://aclanthology.org/2025.acl-long.36/, DOI
10.18653/v1/2025.acl-long.36. This resolves the "peer-review status
unconfirmed" note in the Limitations and Status sections.

---

## R-0051 — CEAID: Benchmark of Multilingual Machine-Generated Text Detection Methods for Central European Languages

### Citation

Macko & Kopal.

### Source

arXiv:2509.26051

### Publication Date

2025

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Central European languages (exact list not confirmed in this pass —
requires follow-up).

### Claims Relevant to Project

First Central-European-focused MGT detection benchmark; qualitative
finding that supervised fine-tuned detectors are most performant and most
resistant to obfuscation among methods tested.

### Methodology

Benchmark construction and detector evaluation for Central European
languages.

### Limitations

Exact language list and numeric results could not be extracted from the
fetch performed in this pass — flagged for follow-up direct PDF read
before citing specific figures.

### Relevance

Likely relevant to Polish and possibly other project target languages,
but cannot be cited with specifics yet.

### Potential Project Impact

Research (R05) — pending follow-up verification

### Reproducibility

Unknown (not confirmed in this pass)

### Status

UNREVIEWED — requires follow-up direct read

### Update (2026-12-24, publication check)

Publisher record verified: "CEAID: Benchmark of Multilingual
Machine-Generated Text Detection Methods for Central European Languages,"
Findings of the Association for Computational Linguistics: ACL 2026, July
2026, https://aclanthology.org/2026.findings-acl.1458/, DOI
10.18653/v1/2026.findings-acl.1458. The published abstract confirms the
finding on supervised fine-tuned detectors. The language list and figures
still require a full read.

---

## R-0052 — Detecting Machine-Generated Text in Polish Using Fine-Tuned Qwen Models (PolEval 2025)

### Citation

Pierzyński; PolEval 2025 Workshop, Warsaw.

### Source

PolEval 2025 workshop proceedings (exact URL not captured in this pass).

### Publication Date

2025-11 (approximate)

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Polish

### Claims Relevant to Project

Described by the author as the inaugural shared task for machine-generated
text detection in Polish; 7 competing systems; releases the "Śmigiel"
dataset publicly. Best constrained-setting systems reported >90% accuracy
on the main evaluation set, with marked degradation on unseen
domains/generators (exact drop not retrieved); unsupervised methods
outperformed supervised ones in the hardest generalization scenario.
Directly contradicts KB-008's finding of no evidence for Polish.

### Methodology

Dedicated shared task with a newly released Polish dataset ("Śmigiel").

### Limitations

Exact generalization-drop numbers not retrieved in this pass; single
workshop, not yet independently corroborated by a second study.

### Relevance

First dedicated Polish-language resource found; directly closes part of
the KB-008 gap for Polish detection (watermarking for Polish remains
unevidenced).

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction)

### Reproducibility

Available (dataset released)

### Status

RELEVANT

---

## R-0053 — Findings of the RuATD Shared Task 2022 on Artificial Text Detection in Russian

### Citation

Shamardina, Mikhailov, Chernianskii, Fenogenova, Saidov, Valeeva,
Shavrina, Smurov, Tutubalina, Artemova; Dialogue-22.

### Source

arXiv:2206.01583

### Publication Date

2022

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Russian

### Claims Relevant to Project

Dedicated Russian AI-text detection shared task; 14 generators, 30
binary-task and 8 multiclass-task systems submitted; qualitatively "most
teams outperform the baselines by a wide margin."

### Methodology

Shared task with multiple generator models and a large number of
submitted detection systems.

### Limitations

Specific accuracy/F1 numbers not extracted from the abstract-level fetch
performed in this pass — follow-up direct PDF read recommended before
citing figures.

### Relevance

Further corroborates Russian evidence alongside R-0048/R-0049.

### Potential Project Impact

Research (R05)

### Reproducibility

Available (shared task data)

### Status

UNREVIEWED — requires follow-up direct read for specific figures

---

## R-0054 — C-ReD: A Comprehensive Chinese Benchmark for AI-Generated Text Detection

### Citation

Qing, Wu, Liu, Qiu, Yu, Chen, Wu, Xia.

### Source

arXiv:2604.11796

### Publication Date

2025/2026

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Chinese

### Claims Relevant to Project

Dedicated Chinese MGT detection benchmark; 9 zero-shot + 5 supervised + 8
LLM-as-detector methods across 5 domains. Best zero-shot method (LAPD):
0.9726 AUROC (Q&A), 0.9528 (Composition), but only 0.74 (News) / 0.73
(Academic Writing) — a domain effect within Chinese. Fine-tuned
RoBERTa-large reached 0.99+ AUROC after in-domain training. Qualitative
claim that Chinese's idiom density and word-segmentation ambiguity
complicate detection (unquantified).

### Methodology

Multi-domain, multi-method Chinese detection benchmark.

### Limitations

Preprint, no confirmed peer review; gives no direct head-to-head English
comparison number; in-domain fine-tuned results are expected to be high
and not evidence of general cross-lingual difficulty.

### Relevance

Directly closes part of the logographic-script gap flagged in the R02/R04
passes (KB-008); the domain-effect finding (News/Academic much harder
than Q&A/Composition) is relevant to R04 §23 (Domain Evaluation).

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction)

### Reproducibility

Partial (benchmark described, release status not confirmed)

### Status

PARTIALLY_RELEVANT — preprint, not independently verified

### Update (2026-12-24, publication check)

Publisher record verified: "C-ReD: A Comprehensive Chinese Benchmark for
AI-Generated Text Detection Derived from Real-World Prompts," Findings of
the Association for Computational Linguistics: ACL 2026, July 2026,
https://aclanthology.org/2026.findings-acl.2119/, DOI
10.18653/v1/2026.findings-acl.2119. This resolves the "preprint" note in the
Status section. The published abstract also reports generalization to unseen
LLMs and external Chinese datasets (AUTHOR-REPORTED).

---

## R-0055 — Overview of AuTexTification at IberLEF 2023

### Citation

Sarvazyan, González, Franco-Salvador, Rangel, Chulvi, Rosso.

### Source

arXiv:2309.11285

### Publication Date

2023

### Category

AI-DETECTION, MULTILINGUAL

### Languages

English, Spanish

### Claims Relevant to Project

Dedicated English+Spanish MGT detection/attribution shared task; 160,000+
texts, 5 domains, 114 registered teams, 36 submitting 175 runs.

### Methodology

Shared task overview paper.

### Limitations

Task-level aggregate/best per-language F1 numbers not extracted from this
pass's fetch — see R-0056 for one participant system's own reported
numbers (not the task's overall best).

### Relevance

Strongest dedicated Spanish resource found in this pass at the
shared-task level.

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction — Spanish already had
some evidence, this deepens it)

### Reproducibility

Available (shared task data)

### Status

UNREVIEWED — requires follow-up direct read for specific figures

---

## R-0056 — AI-generated Text Detection with a GLTR-based Approach (AuTexTification participant system)

### Citation

Yan Wu & Segura-Bedmar, Universidad Carlos III de Madrid.

### Source

arXiv:2502.12064

### Publication Date

2023 (IberLEF-AuTexTification participant paper)

### Category

AI-DETECTION, MULTILINGUAL

### Languages

English, Spanish

### Claims Relevant to Project

Single participating system in AuTexTification (R-0055) reported Macro-F1
80.19% for English vs 66.20% for Spanish using the same GLTR-based
(R-0002) method — a concrete, quantified English-vs-Spanish detection
gap using one consistent method.

### Methodology

Application of a GLTR-style statistical method to both languages within
the same shared-task submission.

### Limitations

Single participating system's result, not the shared task's overall best
or a systematic study — the specific 80.19%/66.20% gap is
AUTHOR-REPORTED and illustrative, not necessarily representative of the
best achievable gap.

### Relevance

A concrete, method-controlled English-vs-Spanish performance gap, useful
as an illustrative (not definitive) data point.

### Potential Project Impact

Research (R05)

### Reproducibility

Partial (method described, not confirmed independently reproduced)

### Status

PARTIALLY_RELEVANT — single-system, illustrative only

---

## R-0057 — Distinguishing ChatGPT(-3.5,-4)-generated and Human-Written Papers Through Japanese Stylometric Analysis

### Citation

Zaitsu & Jin, PLOS ONE.

### Source

PLOS ONE, August 2023 (peer-reviewed journal).

### Publication Date

2023-08

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Japanese

### Claims Relevant to Project

216 texts (72 human academic-psychology papers, 72 GPT-3.5, 72 GPT-4),
stylometric features (POS bigrams, particle bigrams, comma position,
function-word rates), Random Forest classifier, leave-one-out accuracy
100% on combined features (98.1% on function words alone). GPT-4 did not
close the gap to human stylometric patterns versus GPT-3.5 despite being
a larger/newer model.

### Methodology

Stylometric feature extraction and classification, peer-reviewed journal
methodology, transparent feature set.

### Limitations

Small sample (216 texts), single domain (academic psychology papers) —
generalization beyond that domain untested.

### Relevance

Strongest single-language non-English detection result found in the R05
pass; directly closes part of the KB-008 gap for Japanese; the
GPT-4-does-not-close-the-gap finding is relevant to R04 (temporal/model
evaluation).

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction)

### Reproducibility

Partial (methodology described; corpus availability not confirmed)

### Status

RELEVANT — peer-reviewed, methodologically transparent

---

## R-0058 — Detection of Texts Generated by LLMs in Portuguese (PT-Detect)

### Citation

Paes, Negrao, Silva, Junior, Luz, Silva; SBC ENIAC conference.

### Source

SBC ENIAC conference proceedings (exact URL not captured in this pass).

### Publication Date

2024/2025 (approximate)

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Portuguese

### Claims Relevant to Project

Dataset from Folha de São Paulo news (3,024 examples: human / AI-generated
/ AI-rewritten); tested LSTM, BERTimbau, BERTugues, mBERT, LLaMA-3.1-8B/
3.2-3B. Binary classification up to 98.18%, three-way (human/AI/
AI-rewritten) 97.7% accuracy; Portuguese-specialized models outperformed
multilingual ones; human texts averaged 30% longer than AI text.

### Methodology

Dedicated Portuguese-language dataset construction and multi-model
detection evaluation.

### Limitations

Single-domain (Brazilian news, one outlet); the "30% longer" finding is a
surface/length feature, not a deep linguistic one, and may not generalize
to other domains or be robust to length-normalization attacks.

### Relevance

Closes part of the KB-008 gap for Portuguese at the dedicated-study level
(beyond the benchmark-inclusion level already provided by R-0049).

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction)

### Reproducibility

Partial (methodology described, dataset availability not confirmed)

### Status

PARTIALLY_RELEVANT — single domain/outlet

---

## R-0059 — AI "News" Content Farms Are Easy to Make and Hard to Detect: A Case Study in Italian

### Citation

Puccetti, Rogers, Alzetta, Dell'Orletta, Esuli.

### Source

arXiv:2406.12128

### Publication Date

2024-06

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Italian

### Claims Relevant to Project

Fine-tuned LLaMA on 40K Italian news articles; human raters only 64%
accurate at spotting synthetic Italian news (vs 50% chance), Fleiss
κ=20.56% (low inter-rater agreement); DetectGPT (R-0003) reached ~80%
accuracy against the fine-tuned model; supervised classifiers needed
4K-8K labeled examples for 81-92% accuracy but collapsed below 56% with
only 2K samples. Authors' own conclusion: no practical method currently
exists for detecting synthetic news-like text "in the wild" for
closed-API models with unknown base LLM.

### Methodology

Fine-tuned-model construction, human-rater study, and classifier
evaluation with varying training-set sizes.

### Limitations

Single base model family (Llama), single domain (news).

### Relevance

An explicit, methodologically careful negative finding — directly
relevant to the project's own principle (RESEARCH-MAP.md §23, Negative
Results) that negative results are first-class research outputs. Closes
part of the KB-008 gap for Italian while simultaneously showing Italian
detection is currently unreliable in realistic conditions, not merely
"under-evidenced."

### Potential Project Impact

Research (R05), Scientific Specification (realistic capability-state
assignment for Italian should reflect this negative finding, not just the
existence of some evidence), Knowledge Backlog (KB-008 correction)

### Reproducibility

Partial (methodology described)

### Status

RELEVANT — explicit negative finding, methodologically careful

---

## R-0060 — From Perceptions to Evidence: Detecting AI-Generated Content in Turkish News Media with a Fine-Tuned BERT Classifier

### Citation

Ozdemir, University of Groningen.

### Source

arXiv:2602.13504

### Publication Date

2026-02

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Turkish

### Claims Relevant to Project

First computational Turkish AI-detection study per the author's own
framing; F1 97.08%, accuracy 97.92% on held-out test set from 3,600
articles across 3 outlets.

### Methodology

Fine-tuned BERT classifier on a purpose-built Turkish news dataset.

### Limitations

Single-author preprint; narrow dataset (3,600 articles, 3 outlets); the
author explicitly flags the small/narrow dataset as a limitation.

### Relevance

Closes part of the KB-008 gap for Turkish at the dedicated-study level,
though the evidence base remains narrow (single study, single domain).

### Potential Project Impact

Research (R05), Knowledge Backlog (KB-008 correction)

### Reproducibility

Unknown (dataset availability not confirmed)

### Status

PARTIALLY_RELEVANT — single narrow study

---

## R-0061 — Cross-linguistic Evaluation of AI-Generated Text Detection: A Comparative Study on English and Indonesian

### Citation

Yatheendra & Arabagatte, ShodhKosh: Journal of Visual and Performing
Arts, Vol 6 No 1.

### Source

ShodhKosh journal (low-tier, non-mainstream NLP/CS venue).

### Publication Date

2025

### Category

AI-DETECTION, MULTILINGUAL

### Languages

English, Indonesian

### Claims Relevant to Project

Claims higher detection accuracy for English than Indonesian, attributed
to "linguistic complexities and dataset bias" — qualitative claim only.

### Methodology

Not confirmed in this pass — publication venue is not a mainstream
NLP/CS outlet.

### Limitations

Non-mainstream venue; specific precision/recall/F1 numbers could not be
extracted; treat the qualitative claim only, cautiously, and do not cite
any numeric figure from this source.

### Relevance

A weak, unreplicated signal for Indonesian, superseded in evidentiary
weight by R-0046/R-0048 (benchmark-inclusion) for the "is there any
evidence" question, but the venue quality means this should not be relied
upon for any specific claim.

### Potential Project Impact

Research (R05) — low weight

### Reproducibility

Unknown

### Status

INCONCLUSIVE — low-tier venue, numbers not verifiable

---

## R-0062 — Is Multilingual LLM Watermarking Truly Multilingual? Scaling Robustness to 100+ Languages via Back-Translation (STEAM)

### Citation

Mohamed & Gubri.

### Source

arXiv:2510.18019 (also OpenReview/HuggingFace)

### Publication Date

2025-10 (revised 2026-03)

### Category

WATERMARKING, MULTILINGUAL, ADVERSARIAL-ROBUSTNESS

### Languages

Self-reported testing across "133 candidate languages"; exact per-language
breakdown not confirmed in this pass.

### Claims Relevant to Project

States that existing multilingual watermarking methods fail to remain
robust under translation attacks in medium- and low-resource languages,
attributed to tokenizer vocabularies containing too few full-word tokens
for semantic-clustering watermark approaches to work (subword
fragmentation). Proposes STEAM, a Bayesian-optimization back-translation
defense, reporting +0.23 AUC and +37% TPR@1%FPR improvement.

### Methodology

Large-scale multilingual watermark robustness evaluation plus a proposed
defense mechanism.

### Limitations

Author-reported figures, not yet independently replicated; the causal
mechanism claim (tokenizer fragmentation specifically) is not yet
independently confirmed by a second research group using the same causal
framing, though the outcome (non-Latin/low-resource languages show weaker
watermark robustness) is corroborated by R-0049 and R-0069's separate,
independent findings.

### Relevance

Already registered in the R02 pass as R-0044 (same finding, referenced as
"STEAM" there) — this entry supersedes/consolidates with R-0044 to avoid
registry duplication; R-0044 should be treated as the authoritative entry
for this source going forward, cross-referenced here.

### Potential Project Impact

Research (R02, R05), Knowledge Backlog (KB-008, KB-010)

### Reproducibility

Partial (methodology described)

### Status

SUPERSEDED — duplicate of R-0044, see R-0044 for the authoritative entry

---

## R-0063 — LUNA: Linguistics-Aware Non-Distortionary LLM Watermarking

### Citation

Park et al., ACL 2026.

### Source

arXiv:2606.00613

### Publication Date

2026

### Category

WATERMARKING, MULTILINGUAL

### Languages

English, Chinese, Korean, Japanese, German, Arabic.

### Claims Relevant to Project

Explicitly models linguistic typology in watermark design across
analytic (English), isolating/no-spacing (Chinese), agglutinative
(Korean), agglutinative/mixed-script (Japanese), fusional/V2-syntax
(German), and templatic/abjad (Arabic) languages. Finds Korean and German
show the widest "next-tag entropy spread" (0.244 / 0.229), used as a
proxy for how much grammatical latitude a language offers a watermark to
exploit.

### Methodology

Watermark design informed by typological linguistics; entropy-spread
measurement across 6 languages.

### Limitations

To-appear at ACL 2026 at time of check (peer-review outcome not yet fully
confirmed); only 6 languages tested; same author group as R-0064 (STELA)
— should not be treated as independent corroboration of that companion
paper.

### Relevance

First watermark-design (as opposed to detection) study to operationalize
morphological typology directly; relevant to R02 §3 (Watermark Taxonomy)
and §15 (Language/Script Dependence, in R05).

### Potential Project Impact

Research (R02, R05)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

PARTIALLY_RELEVANT — to-appear, narrow language set

### Update (2026-12-24, publication check)

Publisher record verified: "Linguistics-Aware Non-Distortionary LLM
Watermarking," Proceedings of the 2026 Conference on Empirical Methods in
Natural Language Processing, October 2026,
https://aclanthology.org/2026.emnlp-main.1203/, DOI
10.18653/2026.emnlp-main.1203. **Correction:** the venue is EMNLP 2026, not
ACL 2026 as written in the Citation and Limitations sections; the ACL 2026
paper of the same group is R-0064. This resolves the "to-appear" note.

---

## R-0064 — STELA: A Linguistics-Aware LLM Watermarking via Syntactic Predictability

### Citation

Park et al. (same author group as R-0063/LUNA).

### Source

arXiv:2510.13829

### Publication Date

2025

### Category

WATERMARKING, MULTILINGUAL

### Languages

English, Chinese, Korean.

### Claims Relevant to Project

Agglutinative Korean requires a larger POS n-gram context (k=4) than
English (k=2) to model "linguistic indeterminacy" for watermark
insertion; STELA reports best TPR@5%FPR/F1 for Chinese and Korean among
languages tested.

### Methodology

Watermark scheme parameterized by POS-context window size, tested across
3 languages.

### Limitations

Only 3 languages tested; same author group as R-0063 (LUNA) — treat as
one research program's converging findings, not two independent sources.

### Relevance

Corroborates (within the same research program) that morphological
typology materially affects watermark design parameters.

### Potential Project Impact

Research (R02, R05)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

PARTIALLY_RELEVANT — narrow language set, same-group as R-0063

### Update (2026-12-24, publication check)

Publisher record verified: "A Linguistics-Aware LLM Watermarking via
Syntactic Predictability," Proceedings of the 64th Annual Meeting of the
Association for Computational Linguistics (Volume 1: Long Papers), July
2026, https://aclanthology.org/2026.acl-long.2115/, DOI
10.18653/v1/2026.acl-long.2115. Peer review is confirmed. The languages
named in the published abstract are English, Chinese and Korean.

---

## R-0065 — Can Watermarks Survive Translation? On the Cross-lingual Consistency of Text Watermark for Large Language Models (CWRA / X-SIR)

### Citation

He, Zhou, Hao, Liu, Wang, Tu, Zhang, Wang; SJTU / Tencent AI Lab /
Tsinghua.

### Source

arXiv:2402.14007

### Publication Date

2024

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS, MULTILINGUAL

### Languages

Chinese used as the primary pivot-language example; full language list
beyond that not confirmed in this pass.

### Claims Relevant to Project

Introduces the Cross-lingual Watermark Removal Attack (CWRA); watermark
detection AUC drops from 0.95 to 0.67 under CWRA against KGW
(R-0001)/Unigram (R-0032)-style watermarks; proposed X-SIR defense
recovers to 0.88 (still short of baseline). Origin of the "X-SIR" defense
referenced by later papers (R-0066).

### Methodology

Cross-lingual translation-based watermark removal attack, tested against
statistical watermark families, plus a proposed semantic-invariant
defense.

### Limitations

Exact full language list beyond the Chinese pivot example not confirmed
in this pass.

### Relevance

Identifies translation-based watermark evasion as a distinct attack class
from monolingual paraphrasing (already documented in R-0039/R02 §37.2) —
this is a materially new finding for R02/R03 that was not captured in the
prior research pass.

### Potential Project Impact

Research (R02 §6-7 Robustness/Attack Models, R03 §25 Editing Evaluation),
Security

### Reproducibility

Partial (methodology described)

### Status

RELEVANT — introduces a new attack class not previously registered

---

## R-0066 — Uncovering the Hidden Threat of Text Watermarking from Users with Cross-Lingual Knowledge

### Citation

Al Ghanim, Xue, Hastuti, Zheng, Solihin, Lou; University of Central
Florida.

### Source

arXiv:2502.16699

### Publication Date

2025

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS, MULTILINGUAL

### Languages

English, Arabic, Chinese, Indonesian.

### Claims Relevant to Project

Tests 4 watermarking schemes (KGW/R-0001, Unigram/R-0032, EXP, XSIR)
across EN/AR/ZH/ID; distinguishes "symmetric" (pivot-language round-trip)
vs. "asymmetric" (translate-and-edit, modeling realistic non-adversarial
user behavior) attacks. KGW AUC fell as low as 0.55 for an Arabic→English
pair; Unigram as low as 0.57; XSIR showed pronounced vulnerability
specifically for Chinese and Arabic; translations into English survived
better than translations out of English; back-translation to the
original language partially restored watermark signal. Only source found
in this pass that explicitly includes Indonesian in a watermarking-
robustness experiment.

### Methodology

Controlled translation-attack evaluation (symmetric and asymmetric) across
4 watermark schemes and 4 languages.

### Limitations

Venue/peer-review status not confirmed from the fetch performed; only 4
languages tested.

### Relevance

Second independent source (alongside R-0065) documenting translation-based
watermark evasion as a distinct, materially significant attack class; the
directionality finding (into-English survives better than out-of-English)
is a novel, specific, and actionable finding for R02/R03.

### Potential Project Impact

Research (R02, R03, R05), Security

### Reproducibility

Partial (methodology described)

### Status

RELEVANT

### Update (2026-12-24, publication check)

Publisher record verified: "Evaluating the Robustness and Accuracy of Text
Watermarking Under Real-World Cross-Lingual Manipulations," Findings of the
Association for Computational Linguistics: EMNLP 2025, November 2025,
https://aclanthology.org/2025.findings-emnlp.390/, DOI
10.18653/v1/2025.findings-emnlp.390. This resolves the "venue not confirmed"
note. The title changed between versions: version 2 of arXiv:2502.16699
carries the published title, according to a search result (arXiv itself was
not reachable). This is the same work and not a new source.

---

## R-0067 — CLSA: Cross-Lingual Summarization as a Black-Box Watermark Removal Attack

### Citation

Ganesan (independent/NYU-affiliated single author).

### Source

arXiv:2510.24789

### Publication Date

2025-10

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS, MULTILINGUAL

### Languages

Amharic, Chinese, Hindi, Spanish, Swahili.

### Claims Relevant to Project

Three-stage pipeline (translate to pivot language → abstractive summarize
via mT5/XSum, 15-25% length → optional back-translate) collapses
watermark AUROC near chance: XSIR on Amharic 0.982→0.493, on Chinese
0.971→0.539, on Spanish 0.979→0.510; KGW on Spanish 0.976→0.584; for XSIR
specifically, CLSA drops AUROC from a 0.827 paraphrasing-baseline to
~0.53 (near chance).

### Methodology

Combined translation + abstractive summarization + optional
back-translation attack pipeline, tested against multiple watermark
schemes.

### Limitations

Single-author, non-institutional preprint, not peer-reviewed — extra
caution warranted; these are among the most dramatic numbers in the R05
pass and are entirely unreplicated. Treat magnitude as AUTHOR-REPORTED /
unverified until independently reproduced or peer-reviewed.

### Relevance

If corroborated, this would be an even stronger evasion result than
paraphrasing alone (R-0039) — but given the single-author,
non-peer-reviewed status, it should not be treated as more reliable than
R-0039 without independent replication.

### Potential Project Impact

Research (R02, R03), Knowledge Backlog (candidate for a KB entry flagging
this as needing replication before being relied upon)

### Reproducibility

Unknown (not independently reproduced)

### Status

INCONCLUSIVE — dramatic unreplicated findings from a single non-peer-
reviewed preprint

---

## R-0068 — ESPERANTO: Evaluating Synthesized Phrases to Enhance Robustness in AI Detection

### Citation

Ayoobi, Knab, Cheng, Pantoja, Alikhani, Flamant, Kim, Mukherjee; ACM
Hypertext & Social Media 2025.

### Source

arXiv:2409.14285

### Publication Date

2024-09 (ACM HT 2025 publication)

### Category

AI-DETECTION, ADVERSARIAL-ROBUSTNESS, MULTILINGUAL

### Claims Relevant to Project

Round-trip machine translation through multiple pivot languages, then
back to English, combined into a manipulated hybrid text, tested against
9 detectors (6 open-source, 3 proprietary) — significantly reduces
detector true-positive rate (exact magnitude not retrieved in this pass).
Their proposed countermeasure only degrades by 1.85% TPR under the same
attack. Released a 720,000-text, 8-LLM dataset.

### Methodology

Multi-pivot round-trip translation attack against 9 AI-text detectors,
peer-reviewed at ACM HT 2025.

### Limitations

Exact TPR-reduction magnitude and specific pivot-language list not
retrieved in this pass — follow-up direct read recommended.

### Relevance

A second, peer-reviewed confirmation that translation-based manipulation
degrades AI-text (not just watermark) detection specifically — extends
the translation-evasion finding from watermarking (R-0065, R-0066) to
plain AI-detection.

### Potential Project Impact

Research (R04 §25 Editing Evaluation, R05), Security

### Reproducibility

Available (dataset released)

### Status

RELEVANT

---

## R-0069 — Robustness Assessment and Enhancement of Text Watermarking for Google's SynthID

### Citation

Han, Li, Ni, Zulkernine.

### Source

arXiv:2508.20228

### Publication Date

2025-08

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS, MULTILINGUAL

### Languages

French, Italian, Chinese, Japanese.

### Claims Relevant to Project

Round-trip translation attack on Google's SynthID-Text (R-0014) across
FR/IT/ZH/JA; F1 drops to 0.711 for Chinese (worst) vs 0.819 for Japanese
(best), with French/Italian (Latin-script, Romance) staying comparatively
high. Proposes a "SynGuard" defense (+11.1% F1).

### Methodology

Round-trip translation attack against a specific, real, production-lineage
watermark scheme (SynthID-Text), across 4 languages.

### Limitations

No tokenizer-specific mechanism analysis; small language set (4); the
stated explanation for Japanese's comparatively strong performance
(round-trip translation "retains more original semantics") is about
translation quality, not directly about the tokenizer-fragmentation
mechanism claimed in R-0044/R-0062 — this creates an open tension (see
Relevance) rather than a clean corroboration.

### Relevance

Directly relevant since SynthID is the mechanism behind Anthropic's own
deployed watermarking (R-0042). Notably, Japanese performs *best* here
despite being treated as linguistically "hard" in R-0063/R-0064 (LUNA/
STELA) — this inconsistency between studies should be preserved as an
open tension per RESEARCH-MAP.md §22 (Contradictory Evidence), not
silently resolved.

### Potential Project Impact

Research (R02 §37.3 Real-World Deployment, R05), directly relevant given
this project's own tooling runs on Claude/SynthID-lineage watermarking

### Reproducibility

Partial (methodology described)

### Status

RELEVANT

---

## R-0070 — Can Professional Translators Identify Machine-Generated Text?

### Citation

Farrell.

### Source

arXiv:2601.15828

### Publication Date

2026-01

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Italian (source text), English (translator pool's working language pair).

### Claims Relevant to Project

Only 16.2% of 69 professional translators correctly identified
AI-generated Italian text; participants were often misled by grammatical
accuracy/emotional tone and sometimes preferred the AI-generated text;
more reliable (if still weak) cues were low burstiness, narrative
contradiction, and unexpected calques/syntactic transfer from English.

### Methodology

Human-evaluation study with a professional-translator participant pool.

### Limitations

Small sample (69 participants), single language pair (Italian/English).

### Relevance

Adjacent to (not directly about) automated detector evasion, but directly
relevant to the project's human-in-the-loop evaluation methodology (R07)
and to R05 §29 (Human Evaluation) — suggests professional linguistic
expertise alone is an unreliable detection signal.

### Potential Project Impact

Research (R05, R07 — human evaluation methodology)

### Reproducibility

Partial (methodology described)

### Status

PARTIALLY_RELEVANT — small sample, single language pair

---

## R-0071 — Tokenization Standards for Linguistic Integrity: Turkish as a Benchmark

### Citation

Bayram, Fincan, Gümüş, Karakaş, Diri, Yıldırım.

### Source

arXiv:2502.07057

### Publication Date

2025-02

### Category

MULTILINGUAL, OTHER

### Languages

Turkish

### Claims Relevant to Project

Naive tokenizers fragment Turkish agglutinative words into morphologically
meaningless pieces (e.g., "evlerimizden" → ["e","vl","er","imizd","en"]);
introduces %TR (valid-Turkish-word token ratio) and %Pure metrics; %TR
correlates more strongly with downstream MMLU performance (r=0.90) than
generic token purity (r=0.68).

### Methodology

Tokenizer evaluation and new metric proposal for Turkish morphological
integrity.

### Limitations

Does not discuss watermarking or AI detection at all — a pure
tokenization/morphology background paper. Its relevance to this project
is indirect (mechanistic background for why Turkish tokenization could
matter to watermarking/detection), not a direct finding about either.

### Relevance

Background evidence supporting the general tokenizer-fragmentation
mechanism claimed in R-0044/R-0062, specifically for Turkish — but does
not itself test watermarking or detection, so should not be cited as
detection/watermarking evidence, only as tokenization background.

### Potential Project Impact

Research (R05) — background only

### Reproducibility

Available (methodology and metrics described)

### Status

PARTIALLY_RELEVANT — background/tokenization-only, not direct
detection/watermarking evidence

---

## R-0072 — Code-Mixing and Code-Switching for Text in the LLM Era: A Playbook of Models, Data, Evaluation, and Open Problems

### Citation

Gupta, Jayarao, Varshney, Dwivedi; ASU/CMU.

### Source

arXiv:2602.11181

### Publication Date

2026-05

### Category

MULTILINGUAL, OTHER

### Claims Relevant to Project

Comprehensive, recent survey of code-mixing/code-switching in the LLM
era; explicitly does not cover AI-generated-text detection or
watermarking for code-switched/mixed-language text at all — its scope is
generation, prompting, training, evaluation, and safety/red-teaming
(code-switching as a jailbreak vector, not as a detection/watermarking
target).

### Methodology

Survey/playbook of existing literature.

### Limitations

Survey scope, not primary data; the absence-of-coverage finding is
inferred from the survey's stated scope, not from an exhaustive
independent search of the entire field.

### Relevance

Read as reasonably strong secondary confirmation that, as of a
comprehensive May-2026 survey, code-switching detection/watermarking
remains a genuine open gap in the field — not merely something this
project's own searches failed to find.

### Potential Project Impact

Research (R05 §40-41 Mixed-Language Text/Code-Switching), Knowledge
Backlog (candidate gap entry)

### Reproducibility

Not applicable (survey)

### Status

RELEVANT — confirms a research gap, not a finding

---

## R-0073 — Predicting the Authenticity of Code-Switched Text Generated by A Large Language Model

### Citation

Unknown (title only; DTIC-indexed technical report).

### Source

apps.dtic.mil/sti/html/trecms/AD1224699 (US Defense Technical Information
Center mirror)

### Publication Date

Unknown

### Category

MULTILINGUAL, OTHER

### Claims Relevant to Project

Title suggests direct relevance to code-switched-text authenticity
prediction — potentially the only source found on this exact topic.

### Methodology

Unknown — content could not be retrieved (403 error on 2 fetch attempts).

### Limitations

Authors, venue, date, methodology, and results are all unconfirmed.
Existence of a real, indexed technical-report title is confirmed; content
is entirely UNVERIFIED.

### Relevance

Flagged as a lead requiring manual retrieval, not as a usable citation —
should not be relied upon for any claim until its content is obtained
and read.

### Potential Project Impact

Research (R05) — pending manual retrieval

### Reproducibility

Unknown

### Status

UNREVIEWED — content not retrievable in this pass, manual follow-up
required

---

## R-0074 — Detector-Evasive LLM Paraphrasing via Constrained Policy Optimization (DEPO)

### Citation

Wang, Shen, Bu, Zou.

### Source

arXiv:2606.00392

### Publication Date

2026-05

### Category

ADVERSARIAL-ROBUSTNESS, TEXT-TRANSFORMATION

### Claims Relevant to Project

Frames detector evasion as a Constrained MDP: evasion is the primary
optimization objective, semantic preservation (BERTScore F1) is an
explicit constraint (τ_sem = 0.85), solved via Lagrangian primal-dual
optimization rather than edit-distance minimization. Reports ASR@1%FPR =
0.957 at semantic reward 0.857. Shows linear-scalarization baselines
(weights 0.1-0.5) fail to satisfy the semantic constraint, motivating the
constrained-optimization framing over naive weighted trade-offs.

### Limitations

Single reported operating point, not a full swept trade-off curve;
preprint, not independently reviewed or replicated.

### Relevance

The clearest example found of a detector-evasion paper treating
minimality/preservation as a hard constraint rather than a soft
trade-off term — directly relevant to R06 §4-5 (Minimality,
Transformation Magnitude).

### Potential Project Impact

Research (R06), Scientific Specification (minimality methodology)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

### Update (2026-12-24, publication check)

Publisher record verified: "Detector-Evasive LLM Paraphrasing via
Constrained Policy Optimization," Findings of the Association for
Computational Linguistics: EMNLP 2026, October 2026,
https://aclanthology.org/2026.findings-emnlp.1361/, DOI
10.18653/2026.findings-emnlp.1361. This resolves the "preprint, not
independently reviewed" note as regards peer review; replication is still
missing.

---

## R-0075 — The Mark Fades: Adaptive Evolutionary Paraphrase-based Attack against LLM Watermarks

### Citation

Zhao, Zhao, Zhang, Wei, Li; Findings of ACL 2026.

### Source

Findings of ACL 2026 (exact arXiv ID not captured in this pass).

### Publication Date

2026-07 (approximate)

### Category

ADVERSARIAL-ROBUSTNESS, WATERMARKING, TEXT-TRANSFORMATION

### Claims Relevant to Project

Explicitly formulates watermark removal as a constrained multi-objective
optimization problem, solved with a genetic algorithm navigating an
actual Pareto front. Near-100% attack success rate while holding
BERTScore 0.73-0.77 at moderate settings, versus ~97% ASR but BERTScore
collapsing to 0.56 at an aggressive 80%-deletion setting. Parameterizes
attack strength directly as a deletion percentage, functioning as an
explicit edit-size knob with measured quality cost.

### Methodology

Genetic-algorithm-based Pareto optimization of paraphrase attacks against
LLM watermarks, peer-reviewed (Findings of ACL).

### Limitations

Findings-track (not main-track) publication; single benchmark setup,
generalization to other watermark schemes not confirmed in this pass.

### Relevance

The strongest, most directly on-point source found for R06 §20 (Pareto
Analysis) — a real, peer-reviewed, quantified trade-off curve between
evasion success and quality preservation. Also directly extends R02
§37.2's paraphrasing-evasion finding (R-0039) with an explicit
quality-cost dimension not previously captured.

### Potential Project Impact

Research (R02 §20 Pareto Analysis in R06, R02 §6-7 Robustness), Scientific
Specification

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

### Update (2026-12-24, publication check)

Publisher record verified: "The Mark Fades: Adaptive Evolutionary
Paraphrase-based Attack against LLM Watermarks," Findings of the Association
for Computational Linguistics: ACL 2026, July 2026,
https://aclanthology.org/2026.findings-acl.459/, DOI
10.18653/v1/2026.findings-acl.459. Bibliographic record now captured. The
published abstract reports "over 90%" attack success, while this entry says
"near-100%" at moderate settings: both are preserved, to be checked in the
full text.

---

## R-0076 — StealthRL: Reinforcement Learning Paraphrase Attacks for Multi-Detector Evasion of AI-Text Detectors

### Citation

Ranganath, Ramesh.

### Source

arXiv:2602.08934

### Publication Date

2026-03

### Category

ADVERSARIAL-ROBUSTNESS, TEXT-TRANSFORMATION

### Claims Relevant to Project

Three-method trade-off comparison: simple paraphrase baseline (0.974
E5 cosine similarity / 0.716 mean ASR) vs. StealthRL (0.901 similarity /
0.976 ASR) vs. adversarial paraphrasing (0.973 similarity / 0.783 ASR) —
authors explicitly acknowledge StealthRL "pays a noticeable fidelity
cost" for its evasion gains. Uses both an E5 embedding cosine-similarity
metric and an LLM-as-judge (GPT-5-nano) dual Likert scale; the two metrics
diverge substantially in absolute terms (embedding similarity 0.901 vs.
LLM-judge semantic-similarity rating 2.64/5) on the same outputs.
Explicitly scoped as single-shot only, "no iterative refinement."

### Methodology

RL-trained paraphrase attack evaluated against multiple detectors, with
both embedding-based and LLM-judge preservation metrics reported side by
side.

### Limitations

Small, single-paper LLM-judge protocol, not independently validated;
preprint.

### Relevance

Documents metric heterogeneity directly: the same system scores very
differently on embedding-cosine vs. LLM-as-judge preservation metrics —
relevant to R06 §27 (Metric Diversity) as concrete evidence that "no
single similarity metric should define preservation universally" is not
just a design principle but an observed empirical pattern.

### Potential Project Impact

Research (R06 §27 Metric Diversity, §51-52 Detector/Watermark Response)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

---

## R-0077 — PADBen: A Comprehensive Benchmark for Evaluating AI Text Detectors Against Paraphrase Attacks

### Citation

Zha, Min, Shanu.

### Source

arXiv:2511.00416

### Publication Date

2025-11

### Category

ADVERSARIAL-ROBUSTNESS, EVALUATION

### Claims Relevant to Project

Only benchmark found that explicitly measures iteration-count effects on
paraphrase drift: single vs. triple rounds of LLM paraphrasing; BGE-M3
embedding cosine distance for human-text paraphrases increases from 0.085
to 0.134 across iterations ("progressive drift"). Coins the concept of an
"intermediate laundering region" — semantic displacement with preserved
generation-pattern signal.

### Limitations

Only 3 rounds tested; embedding-distance metric only, no
factuality/entity-specific measurement.

### Relevance

Directly relevant to R06 §32 (Repeated Transformation) — the clearest
quantified evidence found that repeated transformation accumulates
measurable drift, though the horizon tested (3 rounds) is short.

### Potential Project Impact

Research (R06 §32 Repeated Transformation)

### Reproducibility

Unknown (benchmark availability not confirmed in this pass)

### Status

RELEVANT

---

## R-0078 — From "May" to "Is": Certainty Distortion in Language Model Rewriting

### Citation

Belem, Wu, Yao, Steyvers, Singh, Smyth.

### Source

arXiv:2606.07951

### Publication Date

2026-06

### Category

TEXT-TRANSFORMATION, SEMANTIC-PRESERVATION

### Claims Relevant to Project

Measures certainty/hedging distortion during LLM rewriting, explicitly
separated from factuality/hallucination as a distinct axis. Distortion
affects 30-75% of outputs depending on task/model; models inflate
certainty 1.5-2x more often than they deflate it; domain-dependent rates
of 37-75% (scientific) vs 12-38% (medical) for single-pass rewriting.
Using 5-iteration rewriting chains: scientific-domain distortion mostly
occurs after the first rewrite then plateaus, while medical-domain
certainty inflation compounds progressively across all 5 iterations
(Claude 4.5: 20%→40% certainty inflation from iteration 1 to 5). Explicitly
frames this as a "broken telephone effect."

### Limitations

Domain-dependent findings limited to scientific and medical domains only;
explicitly scoped as separate from factuality/hallucination — does not
itself measure factual accuracy.

### Relevance

The most rigorous iterative-transformation-drift evidence found in this
pass, and a materially new preservation dimension (epistemic
certainty/hedging) not explicitly named in R06 §3's preservation
dimension list. Directly relevant to R06 §32 (Repeated Transformation)
and suggests R06 §3 should eventually consider certainty/hedging as a
distinct preservation dimension alongside factual and semantic
preservation — a candidate for a knowledge-backlog entry rather than an
immediate specification change.

### Potential Project Impact

Research (R06 §3, §32), Scientific Specification (candidate new
preservation dimension)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

### Update (2026-12-24, publication check)

Publisher record verified: "From 'May' to 'Is': Certainty Distortion in
Language Model Rewriting," Proceedings of the 2026 Conference on Empirical
Methods in Natural Language Processing, October 2026,
https://aclanthology.org/2026.emnlp-main.931/, DOI
10.18653/2026.emnlp-main.931. Peer review is confirmed. The abstract
confirms the 1.5-2x asymmetry and the increase from 20% to 40% over five
iterations in the medical domain. It adds that prompt-based interventions
reduce the distortion without eliminating it.

---

## R-0079 — Understanding the Effects of Human-written Paraphrases in LLM-generated Text Detection

### Citation

Lau, Zubiaga; Queen Mary University of London.

### Source

ScienceDirect record (exact venue/date not fully confirmed in this pass).

### Publication Date

2024/2025 (approximate, not confirmed)

### Category

ADVERSARIAL-ROBUSTNESS, TEXT-TRANSFORMATION

### Claims Relevant to Project

Illustrative example: DIPPER (R-0024) transforms a precise financial
figure ("$1.1218") inconsistently across successive paraphrase rounds in
a financial-text example — the clearest evidence found of numeric drift
under plain, non-watermark paraphrasing, paralleling the project's
already-documented watermark-driven numeric-drift concern (R-0041).
Finds human-paraphrase-augmented detection especially effective under
recursive paraphrasing attacks, implying multi-round paraphrasing is a
recognized harder regime.

### Limitations

The numeric-drift finding is a single illustrative example in the
source's own tables, not a systematically quantified accuracy rate;
exact venue/date not independently confirmed in this pass.

### Relevance

Directly relevant to R06 §8 (Numerical Preservation) — parallel evidence
that numeric drift under transformation is not specific to
watermark-driven token substitution but occurs under plain paraphrasing
too, though the evidence here remains anecdotal rather than systematic.

### Potential Project Impact

Research (R06 §8 Numerical Preservation), Knowledge Backlog (candidate
gap: no systematic numeric/entity preservation study found)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

PARTIALLY_RELEVANT — illustrative example, not a systematic study; venue
unconfirmed

---

## R-0080 — TAROT: Task-Oriented Authorship Obfuscation Using Policy Optimization Methods

### Citation

Loiseau, Sileo, Riquet, Meyer, Tommasi.

### Source

arXiv:2407.21630

### Publication Date

2024-07

### Category

TEXT-TRANSFORMATION, ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Explicit obfuscation-vs-preservation trade-off table (IMDb-10): TAROT-DPO
(BLEU 10.77, METEOR 30.04, BERTScore 80.56) prioritizes obfuscation
strength at a content-preservation cost; TAROT-PPO (BLEU 20.77, METEOR
37.93, BERTScore 84.50) prioritizes preservation. Also uses GTE cosine
similarity, CoLA grammaticality, and downstream-classification utility as
complementary evaluation axes.

### Methodology

RL-policy-optimization-based authorship obfuscation with multi-metric
trade-off evaluation.

### Limitations

Single dataset (IMDb-10); GTE/CoLA/downstream-utility metrics not
cross-validated against human judgment in the excerpt reviewed.

### Relevance

Confirms, alongside R-0074/R-0075/R-0076, a cross-paper pattern: RL/
preference-optimization method choice (DPO vs. PPO) measurably shifts the
operating point on the evasion-vs-preservation trade-off — relevant to
R06 §20 (Pareto Analysis) and §54 (Objective Conflict).

### Potential Project Impact

Research (R06 §14 Stylistic Preservation, §20 Pareto Analysis)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

---

## R-0081 — StyleRemix: Interpretable Authorship Obfuscation via Distillation and Perturbation of Style Elements

### Citation

Fisher, Hallinan, Lu, Gordon, Harchaoui, Choi.

### Source

arXiv:2408.15666

### Publication Date

2024-08

### Category

TEXT-TRANSFORMATION

### Claims Relevant to Project

Interpretable authorship obfuscation via LoRA-based perturbation of
individual style axes (e.g., formality, length); claims both automatic
and human evaluation were used and reports outperforming SOTA baselines.

### Limitations

Specific trade-off numbers could not be retrieved from the accessible
excerpt in this pass — existence and topical relevance confirmed, figures
are not; requires a follow-up full-PDF fetch before any number is cited.

### Relevance

Topically on-point for R06 §14 (Stylistic Preservation) once specific
figures are verified.

### Potential Project Impact

Research (R06 §14) — pending verification

### Reproducibility

Unknown

### Status

UNREVIEWED — existence/claims only, figures require follow-up

---

## R-0082 — Towards Human Understanding of Paraphrase Types in Large Language Models

### Citation

Meier, Wahle, Ruas, Gipp; COLING 2025.

### Source

arXiv:2407.02302

### Publication Date

2025-01

### Category

EVALUATION, TEXT-TRANSFORMATION

### Claims Relevant to Project

Two-phase human evaluation protocol: Phase 1 binary correctness
classification of paraphrase type; Phase 2 best-worst-scaling preference
ranking (400 preference annotations across 80 ranking lists). Automatic
"success" and human preference diverge — Chain-of-Thought generations
were relatively successful by the correctness metric yet ranked lower by
human annotators than other methods.

### Methodology

Two-phase human-annotation protocol (correctness classification +
best-worst scaling), peer-reviewed (COLING).

### Limitations

Small annotation pool (80 ranking lists); protocol not compared against
alternative (pairwise/absolute) protocols within the same paper.

### Relevance

Directly relevant to R06 §23-26 (Human Evaluation, Pairwise/Absolute
Evaluation); the automatic-vs-human divergence finding is a concrete
caution against relying solely on automated metrics for paraphrase
quality (R06 §22, Automated Evaluation).

### Potential Project Impact

Research (R06 §22-26 Evaluation Methodology)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

---

## R-0083 — Do Text Simplification Systems Preserve Meaning? A Human Evaluation via Reading Comprehension

### Citation

Agrawal, Carpuat; TACL.

### Source

arXiv:2312.10126

### Publication Date

~2023

### Category

EVALUATION, SEMANTIC-PRESERVATION

### Claims Relevant to Project

Extrinsic, task-based evaluation protocol (reading-comprehension
multiple-choice with an "unanswerable" option) rather than direct
Likert/pairwise text rating; 112 Prolific participants, OneStopQA-derived
passages. Best system (MUSS-SUP) left 14% of questions unanswerable,
worst system (KIS) left ~79.5% unanswerable (20.5% answerable); human
baseline ~78% answerable.

### Methodology

Extrinsic reading-comprehension human-evaluation protocol, peer-reviewed
(TACL).

### Limitations

Text-simplification domain, not paraphrase/detector-evasion specifically;
the extrinsic protocol may not transfer directly to evasion-quality
assessment without adaptation.

### Relevance

A distinct methodological family from preference-ranking approaches
(R-0082) — content deletion/omission as the dominant meaning-loss
mechanism is directly relevant to R06 §44 (Omission Detection) and §21
(Failure Modes).

### Potential Project Impact

Research (R06 §21 Failure Modes, §23-26 Evaluation Methodology)

### Reproducibility

Available (methodology described, OneStopQA-derived)

### Status

RELEVANT

---

## R-0084 — How Good is Post-Hoc Watermarking With Language Model Rephrasing?

### Citation

Fernandez et al.; Meta FAIR.

### Source

arXiv (2025; exact ID not captured in this pass).

### Publication Date

2025

### Category

WATERMARKING, TEXT-TRANSFORMATION

### Claims Relevant to Project

Reports a quality-detectability Pareto frontier for watermark-embedding
rephrasing (the embedding side, not evasion/removal): "no method achieves
both high pass@1 and high TPR simultaneously" for code watermarking.

### Limitations

Industry-affiliated authors (Meta FAIR) — treat with the usual
VENDOR-adjacent caution despite being a research preprint; code-domain
specific, not prose text.

### Relevance

Adjacent corroboration that Pareto framing is the field's standard
analytical convention for watermark quality-vs-detectability trade-offs,
on the embedding side rather than the evasion side covered by
R-0074/R-0075.

### Potential Project Impact

Research (R02, R06 §20 Pareto Analysis)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

PARTIALLY_RELEVANT — industry-affiliated, code-domain, embedding-side not
evasion-side

---

## R-0085 — Established Summarization Factuality-Metric Toolkit (FactCC, SummaC, QAFactEval, AlignScore)

### Citation

Multiple: Kryscinski et al. (FactCC); Laban et al. (SummaC); Fabbri et
al., NAACL 2022 (QAFactEval, arXiv:2112.08542); Zha et al., ACL 2023
(AlignScore).

### Source

Multiple peer-reviewed papers; corroborated via ACL Anthology, GitHub,
and survey articles.

### Category

SEMANTIC-PRESERVATION, EVALUATION

### Claims Relevant to Project

These are established, peer-reviewed automatic factual-consistency
metrics for summarization. Their existence and general acceptance in
summarization research is well-corroborated (EVIDENCE tier).

### Limitations

**No evidence found** in this pass of any of these metrics — or an
LLM-as-judge factuality protocol — being applied specifically to
detector-evasion or watermark-removal paraphrasing. This is a confirmed
gap, not an oversight: the toolkit exists and is mature for
summarization, but a bridging study to the evasion/transformation use
case this project cares about has not been found.

### Relevance

Directly relevant to R06 §7 (Factual Preservation) and §41 (Factual
Consistency) — these metrics are candidates for the project's own
methodology once it needs to measure factual preservation, but should not
be assumed to transfer to the evasion/transformation domain without
validation.

### Potential Project Impact

Research (R06 §7, §41), Scientific Specification (candidate factual-
preservation metric family, pending validation), Knowledge Backlog
(candidate gap entry)

### Reproducibility

Available (all four tools are open-source)

### Status

PARTIALLY_RELEVANT — established for summarization, unvalidated for this
project's use case

---

## R-0086 — Heads We Win, Tails You Lose: AI Detectors in Education

### Citation

Bassett, Bradshaw, Bornsztejn, Hogg, Murdoch, Pearce, Webber; Journal of
Higher Education Policy and Management.

### Source

Journal of Higher Education Policy and Management (peer-reviewed,
published online); also OSF/EdArXiv preprint.

### Publication Date

2026-01-29

### Category

AI-DETECTION, EVALUATION

### Claims Relevant to Project

Formal base-rate (Bayes'-theorem) argument: for the same detector false-
positive rate, the probability the detector is correct when it flags a
document depends heavily on the (unknown, typically low) real-world
prevalence of AI-generated submissions — worked example: 97.5% correct
if 300 of a population are AI-generated vs. 47.6% correct if only 10 are.
Argues FPR/accuracy alone is meaningless without the base rate, and that
ground truth is fundamentally unverifiable in most deployment settings.

### Methodology

Analytic (Bayes'-theorem-based) argument with a worked numerical example,
not an empirical multi-detector test.

### Limitations

Argument is analytic, not empirical; education-policy framing rather than
a pure statistics paper.

### Relevance

Directly relevant to R07 §64 (Class Imbalance) and §35 (Statistical vs
Practical Significance) — a formal articulation of why this project's own
principle (favor conservative false-positive behavior over aggregate
accuracy, SPECIFICATION-MAP.md §25-26) is not merely a preference but a
mathematical necessity given unknown deployment prevalence.

### Potential Project Impact

Research (R07 §64), Scientific Specification §25-26, Certification (no
accuracy claim should be presented without prevalence context)

### Reproducibility

Available (argument is analytic/reproducible)

### Status

RELEVANT

---

## R-0087 — Contamination in Generated Text Detection Benchmarks

### Citation

Dingfelder & Riess; FAU Erlangen-Nürnberg.

### Source

arXiv:2511.09200

### Publication Date

2025-11

### Category

EVALUATION, AI-DETECTION

### Claims Relevant to Project

The widely-used DetectRL benchmark contains systematic generation-
artifact contamination: ~98.5% of its Claude-generated texts carry
simplistic formulaic markers (refusal boilerplate, "Here is..." openers
in 94.7%), which detectors trained on it learn as shortcuts. Prefixing
human text with such a marker caused 87.9% misclassification as AI by a
detector trained on uncleaned data, vs. 2.9% after a data-cleaning
intervention.

### Methodology

Direct analysis of a published benchmark's generated-text artifacts, plus
a controlled spoofing experiment. **Update (2026-08-24, R08 literature
pass):** methodology further confirmed as regex/pattern-matching for
boilerplate detection combined with SHAP explainability attribution and
adversarial spoofing; a second reported figure from the same paper:
injecting a trigger phrase collapsed classification accuracy on human
text from 99.9% to 12.1% (a distinct experimental condition from the
87.9%-misclassification figure above, not a contradiction). The paper
recommends source-level data cleansing, multi-stage LLM-assisted
verification, and benchmark regeneration with current models.

### Limitations

Single benchmark (DetectRL) studied; not shown to generalize to other
benchmarks; note the arXiv listing's title field is corrupted by an
apparent LLM-generation artifact — verify via the PDF directly, not the
abstract page title.

### Relevance

Directly relevant to R07 §29-30 (Test Set Leakage, Benchmark Reuse) —
concrete evidence of a benchmark-artifact contamination failure mode
distinct from classic train/test leakage but arguably more damaging,
since it teaches detectors a spurious shortcut rather than merely
inflating a score.

### Potential Project Impact

Research (R07 §29-30, R08 — benchmark validity criteria)

### Reproducibility

Available (methodology and benchmark are public)

### Status

RELEVANT

---

## R-0088 — ARB: A Matched Authorship-Rewriting Benchmark Dataset for AI-Text Detector Evaluation

### Citation

Perrone & Romano.

### Source

arXiv:2607.29539

### Publication Date

2026-07

### Category

EVALUATION, AI-DETECTION

### Claims Relevant to Project

Standard human-vs-LLM benchmarks don't cover the realistic case of
LLM-revised (not fully generated) human text; detection rates drop 60-78
percentage points on this condition vs. the standard benchmark condition.

### Methodology

New matched benchmark construction (authorship-rewriting pairs) plus
detector re-evaluation on it.

### Limitations

Very recent preprint, single-lab, not yet independently corroborated.

### Relevance

Directly relevant to R04 §7 (Hybrid Text) and R07 §27 (Distribution
Shift) — quantifies how much a realistic-but-underrepresented condition
(human text revised by AI) degrades detector performance relative to the
standard benchmark condition.

### Update (2026-08-24, R08 literature pass)

License confirmed: **Apache License 2.0** for the assembled ARB
artifact, stated explicitly in the paper. Notably, the paper also
explicitly discloses per-source-corpus licensing status for its human-text
inputs (XSum undeclared license; WritingPrompts MIT; OpenWebText CC0)
with a disclaimer that "downstream users remain responsible for" those
source terms — a directly citable, primary-source example of the
inherited/unclear-licensing problem relevant to Q-007. The paper's own
automated QA reports **0.01% exact duplicates** (~2 of 23,400 samples)
and **0.67%** of generated texts flagged as too-short/non-English —
both explicitly **retained rather than silently dropped**, a
transparency-over-silent-curation practice worth noting for R08 §58
(Dataset Quality Checks). No near-duplicate (MinHash/LSH-style) detection
is described, only exact-match.

### Potential Project Impact

Research (R04 §7, R07 §27, R08 — benchmark construct validity, licensing,
quality-check practice), Open Questions (Q-007)

### Reproducibility

Unknown (dataset availability not confirmed in this pass)

### Status

RELEVANT

---

## R-0089 — Why AI-Generated Text Detection Fails: Evidence from Explainable AI Beyond Benchmark Accuracy

### Citation

Pudasaini, Miralles-Pechuán, Lillis, Llorens Salvador.

### Source

arXiv:2603.23146

### Publication Date

2026-04 (v2)

### Category

AI-DETECTION, EVALUATION

### Claims Relevant to Project

A detector with F1=0.9734 on the PAN-CLEF leaderboard fails substantially
under cross-domain and cross-generator evaluation; SHAP analysis shows
the model exploited dataset-specific artifacts rather than genuine
authorship signal.

### Methodology

Leaderboard-benchmark re-evaluation under cross-domain/cross-generator
conditions, with SHAP-based explainability analysis of what the model
actually learned.

### Limitations

Preprint; specific to the models/datasets tested (PAN-CLEF, COLING,
Ghostbuster).

### Relevance

**Resolves KB-009's item 4** (this paper was previously confirmed to
exist but its content could not be extracted during the R04 pass) — now
fully read and registered. Directly parallels R-0087's finding: a
leaderboard-competitive score does not reflect generalizable detection,
reinforcing R07 §29-30's concern about benchmark-dependent conclusions.

### Potential Project Impact

Research (R07 §27-30), Knowledge Backlog (KB-009 partial resolution)

### Reproducibility

Available (methodology described)

### Status

RELEVANT

---

## R-0090 — Who Wrote This? Evaluating the Reliability of AI Detection Tools in Higher Education

### Citation

Van Vlasselaer, Van Droogenbroeck, Spruyt; International Journal for
Educational Integrity, 22:16.

### Source

International Journal for Educational Integrity (peer-reviewed).

### Publication Date

2026-06-29

### Category

AI-DETECTION, EVALUATION

### Claims Relevant to Project

Independent 4-tool test (GPTZero, Pangram, Copyleaks, Turnitin) on 160
ground-truthed documents: Turnitin showed 100% false-negative rate on
fully-AI-generated papers; large cross-tool disagreement; confidence-
score outputs inconsistently calibrated across tools (Turnitin ~0% on
known-AI text, GPTZero median <20%, Pangram median closest to the true
100% value).

### Methodology

Independent (non-vendor) multi-tool comparison on a ground-truthed
document set, peer-reviewed.

### Limitations

Single study, 160 documents, 4 tools; results may not generalize to other
tool versions/time periods given rapid tool updates — a general
limitation of any cloud-detector evaluation (R03 §17, Detector Drift).

### Relevance

A new (2026), independent, peer-reviewed corroboration of the pattern
already documented by Weber-Wulff et al. (R-0012) — vendor-claimed
accuracy does not hold up uniformly under independent testing — with
different tools and a direct calibration-failure finding (R07 §67).

### Potential Project Impact

Research (R03 §16-18 Cloud/External Detectors, R07 §67 Calibration)

### Reproducibility

Partial (methodology described, document set availability not confirmed)

### Status

RELEVANT

---

## R-0091 — Spotlights and Blindspots: Evaluating Machine-Generated Text Detection

### Citation

Stowe & Patil.

### Source

arXiv:2604.16607

### Publication Date

2026-04

### Category

AI-DETECTION, EVALUATION

### Claims Relevant to Project

15 detection models evaluated across 7 test sets and 3 human-written
datasets: high variance in model rankings depending on dataset/metric
choice; no single system dominates across conditions; performance
representation is critically linked to dataset and metric choices "often
assumed or overlooked."

### Methodology

Large-scale cross-model, cross-dataset, cross-metric re-evaluation.

### Limitations

Preprint, not yet confirmed peer-reviewed at time of this pass.

### Relevance

Empirical demonstration (not just an assertion) of R07 §27's concern
(Distribution Shift) and directly supports R03 §19 (Detector Coverage) —
published detector rankings are unreliable across conditions, not merely
theoretically vulnerable to this.

### Potential Project Impact

Research (R03 §19, R07 §27, R08 — benchmark/metric standardization)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

RELEVANT

### Update (2026-12-24, publication check)

Publisher record verified: "Spotlights and Blindspots: Evaluating
Machine-Generated Text Detection," Proceedings of the Fifteenth Language
Resources and Evaluation Conference, May 2026,
https://aclanthology.org/2026.lrec-1.329/, DOI 10.63317/3mzmq2zqni35. This
resolves the "preprint" note in the Limitations section.

---

## R-0092 — A Survey on LLM-Generated Text Detection: Necessity, Methods, and Future Directions

### Citation

Wu, Yang, Zhan, Yuan, Chao, Wong; Computational Linguistics (MIT Press),
Vol. 51, No. 1.

### Source

Computational Linguistics journal (peer-reviewed).

### Publication Date

2024-11 (accepted)

### Category

AI-DETECTION, EVALUATION

### Claims Relevant to Project

Names "lack of robust evaluation framework" as a top field challenge;
documents that published studies use inconsistent metrics (accuracy,
precision, recall, FPR, TNR, FNR, F1, AUROC) without a standardized
convention, making cross-paper comparison unreliable.

### Methodology

Peer-reviewed survey of the AI-text-detection field.

### Limitations

Survey-level claim (documents the pattern) rather than a new empirical
measurement of the fragmentation's magnitude.

### Relevance

A citable, peer-reviewed, leading-venue statement of the "benchmark
fragmentation" problem — directly relevant to R07 §4 (Primary Metrics)
and the project's own need to fix a metric convention before comparing
results across its own experiments.

### Potential Project Impact

Research (R07 §4, §78 Research Outputs — metric-definition standardization)

### Reproducibility

Not applicable (survey)

### Status

RELEVANT

---

## R-0093 — A Statistical Framework of Watermarks for Large Language Models: Pivot, Detection Efficiency and Optimal Rules

### Citation

Li, Ruan, Wang, Long, Su; Annals of Statistics, Vol. 53(1), pp. 322-351.

### Source

Annals of Statistics (top peer-reviewed statistics journal); arXiv:2404.01245

### Publication Date

2025-02 (published; submitted 2024-04)

### Category

WATERMARKING, EVALUATION

### Claims Relevant to Project

Frames watermark detection as formal hypothesis testing; gives a
pivotal-statistic-based method for explicit false-positive-rate control;
derives a closed-form asymptotic false-negative rate; reduces optimal-
detection-rule selection to a minimax program. Reportedly applied
including to a watermark "internally implemented at OpenAI."

### Methodology

Rigorous statistical-theory development in a top statistics venue.

### Limitations

Primarily theoretical; empirical validation against real deployed
watermarks only partially described in the material reviewed in this
pass.

### Relevance

Strongest-tier evidence (top statistics journal, not an ML venue) that
genuine peer-reviewed statistical-guarantee work exists for watermark
detection beyond the Kirchenbauer/Three-Bricks lineage already
registered (R-0001, R-0037) — directly relevant to R07 §14-20
(Hypothesis Testing through Statistical Assumptions) and R03 §12
(Statistical Significance).

### Potential Project Impact

Research (R02, R03 §12, R07 §14-20)

### Reproducibility

Available (theoretical framework, described methodology)

### Status

RELEVANT

---

## R-0094 — Towards Anytime-Valid Statistical Watermarking

### Citation

Huang, Xu, Ramchandran, Jiao, Jordan.

### Source

arXiv:2602.17608

### Publication Date

2026-02

### Category

WATERMARKING, EVALUATION

### Claims Relevant to Project

First e-value-based watermarking framework giving "anytime-valid"
Type-I-error guarantees — the detection p-value/e-value stays statistically
valid even when the number of tokens examined before stopping is not
fixed in advance, addressing the classic "optional stopping invalidates
Type-I error guarantees" problem in naive p-value tests. Reports a 13-15%
reduction in tokens needed for detection vs. baselines.

### Methodology

E-value/test-supermartingale-based statistical framework, applied to
watermark detection.

### Limitations

Very recent preprint, single-lab, not independently corroborated; not
compared in the reviewed material against the Three Bricks (R-0037)
multi-key global-p framework.

### Relevance

Directly relevant to R07 §40 (Pre-Registration Principle) and §19
(P-Values) — addresses a real, formal gap in how detection statistics
remain valid under realistic (non-fixed-length) stopping behavior, a
concern this project's own methodology section raises in the abstract
but does not yet have field-specific evidence for.

### Potential Project Impact

Research (R02, R03, R07 §19, §40)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

PARTIALLY_RELEVANT — very recent, unreplicated

---

## R-0095 — Optimal Watermark Generation under Type I and Type II Errors

### Citation

He.

### Source

arXiv:2512.05333

### Publication Date

2025-12

### Category

WATERMARKING

### Claims Relevant to Project

Frames watermark generation (not just detection) as constrained by
explicit Type-I/Type-II error bounds; derives a tight lower bound on
fidelity loss via f-divergence and identifies the optimal watermarked
distribution attaining that bound.

### Methodology

Theoretical information-theoretic framework.

### Limitations

Single-source preprint; author/venue details not independently
corroborated beyond the arXiv listing.

### Relevance

Complements R-0093/R-0094 on the generation (rather than detection) side
of formal statistical guarantees for watermarking.

### Potential Project Impact

Research (R02, R07)

### Reproducibility

Unknown (not confirmed in this pass)

### Status

UNREVIEWED — single-source preprint, not independently corroborated

---

## R-0096 — Watermarks in the Sand: Impossibility of Strong Watermarking for Generative Models

### Citation

Zhang, Edelman, Francati, Venturi, Ateniese, Barak; ICML 2024.

### Source

arXiv:2311.04378 (ICML 2024)

### Publication Date

2023-11 (ICML 2024 publication)

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS

### Claims Relevant to Project

Proves that "strong" (robust-to-any-quality-preserving-perturbation)
watermarking is impossible under natural assumptions given quality-oracle
and perturbation-oracle access — a formal ceiling on what statistical
robustness guarantees are achievable at all for watermarking.

### Methodology

Formal impossibility proof, peer-reviewed (ICML).

### Limitations

Theoretical result; the oracle-access assumptions may not match every
real-world attack setting exactly, so the practical scope of the
impossibility result should be stated carefully rather than
overgeneralized.

### Relevance

A load-bearing negative result and caveat for any claim of unconditional
formal robustness guarantees in watermarking — should be cited whenever
R02 discusses watermark robustness claims, to avoid implying stronger
guarantees than are theoretically achievable.

### Potential Project Impact

Research (R02 §6-7 Robustness, R07 §14-20 Hypothesis Testing —
theoretical ceiling), Scientific Specification (do not specify a
robustness requirement that is provably unachievable)

### Reproducibility

Available (formal proof, peer-reviewed)

### Status

RELEVANT

---

## R-0097 — AI Watermark Evidence Fails Forensic Readiness: An Empirical Evaluation

### Citation

Tamim & Khan.

### Source

arXiv:2607.16010

### Publication Date

2026-07

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS, EVALUATION

### Claims Relevant to Project

Empirically tests KGW, Unigram, and SynthID against forensic/legal
admissibility standards (Daubert factors): every initially-detected
KGW/Unigram-watermarked text lost its watermark after paraphrasing (100%
conditional removal); pre-attack false-negative rates of 70% (KGW), 83%
(Unigram), 80% (SynthID); SynthID flagged 5.4% of paraphrased human
controls as AI-generated and showed an 18.6% "paradox rate" with 80% of
its own genuine watermarked output landing in an uncertainty deadband.
None of the three methods satisfy more than two of five Daubert
admissibility factors.

### Methodology

Empirical testing of three real, deployed-lineage watermark schemes
against a formal legal-admissibility framework.

### Limitations

Single very recent preprint, not yet independently replicated; specific
to the tested watermark versions/attack setup — results may not transfer
to updated versions of these schemes.

### Relevance

Directly relevant to R02 §37.2/R03 §43.4 (Robustness) and materially
strengthens the case that formal-guarantee claims for deployed watermark
schemes (R-0093, R-0094, R-0095) do not survive real perturbation
conditions in practice — the theory/practice gap should be preserved as
an explicit tension (RESEARCH-MAP.md §22), not resolved by picking one
side.

### Potential Project Impact

Research (R02 §37.2, R03 §43.4, R07 — theory-vs-practice gap), Security,
Certification (evidentiary/forensic readiness is a distinct bar from
research-grade detection)

### Reproducibility

Partial (methodology described)

### Status

RELEVANT

---

## R-0098 — Benchmark Data Contamination of Large Language Models: A Survey

### Citation

Survey authors (per arXiv listing).

### Source

arXiv:2406.04244

### Publication Date

2024-06

### Category

EVALUATION, OTHER

### Claims Relevant to Project

Taxonomy of contamination-detection methods for general LLM
training/evaluation: matching-based (n-gram overlap — GPT-3 uses a
13-gram overlap threshold, GPT-4 a 50-character threshold — membership
inference, direct dataset inspection) and comparison-based
(embedding/cosine-similarity and perplexity-distribution comparison,
chronological/release-date performance analysis).

### Methodology

Survey of general LLM benchmark-contamination literature.

### Limitations

Explicitly scoped to general LLM training/eval contamination (code
generation, QA, translation, NER, fake-news, sentiment) — does **not**
discuss AI-text-detection or watermarking benchmarks at all. Apply its
taxonomy to this project's domain only by analogy, not as direct
evidence of what has been done in AI-detection benchmark construction.

### Relevance

A general-purpose contamination-detection taxonomy applicable to R08 §29
(Contamination) as a candidate methodology toolkit — n-gram overlap and
embedding/perplexity comparison techniques are directly transferable in
principle, though no evidence was found that any named AI-detection
benchmark (RAID, MGTBench, M4, HC3, MULTITuDE) has actually applied them.

### Potential Project Impact

Research (R08 §29 Contamination — candidate methodology)

### Reproducibility

Not applicable (survey)

### Status

PARTIALLY_RELEVANT — general-purpose taxonomy, not AI-detection-specific

---

## R-0099 — ETS Corpus of Non-Native Written English (LDC2014T06)

### Citation

Educational Testing Service / University of Pennsylvania Trustees, LDC
catalog.

### Source

Linguistic Data Consortium, catalog number LDC2014T06.

### Publication Date

2014

### Category

OTHER

### Claims Relevant to Project

The officially licensed corpus of real TOEFL essays from non-native
English speakers: gated behind LDC membership or a non-member fee,
copyright jointly held by ETS and University of Pennsylvania Trustees
(2014) — **not** freely redistributable.

### Methodology

Not applicable (dataset catalog entry, not a research paper).

### Limitations

Consent/IRB terms for the original essay collection were not verified in
this pass (a separate license PDF exists on the LDC site but was not
opened) — flagged as not yet verified, not as absent.

### Relevance

Directly answers part of Q-007 (which datasets can be legally distributed
within the project) for one specific, frequently-cited corpus type: this
one is explicitly **not** freely distributable. Also the corpus that
R-0022 (Liang et al.) did **not** use, despite testing "TOEFL essays" —
see R-0022's Governance Note.

### Potential Project Impact

Data (07-data — licensing/distributability), Open Questions (Q-007)

### Reproducibility

Not applicable (licensing fact, not a reproducible finding)

### Status

RELEVANT

---

## R-0100 — Datasheets for Datasets / Data Statements for NLP

### Citation

Gebru, Morgenstern, Vecchione, Vaughan, Wallach, Daumé III, Crawford,
"Datasheets for Datasets," arXiv:1803.09010 (Communications of the ACM,
2021); Bender & Friedman, "Data Statements for Natural Language
Processing: Toward Mitigating System Bias and Enabling Better Science."

### Source

arXiv:1803.09010; ACM CACM 2021.

### Publication Date

2018 (arXiv); 2021 (CACM); ongoing standard practice.

### Category

OTHER, EVALUATION

### Claims Relevant to Project

Two established, widely-cited documentation frameworks for NLP/ML
datasets, covering provenance, collection methodology, consent,
licensing, and known limitations — the field-standard governance
template for exactly the kind of documentation R08 §4 (Dataset
Provenance) already requires.

### Methodology

Established documentation standards, not automated tooling or
enforcement.

### Limitations

Documentation practice only — does not itself verify or enforce
compliance; adoption is voluntary and, per this pass's other findings
(R-0022's Governance Note, R-0087/R-0088's licensing findings), often not
followed even by well-cited papers in this specific field.

### Relevance

A directly adoptable template for the project's own R08 §4/§22
provenance and annotation documentation requirements — the project could
require its own dataset registry entries to follow this format rather
than inventing an equivalent from scratch.

### Potential Project Impact

Research (R08 §4, §22), Data (07-data — documentation standard candidate)

### Reproducibility

Not applicable (documentation standard)

### Status

RELEVANT

---

## R-0101 — text-dedup: General-Purpose Text Deduplication Toolkit

### Citation

ChenghaoMou (maintainer), GitHub repository.

### Source

github.com/ChenghaoMou/text-dedup

### Publication Date

Ongoing (open-source project)

### Category

OTHER

### Claims Relevant to Project

General-purpose text-corpus deduplication toolkit implementing
MinHash+MinHashLSH, SimHash (64/128-bit), Bloom-filter exact
deduplication, and suffix-array substring matching.

### Methodology

Open-source software implementing established near-duplicate and
exact-duplicate detection algorithms.

### Limitations

No evidence found that any named AI-text-detection benchmark (RAID,
MGTBench, M4, HC3, MULTITuDE, DetectRL) has actually used this or any
comparable MinHash/LSH-style tool — in contrast to general LLM
pretraining-corpus practice, where such deduplication is now standard.
This is a candidate tool, not a confirmed field practice.

### Relevance

Directly relevant to R08's implicit deduplication gap: only one AI-
detection-benchmark paper found in this pass (R-0088/ARB) reports any
duplicate-checking at all, and that was exact-match only (0.01%). This
tool is a candidate for the project's own dataset-construction pipeline
if/when it builds derived datasets (R08 §54-57, Provenance
Chain/Transformation Manifest).

### Potential Project Impact

Research (R08 §30 Deduplication — candidate tooling), Development
(candidate dependency)

### Reproducibility

Available (open source)

### Status

PARTIALLY_RELEVANT — candidate tool, not confirmed field practice

---

## R-0102 — multilingual-e5-large (embedding model)

### Citation

Wang, Yang, Huang, Yang, Majumder, Wei, "Multilingual E5 Text Embeddings:
A Technical Report," intfloat/multilingual-e5-large (HuggingFace model
card and repository).

### Source

https://huggingface.co/intfloat/multilingual-e5-large ; file sizes:
https://huggingface.co/api/models/intfloat/multilingual-e5-large/tree/main

### Publication Date

Verified 2026-09-12 (repository is continuously updated; no fixed
publication date stated on the card).

### Category

MODEL

### Claims Relevant to Project

XLM-RoBERTa-large-based multilingual embedding model (0.6B params, 1024-dim,
512-token max sequence), nominally covering ~100 languages via its base
model. On-disk footprint (EVIDENCE, primary repository metadata):
`model.safetensors` 2,239,611,368 bytes (~2.24GB) + tokenizer files ≈
2.26GB deployable. Mr. TyDi average MRR@10 of 70.5 (AUTHOR-REPORTED).

### Methodology

Self-reported model card plus independently verifiable repository file
listing.

### Limitations

Model card itself hedges that low-resource languages may see performance
degradation despite nominal 100-language coverage. 512-token truncation
limits use on long documents.

### Relevance

Baseline candidate multilingual semantic-similarity encoder for Q-008
(validation-model storage/quality question).

### Potential Project Impact

Research (Q-008 evidence base); Architecture (candidate validation
component, once 04-architecture leaves definition phase).

### Reproducibility

Available (open weights, Apache-2.0-family license per model card).

### Status

RELEVANT

---

## R-0103 — multilingual-e5-large-instruct (embedding model)

### Citation

intfloat/multilingual-e5-large-instruct (HuggingFace model card and
repository).

### Source

https://huggingface.co/api/models/intfloat/multilingual-e5-large-instruct/tree/main

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

Instruct-tuned E5 variant stored in fp16. On-disk footprint (EVIDENCE,
primary repository metadata): `model.safetensors` 1,119,825,680 bytes
(~1.12GB) ≈ 1.14GB deployable — half the disk of R-0102 for comparable
parameter count, because fp16 vs fp32 storage, not fewer parameters.
Independently ranked #1 among publicly available models on MMTEB
(see R-0106) at time of that benchmark's snapshot.

### Methodology

Repository metadata (primary); ranking corroborated by independent
third-party benchmark (R-0106), not self-reported.

### Limitations

Storage-format artifacts (fp16 vs fp32) can dominate size comparisons
across model-card entries; must be normalized before comparing to other
registry entries.

### Relevance

The strongest single candidate embedding model for Q-008: smallest
verified footprint among top-ranked multilingual embedders.

### Potential Project Impact

Research (Q-008); Architecture (candidate default validation embedder).

### Reproducibility

Available (open weights).

### Status

RELEVANT — primary Q-008 candidate

---

## R-0104 — multilingual-e5-small (embedding model)

### Citation

intfloat/multilingual-e5-small (HuggingFace model card and repository).

### Source

https://huggingface.co/api/models/intfloat/multilingual-e5-small/tree/main

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

Smallest E5 multilingual variant. On-disk footprint (EVIDENCE, primary
repository metadata): `model.safetensors` 470,641,600 bytes (~0.47GB) ≈
0.49GB deployable.

### Methodology

Repository metadata (primary).

### Limitations

No independently verified quality figure found for this specific model
size in this pass — UNVERIFIED for quality, EVIDENCE only for size.

### Relevance

Low-cost tier candidate for Q-008 if a smaller footprint is prioritized
over the quality advantage of R-0103.

### Potential Project Impact

Research (Q-008, low-resource-tier candidate).

### Reproducibility

Available (open weights).

### Status

PARTIALLY_RELEVANT — size confirmed, quality unverified

---

## R-0105 — BGE-M3 (embedding model)

### Citation

BAAI/bge-m3 (HuggingFace model card and repository).

### Source

https://huggingface.co/BAAI/bge-m3 ; sizes:
https://huggingface.co/api/models/BAAI/bge-m3?blobs=true

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

Multi-functional multilingual embedder (dense + sparse + multi-vector/
ColBERT), 1024-dim, 8192-token max sequence (16x E5's context). On-disk
footprint (EVIDENCE, primary repository metadata): `pytorch_model.bin`
2,271,145,830 bytes (~2.27GB) + tokenizer ≈ 2.29GB deployable. Claims
>100-language support and competitive MIRACL/MKQA/MLDR results
(AUTHOR-REPORTED — numeric per-language scores not extracted from a
primary table in this pass).

### Methodology

Repository metadata (primary); quality claims from the model's own card.

### Limitations

Multi-vector/ColBERT retrieval mode multiplies *index* storage
separately from model storage — no evidence found on the magnitude of
that separate cost.

### Relevance

The only candidate with 8192-token context — relevant if Q-008's
validation task requires comparing full long documents rather than
truncated fragments.

### Potential Project Impact

Research (Q-008); Architecture (candidate for long-document comparison).

### Reproducibility

Available (open weights).

### Status

RELEVANT

---

## R-0106 — MMTEB: Massive Multilingual Text Embedding Benchmark

### Citation

Enevoldsen et al., "MMTEB: Massive Multilingual Text Embedding
Benchmark," arXiv:2502.13595.

### Source

https://arxiv.org/html/2502.13595v3

### Publication Date

2025; version v3 verified 2026-09-12.

### Category

BENCHMARK

### Claims Relevant to Project

Independent, multi-institution benchmark (500+ tasks, 250+ languages,
10 task categories). Best publicly available model: multilingual-e5-
large-instruct (R-0103, 560M params, Borda 1375, avg 63.2) — ranked
*above* GritLM-7B (7B params, Borda 1258, avg 60.9) and e5-mistral-7b-
instruct (7B, Borda 1233, avg 60.3). EVIDENCE — independent evaluation
of third-party models, not self-reported.

### Methodology

Peer-reviewed community benchmark; independent evaluation across
publicly available embedding models.

### Limitations

Measures retrieval/classification/STS-style embedding tasks, not the
project's actual task ("did this transformation preserve meaning").
Transfer from MMTEB rank to Q-008's task quality is an assumption, not
a finding.

### Relevance

The single strongest evidence that, for semantic similarity, larger
local models are not better per gigabyte — directly informs Q-008's
storage-vs-quality trade-off.

### Potential Project Impact

Research (Q-008); Validation (candidate rationale for embedder choice,
once 05-validation leaves definition phase).

### Reproducibility

Available (public benchmark, published leaderboard).

### Status

RELEVANT — key evidence

---

## R-0107 — Qwen3-Embedding series (0.6B / 8B)

### Citation

Qwen Team, "Qwen3 Embedding," technical blog post; Qwen/Qwen3-Embedding-0.6B
and Qwen/Qwen3-Embedding-8B (HuggingFace repositories).

### Source

https://qwenlm.github.io/blog/qwen3-embedding/ ; sizes:
https://huggingface.co/api/models/Qwen/Qwen3-Embedding-0.6B/tree/main ,
https://huggingface.co/api/models/Qwen/Qwen3-Embedding-8B/tree/main

### Publication Date

June 2025 (blog); verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

Three sizes (0.6B/4B/8B), 32K context, Apache-2.0, ">100 languages."
Verified on-disk footprints (EVIDENCE, primary repository metadata):
0.6B `model.safetensors` 1,191,586,416 bytes (~1.19GB) ≈ 1.21GB
deployable; 8B, four shards totalling 15,134,634,568 bytes (~15.13GB) ≈
15.15GB deployable. 8B claimed to top MTEB Multilingual at 70.58 as of
2025-06-05 (AUTHOR-REPORTED — Qwen's own blog post, not independently
confirmed in this pass, and over a year stale relative to this
research's date).

### Methodology

Repository metadata (primary) for sizes; vendor's own blog claim for
the quality figure.

### Limitations

The 8B variant alone consumes roughly half of the project's entire
~30GB storage budget for a single sub-task — a material budget fact
regardless of the quality claim's verification status.

### Relevance

Demonstrates the cost of the "spend the budget on one large embedder"
option for Q-008, in contrast with R-0103's much smaller footprint at
higher independently-verified rank (R-0106).

### Potential Project Impact

Research (Q-008, cost/benefit comparator).

### Reproducibility

Available (open weights).

### Status

PARTIALLY_RELEVANT — size confirmed (EVIDENCE), quality claim unverified

---

## R-0108 — Sentence Transformers efficiency / backend documentation (ONNX/OpenVINO quantization)

### Citation

HuggingFace, "Sentence Transformers — Speeding up Inference"
documentation.

### Source

https://github.com/huggingface/sentence-transformers/blob/main/docs/sentence_transformer/usage/efficiency.rst

### Publication Date

Verified 2026-09-12 (living documentation, no single publication date).

### Category

TOOLING

### Claims Relevant to Project

Documents int8 dynamic quantization (ONNX, no calibration needed) and
int8 static quantization (OpenVINO, calibration required) for sentence-
embedding models. Reported: OpenVINO int8 → 5.29x CPU speedup, <0.5%
accuracy loss; ONNX int8 → 3.23x CPU speedup, <0.5% accuracy loss;
quality retention >99.5% of original Spearman/NDCG@10 (all
AUTHOR-REPORTED — library maintainers' own benchmarks, i7-13700K /
RTX 3090).

### Methodology

Library maintainers' own benchmark suite; not independently replicated
in this pass.

### Limitations

Reports speed and quality retention only — **no evidence found on
resulting on-disk size** after int8 quantization for any specific
multilingual embedding model. The commonly assumed ~4x disk reduction
from fp32→int8 is an inference, not a sourced fact, and is explicitly
not asserted as fact here.

### Relevance

Identifies a cheap, high-value experiment the project could run itself
(measure actual quantized disk size for R-0102/R-0103/R-0105) rather
than relying on inference.

### Potential Project Impact

Research (Q-008, flags an experiment rather than a finding); Development
(candidate quantization pipeline).

### Reproducibility

Available (open-source library, documented procedure).

### Status

PARTIALLY_RELEVANT — identifies a gap, not a fact

---

## R-0109 — MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents

### Citation

Tang, Laban, Durrett, "MiniCheck: Efficient Fact-Checking of LLMs on
Grounding Documents," EMNLP 2024 (also arXiv:2404.10774).

### Source

https://aclanthology.org/2024.emnlp-main.499.pdf ; code:
https://github.com/Liyan06/MiniCheck

### Publication Date

EMNLP 2024; verified 2026-09-12.

### Category

BENCHMARK, MODEL

### Claims Relevant to Project

Builds sub-1B fact-checkers via synthetic training data, evaluated on
LLM-AggreFact (10-dataset unified benchmark). Table 2 average balanced
accuracy: MiniCheck-FT5 (770M) 74.7%; MiniCheck-RBTA (355M) 72.7%;
MiniCheck-DBTA (355M) 72.6%; AlignScore (355M) 70.4%; GPT-4 75.3%.
Inference cost on 13K test items: MiniCheck-FT5 $0.24 vs. GPT-4's $107
(>400x cheaper). EVIDENCE — peer-reviewed, evaluates third-party
systems including GPT-4 on a shared benchmark.

### Methodology

Peer-reviewed benchmark evaluation across multiple independently
sourced systems.

### Limitations

States explicitly: "Our models are trained exclusively on English
data," and names the absence of a human-annotated non-English
factual-consistency dataset for LLM outputs as an open limitation.
Reference throughput: 29K-item test set took 30–55 min on a single
NVIDIA A6000 (48GB) — workstation-class GPU.

### Relevance

Directly answers whether Q-008's factual-consistency task needs a
local general-purpose LLM: a 770M model lands within 0.6 points of
GPT-4. The clearest evidence for a small specialized model over a
locally-run large LLM for this sub-task — but English-only.

### Potential Project Impact

Research (Q-008, primary evidence); Validation (candidate
factual-consistency component, English only).

### Reproducibility

Available (open source, published benchmark).

### Status

RELEVANT — key evidence, English-only limitation is material

---

## R-0110 — Vectara HHEM-2.1-Open (hallucination evaluation model)

### Citation

Vectara, "hallucination_evaluation_model" (HHEM-2.1-Open), HuggingFace
model card.

### Source

https://huggingface.co/vectara/hallucination_evaluation_model

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

Flan-T5-base-derived factual-consistency scorer, Apache-2.0, no
token-length cap (unlike HHEM-1.0's 512-token limit). On-disk footprint
(EVIDENCE, primary repository metadata): `model.safetensors`
438,535,352 bytes (~0.44GB). Claims 76.55% balanced accuracy on
AggreFact-SOTA, 64.42%/74.28% on RAGTruth summarization/QA, and
outperforming GPT-4/GPT-3.5-Turbo by small-to-moderate margins
(VENDOR — Vectara is a commercial vendor benchmarking its own model;
the open model is also the free tier of a commercial product line).

### Methodology

Vendor's own published evaluation; not independently replicated in
this pass.

### Limitations

**HHEM-2.1-Open is English-only.** The multilingual variant (11
languages) exists only as HHEM-2.3, a commercial product — adopting it
would violate the project's no-mandatory-external-service constraint
(DEC-001).

### Relevance

Smallest verified factual-consistency model found in this pass, but a
direct dead end for the project's 13-language multilingual requirement
under an open/local-only constraint.

### Potential Project Impact

Research (Q-008); flags a hard constraint against relying on this
model family for multilingual coverage.

### Reproducibility

Available (open weights, English-only).

### Status

PARTIALLY_RELEVANT — strong for English, disqualified for multilingual use

---

## R-0111 — mDeBERTa-v3-base-xnli-multilingual-nli-2mil7

### Citation

Laurer, van Atteveldt, Casas, Welbers, "mDeBERTa-v3-base-xnli-
multilingual-nli-2mil7," HuggingFace model card.

### Source

https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

The only genuinely multilingual, openly-licensed, small NLI model found
in this pass — fine-tuned on 27 languages (mDeBERTa-v3-base pretraining
nominally covers 100). On-disk footprint (EVIDENCE, primary repository
metadata): `model.safetensors` 557,652,046 bytes (~0.56GB) ≈ 0.58GB
deployable. Reported XNLI accuracy across 15 languages: 0.744–0.871
(English 0.871, German 0.824, French 0.823, Arabic 0.794, Vietnamese
0.793; untrained languages still transfer: Bulgarian 0.822, Greek
0.809, Thai 0.786). AUTHOR-REPORTED — model card's own evaluation on
the standard public XNLI benchmark, not independently corroborated in
this pass.

### Methodology

Model card's own evaluation against the public XNLI benchmark.

### Limitations

Author's own caveat: machine translation (used to build XNLI's
non-English portions) reduces data quality for a complex task like NLI.
XNLI sentence-pair entailment is a substantially easier and different
task than document-level factual-consistency checking — its 74–87%
range is not directly comparable to R-0109's LLM-AggreFact numbers.

### Relevance

The only open multilingual candidate for Q-008's factual-consistency
sub-task; adequacy for the project's actual task is unmeasured.

### Potential Project Impact

Research (Q-008, primary multilingual candidate); Validation (candidate
component pending its own task-specific evaluation).

### Reproducibility

Available (open weights).

### Status

RELEVANT — primary multilingual candidate, task-fit unverified

---

## R-0112 — mFACT: Detecting and Mitigating Hallucinations in Multilingual Summarisation

### Citation

Qiu, Barnes, Vlachos et al. (verify author list against source),
"Detecting and Mitigating Hallucinations in Multilingual Summarisation,"
EMNLP 2023 (arXiv:2305.13632).

### Source

https://aclanthology.org/2023.emnlp-main.551/

### Publication Date

EMNLP 2023; verified 2026-09-12.

### Category

BENCHMARK, ARTICLE

### Claims Relevant to Project

Introduces mFACT, a faithfulness metric for non-English summaries built
by translation-based transfer from English faithfulness metrics.
Central finding: English faithfulness metrics do not transfer well to
other languages, and multilingual LLMs tend to hallucinate more often
outside English. EVIDENCE — peer-reviewed, both automatic and human
evaluation.

### Methodology

Peer-reviewed empirical study with human evaluation component.

### Limitations

Studies abstractive summarisation, not the project's controlled-
transformation task — adjacent, not identical. Exact language count not
extracted from the abstract in this pass.

### Relevance

Directly undermines the assumption that an English-trained factual-
consistency checker (R-0109, R-0110) can be used cross-lingually via
machine translation or trusted zero-shot on non-English text.

### Potential Project Impact

Research (Q-008); Scientific Specification (cautions against assuming
cross-lingual transfer of factual-consistency tooling).

### Reproducibility

Available (published benchmark/methodology).

### Status

RELEVANT — key negative-result evidence

---

## R-0113 — RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors

### Citation

Dugan et al., "RAID: A Shared Benchmark for Robust Evaluation of
Machine-Generated Text Detectors," ACL 2024 (arXiv:2405.07940).

### Source

https://aclanthology.org/2024.acl-long.674/ ; HTML:
https://arxiv.org/html/2405.07940v1

### Publication Date

ACL 2024; verified 2026-09-12.

### Category

BENCHMARK

### Claims Relevant to Project

6M+ generations, 11 generative models, 8 domains, 11 adversarial
attacks, 4 decoding strategies; evaluates 8 open- and 4 closed-source
detectors. Accuracy at FPR=5%: Originality (closed) 85.0%, Binoculars
79.6%, FastDetectGPT 73.6%, RADAR 70.9%. Generalization collapse:
RoBERTa-Large scores 96.3% on GPT-2 greedy decoding but 33.8% on GPT-4.
Adversarial fragility: homoglyph attacks cost Binoculars 41.9 points
and Originality 75.7 points; synonym replacement costs Binoculars 36.1
points. EVIDENCE — independent peer-reviewed evaluation of third-party
systems.

### Methodology

Independent, large-scale, peer-reviewed benchmark evaluation.

### Limitations

Published 2024; generator lineup predates current frontier models, so
the out-of-distribution failure mode demonstrated is very likely
understated relative to today's generators, not overstated.

### Relevance

The binding constraint on Q-008's third sub-task (local AI-text
detection) is accuracy, not storage — no storage allocation compensates
for a detector scoring 33.8% on a modern generator, or losing 30-75
points to trivial adversarial edits.

### Potential Project Impact

Research (Q-008; also directly relevant to R03/R04 detector-reliability
findings already in the registry); Certification (bears on what
detection claims, if any, could ever be certified — 10-certification,
once past definition phase).

### Reproducibility

Available (public benchmark, published leaderboard/dataset).

### Status

RELEVANT — key evidence

---

## R-0114 — roberta-base-openai-detector

### Citation

OpenAI Community, "roberta-base-openai-detector," HuggingFace model
card.

### Source

https://huggingface.co/openai-community/roberta-base-openai-detector

### Publication Date

Verified 2026-09-12 (original release predates this verification by
several years; exact date not confirmed in this pass).

### Category

MODEL

### Claims Relevant to Project

Original GPT-2 output detector, MIT-licensed, 125M parameters,
English-only. On-disk footprint (EVIDENCE, primary repository
metadata): `model.safetensors` 500,975,390 bytes (~0.50GB; repository
also ships redundant flax/TF copies of similar size, not needed for a
single-format deployment). Claims ~95% accuracy on 1.5B-parameter
GPT-2 text, varying by sampling method (AUTHOR-REPORTED). The authors'
own card states this is "not high enough accuracy for standalone
detection" and "might give inaccurate results" on ChatGPT-generated
input.

### Methodology

Original developers' own reported evaluation; card includes an unusual
level of self-disclaimer.

### Limitations

English-only; targets an obsolete generator (GPT-2). R-0113
independently confirms severe accuracy collapse on modern generators
for architecturally similar RoBERTa-based detectors.

### Relevance

Canonical reference point for local detector baselines; explicitly not
recommended by its own authors as a standalone production component.

### Potential Project Impact

Research (Q-008, baseline reference only).

### Reproducibility

Available (open weights).

### Status

PARTIALLY_RELEVANT — historical baseline, not a production candidate

---

## R-0115 — Desklib ai-text-detector-v1.01

### Citation

Desklib, "ai-text-detector-v1.01," HuggingFace model card.

### Source

https://huggingface.co/desklib/ai-text-detector-v1.01

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

DeBERTa-v3-large fine-tune (~435M params), MIT license, English-only.
On-disk footprint (EVIDENCE, primary repository metadata):
`model.safetensors` 1,736,100,972 bytes (~1.74GB). Model card claims a
top position on the RAID leaderboard (https://raid-bench.xyz/leaderboard).

### Methodology

Self-reported leaderboard claim; the live leaderboard could not be
fetched to confirm rank or score in this research pass.

### Limitations

**Confidence on the leaderboard claim is AUTHOR-REPORTED/UNVERIFIED**:
the only corroboration found was a promotional post by the same party
(Desklib itself), not an independent source. Must be verified against
the live RAID leaderboard before any reliance. English-only.

### Relevance

The most credible open local detector candidate if the leaderboard
claim holds, since it points at independent third-party evaluation
methodology (RAID, R-0113) rather than purely self-reported numbers —
but the claim itself is currently unverified.

### Potential Project Impact

Research (Q-008; requires a follow-up verification step before any
further reliance).

### Reproducibility

Available (open weights, MIT license).

### Status

UNVERIFIED — requires leaderboard confirmation before further use

---

## R-0116 — SuperAnnotate ai-detector-low-fpr

### Citation

SuperAnnotate, "ai-detector-low-fpr," HuggingFace model card.

### Source

https://huggingface.co/SuperAnnotate/ai-detector-low-fpr

### Publication Date

Verified 2026-09-12.

### Category

MODEL

### Claims Relevant to Project

RoBERTa-large-based (~0.4B) binary classifier explicitly optimized to
minimize false positives, using chi-squared n-gram filtering (n=2..5)
to reduce shortcut learning. English-only. Model page shows an October
2024 RAID leaderboard snapshot as an image only, with no
machine-readable numbers extractable.

### Methodology

No independently extractable quantitative evaluation found in this
pass.

### Limitations

**No accuracy figure could be extracted — UNVERIFIED / no evidence
found** for quantitative performance. License is SAIPL (SuperAnnotate
Inference and Processing License), a non-standard license requiring
review against the project's offline-redistribution requirements.
Model file size not retrieved in this pass.

### Relevance

Notable design choice (explicit FPR minimization) relevant to Q-002's
concern about detector calibration, but not currently usable as
evidence due to missing quantitative data and licensing uncertainty.

### Potential Project Impact

Research (Q-008; flagged for follow-up, not currently actionable).

### Reproducibility

Not verified (non-standard license; quantitative claims not
extractable).

### Status

UNVERIFIED — insufficient extractable evidence

---

## R-0117 — Binoculars: Zero-Shot Detection of Machine-Generated Text

### Citation

Hans et al., "Spotting LLMs With Binoculars: Zero-Shot Detection of
Machine-Generated Text," ICML 2024 (arXiv:2401.12070).

### Source

https://arxiv.org/html/2401.12070v3 ; code:
https://github.com/ahans30/Binoculars

### Publication Date

ICML 2024; verified 2026-09-12.

### Category

BENCHMARK, TOOLING

### Claims Relevant to Project

Training-free detection contrasting two related LLMs (observer
Falcon-7B-Instruct, performer Falcon-7B). Claims >90% TPR on ChatGPT
text at 0.01% FPR without training on ChatGPT data (AUTHOR-REPORTED);
independently corroborated by RAID (R-0113) at 79.6% accuracy at
FPR=5% — the best-performing open detector in that independent
evaluation. Verified on-disk footprint (EVIDENCE, primary repository
metadata): Falcon-7B 9,950,994,832 + 4,483,408,144 bytes = 14.43GB;
Falcon-7B-Instruct, identical shard sizes, 14.43GB. **Running Binoculars
as published costs ~28.87GB combined — effectively the project's
entire ~30GB budget for one sub-task.** Multilingual findings: low
false-positive but "poor recall" on Bulgarian and Urdu; memorized text
(e.g. constitutional text) scores "well into the machine range."

### Methodology

Peer-reviewed method paper; storage figures independently verified
against primary repository metadata; accuracy independently
corroborated by RAID.

### Limitations

Authors state they did not test 30B+ models due to GPU memory limits,
and explicitly exclude adversarial evasion from scope (RAID then shows
a 41.9-point loss to homoglyph attacks). **No evidence found** on
whether a quantized Falcon-7B pair preserves Binoculars' detection
quality — the method depends on fine-grained inter-model perplexity
differences that quantization noise could plausibly disrupt.

### Relevance

The strongest-performing open detection method found, but at a storage
cost that consumes nearly the entire Q-008 budget for one sub-task, and
with an unstudied quantization-compatibility question that is itself a
high-value, low-cost experiment for the project to run.

### Potential Project Impact

Research (Q-008, key evidence + flags a concrete follow-up experiment).

### Reproducibility

Available (open source code and models).

### Status

RELEVANT — key evidence, with an explicit unresolved sub-question

---

## R-0118 — M4GT-Bench: Evaluation Benchmark for Black-Box Machine-Generated Text Detection

### Citation

Wang et al., "M4GT-Bench: Evaluation Benchmark for Black-Box
Machine-Generated Text Detection," ACL 2024 (arXiv:2402.11175).

### Source

https://aclanthology.org/2024.acl-long.218/ ; PDF:
https://arxiv.org/pdf/2402.11175

### Publication Date

ACL 2024; verified 2026-09-12.

### Category

BENCHMARK

### Claims Relevant to Project

Covers nine languages (English, Arabic, Bulgarian, Chinese, Indonesian,
Russian, Urdu, German, Italian) — the most relevant multilingual
detection evidence found, overlapping substantially with the project's
13-language target. Leave-one-language-out XLM-R results (F1/Accuracy):
trained on all languages 94.86/94.52; held out — Arabic 92.64/92.18,
Urdu 94.49/94.39, Chinese 84.73/82.51, Italian 85.84/83.51, German
79.00/73.62, English 72.42/66.51, Bulgarian 67.90/52.74, Russian
65.26/53.70, Indonesian 69.39/55.83. Held-out accuracy for Bulgarian/
Russian/Indonesian collapses toward chance (~53%), with recall near
100% and precision near 51-53% — the detector degenerates into
labeling nearly everything as machine-generated. Human annotators
scored 27% best/21% average at identifying the generating model,
against a 25% random baseline (below chance). EVIDENCE — peer-reviewed,
independent.

### Methodology

Peer-reviewed, independent benchmark with a leave-one-language-out
generalization protocol.

### Limitations

Covers 9 of the project's 13 target languages; the remaining 4 are not
addressed by this source. Uses XLM-R rather than a purpose-built
detector. Published 2024, generator coverage is dated.

### Relevance

Directly quantifies the multilingual detection generalization failure
mode most relevant to Q-004 (multilingual validation thresholds) and
Q-008 (local model quality) jointly: near-chance accuracy on held-out
languages, with a failure mode (over-flagging as AI-generated) worse
than having no detector.

### Potential Project Impact

Research (Q-008); Scientific Specification (bears on Q-004's
multilingual-threshold question); Certification (bears on what
detection claims could be certified for under-evidenced languages).

### Reproducibility

Available (published benchmark).

### Status

RELEVANT — key evidence

---

## R-0119 — llama.cpp k-quant size/perplexity reference (maintainer discussion)

### Citation

llama.cpp maintainers, GitHub Discussion #2094 (k-quants performance
comparison).

### Source

https://github.com/ggml-org/llama.cpp/discussions/2094

### Publication Date

Verified 2026-09-12 (original discussion predates verification date;
exact date not confirmed).

### Category

TOOLING

### Claims Relevant to Project

Canonical size/perplexity trade-off table for LLaMA-7B-class k-quants:
Q2_K 2.67GB (+0.8698 perplexity vs F16), Q3_K_M 3.06GB (+0.2437), Q4_0
3.50GB (+0.2499), Q4_K_S 3.56GB (+0.1149), Q4_K_M 3.80GB (+0.0535),
Q5_K_S 4.33GB (+0.0353), Q5_K_M 4.45GB (+0.0142), Q6_K 5.15GB (+0.0044),
Q8_0 6.70GB (+0.0004), F16 13.00GB (baseline). Maintainers recommend
Q4_K_M, Q5_K_S, or Q5_K_M as balanced choices. Sizes independently
corroborated by R-0121's actual GGUF file sizes for a different model
(EVIDENCE for sizes); perplexity deltas are the maintainers' own single-
source measurement (AUTHOR-REPORTED).

### Methodology

Maintainer-run benchmark, widely cited as a de facto reference in the
llama.cpp community; independently corroborated for sizes, not for
perplexity deltas.

### Limitations

LLaMA-1-7B era; perplexity is a weaker proxy for downstream task
quality than the direct benchmark evaluation in R-0120.

### Relevance

Establishes the general shape of the quantization storage/quality
curve referenced throughout the Q-008 synthesis.

### Potential Project Impact

Research (Q-008); Development (candidate quantization-level default,
once a local-LLM component is scoped).

### Reproducibility

Available (widely reproduced community reference).

### Status

RELEVANT — background reference, corroborated for sizes

---

## R-0120 — Which Quantization Should I Use? Unified Evaluation of llama.cpp Quantization on Llama-3.1-8B-Instruct

### Citation

(Author list not fully extracted in this pass — verify against source),
"Which Quantization Should I Use? Unified Evaluation of llama.cpp
Quantization on Llama-3.1-8B-Instruct," arXiv:2601.14277.

### Source

https://arxiv.org/html/2601.14277v1

### Publication Date

2026; verified 2026-09-12.

### Category

BENCHMARK

### Claims Relevant to Project

Evaluates 13 llama.cpp quantization configurations on downstream
benchmarks (GSM8K, HellaSwag, IFEval, MMLU, TruthfulQA), not perplexity
alone. Key results (size/perplexity/GSM8K/HellaSwag/IFEval/MMLU/
TruthfulQA): F16 ~15GB/7.32/77.63/72.51/78.93/63.50/54.79; Q8_0
~8.2GB/7.33/77.48/72.52/78.79/63.43/54.81; Q6_K
~6.4GB/7.35/78.17/72.48/77.63/63.17/54.71; Q5_K_M
~5.5GB/7.40/78.54/72.33/78.67/62.80/54.45; Q4_K_M
~4.8GB/7.56/77.41/72.35/79.06/62.43/54.49; Q3_K_M
~4.2GB/7.96/73.16/73.41/77.19/62.01/54.56. From F16 to Q4_K_M (~3.1x
disk reduction), MMLU drops only 1.07 points and GSM8K is statistically
flat; degradation becomes visible at Q3_K_M. Paper recommends Q4_K_S as
balanced default, Q5_0 as accuracy-favouring. EVIDENCE — independent
study, standard public benchmarks, third-party model.

### Methodology

Independent peer-reviewed(-track) evaluation across standard public
benchmarks.

### Limitations

Single model family (Llama-3.1-8B-Instruct); all benchmarks are
English. **No evidence found** on whether quantization degrades
multilingual performance faster than English performance — a material
open question given the project's 13-language target, since
quantization is known to affect distribution tails most and
non-English capability often lives in that tail.

### Relevance

The clearest evidence available that moderate quantization (Q4_K_M) is
close to free in English-benchmark quality terms — but this finding's
applicability to the project's multilingual requirement is explicitly
untested.

### Potential Project Impact

Research (Q-008, key evidence with an explicit multilingual caveat).

### Reproducibility

Available (published benchmark).

### Status

RELEVANT — key evidence, multilingual applicability unverified

---

## R-0121 — Meta-Llama-3.1-8B-Instruct GGUF (verified quantized file sizes)

### Citation

bartowski, "Meta-Llama-3.1-8B-Instruct-GGUF," HuggingFace repository
(community GGUF conversion).

### Source

https://huggingface.co/api/models/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF/tree/main

### Publication Date

Verified 2026-09-12.

### Category

MODEL, TOOLING

### Claims Relevant to Project

Real downloadable GGUF quantization artifacts for a current 8B instruct
model. Verified sizes (EVIDENCE, primary repository metadata): Q2_K
3,179,136,416B (3.18GB), Q3_K_M 4,018,922,912B (4.02GB), Q4_K_M
4,920,739,232B (4.92GB), Q5_K_M 5,732,992,416B (5.73GB), Q6_K
6,596,011,424B (6.60GB), Q8_0 8,540,775,840B (8.54GB), f32
32,128,885,888B (32.13GB) — cross-consistent with R-0119's and
R-0120's approximations.

### Methodology

Primary repository file listing.

### Limitations

Confirms sizes only; quality figures are supplied by R-0120 for the
same base model.

### Relevance

Concrete budget numbers for a general-purpose local LLM fallback
option: the Q4_K_M-to-Q8_0 delta is 3.62GB for one model, which R-0120
suggests buys roughly one MMLU point — poor value under a hard 30GB
cap.

### Potential Project Impact

Research (Q-008); Development (candidate concrete artifact if a local
general-purpose LLM component is ever scoped).

### Reproducibility

Available (open weights, community-maintained conversion).

### Status

RELEVANT — corroborating evidence

---

# Targeted Update of 2026-12-24 (R-0122 to R-0150)

Scope: peer-reviewed work of 2025-2026 on detection, watermarking and the
fidelity questions of KB-008 to KB-015. Titles were searched by keyword in
the publisher metadata of the ACL Anthology; the selection is not a
systematic review.

**What was verified.** Title, authors, venue, date, pages and DOI of every
entry were read in the publisher's own metadata (repository
`acl-org/acl-anthology`, commit `52af33d`), together with the abstract.
**What was not.** The full texts were not reachable from the session. Every
claim below therefore comes from an abstract, is AUTHOR-REPORTED, and must
be checked against the full text before a normative document relies on it.
'Not stated in the abstract' does not mean absent from the paper.

**Reading update (2026-12-24, third pass).** All 29 texts have now been
opened, on arXiv or at the publisher. The Status line of each entry states
the level:

- *full text read (main body)*: read from introduction to conclusion,
  appendices excluded (R-0122 to R-0124, R-0126, R-0130 to R-0135, R-0138 to
  R-0140, R-0142 to R-0146, R-0149, R-0150);
- *main results read in part*: method, main tables and limitations (R-0136,
  R-0141, R-0147, R-0148);
- *figures rechecked in the text*: first consulted through an extraction tool;
  every figure cited here was then found in the publisher's PDF, the rest was
  not read line by line (R-0125, R-0127, R-0128, R-0129, R-0137; also R-0154).

Reading a text does not verify its results: every figure stays
AUTHOR-REPORTED. No code or dataset was opened. R-0151 to R-0154 were added in
the same pass from the leads of KB-016.

---

## R-0122 — DetectRL-X: Towards Reliable Multilingual and Real-World LLM-Generated Text Detection

### Citation

Junchao Wu, Yefeng Liu, Chenyu Zhu, Hao Zhang, Zeyu Wu, Tianqi Shi, Yichao
Du, Longyue Wang, Weihua Luo, Jinsong Su, Derek F. Wong. "DetectRL-X:
Towards Reliable Multilingual and Real-World LLM-Generated Text Detection."
Proceedings of the 64th Annual Meeting of the Association for Computational
Linguistics (Volume 1: Long Papers), July 2026, pp. 38247-38294.

### Source

https://aclanthology.org/2026.acl-long.1773/ ; DOI 10.18653/v1/2026.acl-long.1773

### Publication Date

2026-07 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL

### Languages

English, Chinese, Spanish, Arabic, French, Russian, Portuguese, German.
Italian, Japanese, Polish and Dutch are not included.

### Claims Relevant to Project

Multilingual detection benchmark: 8 languages, 6 domains, 4 commercial LLMs.
It includes AI-assisted writing (polishing, expanding, condensing) and
paraphrasing and perturbation attacks. The abstract reports that performance
depends on domain, generator, attack, text length and refinement operation,
differently by language.

Full text (arXiv 2605.15518v2, 2026-12-24; AUTHOR-REPORTED): 3,456,000
samples of 64 to 512 tokens, 12 detectors, 8 attacks. The best trained
detectors reach an average F1 of 95.58 and 95.48 on human against machine
text; at a false-positive rate of 1% they reach 91.31 and 93.20. The best
statistical detector reaches 70.10 and 57.36. When LLM-refined human text is
a third class the best average F1 falls to 87.68 (81.10 at 1%). Trained
detectors lose 28.1% under unseen paraphrase and 13.1% under unseen
perturbation. Tested on a language not used in training, their F1 falls from
95.3 to 91.4 with two classes and from 87.10 to 66.28 with three.

### Methodology

Benchmark construction and detector evaluation across 8 dimensions.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Eight languages; ageing of the
generators; watermarks excluded; human texts from before 2022 (all stated by
the authors).

### Relevance

Most recent peer-reviewed multilingual detection benchmark found in this
pass; candidate source for Q-004 and KB-008 in the languages it covers.

### Potential Project Impact

Research (R04, R05, R08); Validation (benchmark choice)

### Reproducibility

Partial (code and data linked at github.com/AIDC-AI/Marco-LLM, for
non-commercial research; not opened)

### Status

PARTIALLY_RELEVANT — record verified, full text read (main body)

---

## R-0123 — GhostWriter: Hidden AI-Generated Texts over Multiple Languages, Domains and Generators

### Citation

Manuel Schaaf, Kevin Bönisch, Alexander Mehler. "GhostWriter: Hidden
AI-Generated Texts over Multiple Languages, Domains and Generators."
Proceedings of the Fifteenth Language Resources and Evaluation Conference,
May 2026, pp. 10497-10516.

### Source

https://aclanthology.org/2026.lrec-1.823/ ; DOI 10.63317/57fd7juh5zek

### Publication Date

2026-05 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL

### Languages

German, English.

### Claims Relevant to Project

Large bilingual dataset with several generators and domains. It includes AI
passages placed inside human-written texts, and deliberately deceptive
ghostwriting scenarios.

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): human texts from
seven domains, all older than 2021, and eight generators. Some texts are
fully generated; in the "fusion" texts up to half of the segments are
replaced. The best trained baseline (a fine-tuned RoBERTa) reaches a macro
F1 of 0.892 and a false-positive rate of 0.047 on three classes.

Without training, Binoculars scores F1 0.674 when fusion texts are included
and 0.892 when they are not; Fast-DetectGPT 0.676 and 0.859. A single score
therefore does not separate mixed texts from human ones. On German
parliamentary text Binoculars has a false-positive rate of 0.140, a trained
model 0.043.

A classifier that sees only surface features reaches 0.706. Cleaning the
texts lowered the F1 of a simple classifier by 0.238 on average: before it,
the classifier was reading superficial traces. Ten people judged 20 texts:
by majority they called every partly generated text human. The authors warn
against punitive use.

### Methodology

Dataset construction; zero-shot and trained baselines; surface-feature
check; small human evaluation.

### Limitations

Full text read (main body; appendices not read). Zero-shot thresholds were
fitted on the same domains, so those figures are a best case. The human
evaluation is small. The number of texts per domain is given only in a
figure. The paper is not consistent on the size of one of its models.

### Relevance

Dedicated German detection resource; German was among the languages with
thin evidence in KB-008.

### Potential Project Impact

Research (R05, R08)

### Reproducibility

Partial (dataset linked on HuggingFace, not opened; licences differ by
source, some non-commercial; German news removed for licence reasons)

### Status

PARTIALLY_RELEVANT — record verified, full text read (main body)

---

## R-0124 — Śmigiel Dataset: Laying Foundations for Investigating Machine-Generated Text Detection in Polish

### Citation

Jakub Strebeyko, Alina Wróblewska, Piotr Przybyła. "Śmigiel Dataset: Laying
Foundations for Investigating Machine-Generated Text Detection in Polish."
Proceedings of the Fifteenth Language Resources and Evaluation Conference,
May 2026, pp. 10556-10568.

### Source

https://aclanthology.org/2026.lrec-1.828/ ; DOI 10.63317/3p7ghe9pfm8v

### Publication Date

2026-05 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Polish.

### Claims Relevant to Project

Presented by its authors as the first open dataset for machine-generated
text in Polish: human fragments from 6 domains, 8 generators, over 462K
generated texts. General-purpose classifiers generalize well to new
generators but struggle on genres absent from training (AUTHOR-REPORTED).

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): the eight generators
are open models. After filtering, which discards 30% to 40% of the generated
texts, the balanced set holds 64,538 texts, with length matched between the
two classes.

The best classifier (Gemma 2B, fine-tuned) reaches an accuracy of 0.969 on
known generators, 0.968 on a generator absent from training and 0.868 on
domains absent from training (news and parliament). For BERT the figures are
0.898, 0.899 and 0.759. The loss comes from the change of domain, not of
generator.

### Methodology

Dataset construction and three trained classifiers, tested on known data, an
unseen generator and unseen domains.

### Limitations

Full text read (main body; appendices not read). Only accuracy is reported,
no false-positive rate. The authors suggest that Polish may be easier
because the models write it less well. The "first" claim is theirs; compare
R-0052, an earlier Polish shared-task system.

### Relevance

Dedicated Polish evidence for KB-008 and Q-004; separates generator shift
from genre shift.

### Potential Project Impact

Research (R05, R08)

### Reproducibility

Partial (data on Zenodo, DOI 10.5281/zenodo.18919631; licence not checked,
data not opened)

### Status

PARTIALLY_RELEVANT — record verified, full text read (main body)

---

## R-0125 — DeSegMa-IT at EVALITA 2026: Overview of the "Detection and Segmentation of Machine Generated Texts in Italian"

### Citation

Giovanni Puccetti, Andrea Pedrotti, Andrea Esuli. "DeSegMa-IT at EVALITA
2026: Overview of the "Detection and Segmentation of Machine Generated Texts
in Italian"." Proceedings of the Ninth Evaluation Campaign of Natural
Language Processing and Speech Tools for Italian. Final Workshop (EVALITA
2026), February 2026, pp. 27-41.

### Source

https://aclanthology.org/2026.evalita-1.5/ ; no DOI in the publisher record

### Publication Date

2026-02 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Italian (news only).

### Claims Relevant to Project

Overview paper of an EVALITA 2026 shared task on detecting and segmenting
machine-generated text in Italian.

Text consulted (publisher PDF, two passes, 2026-12-24; AUTHOR-REPORTED): Two
tasks: classify a whole text, and find the character where machine text
begins. Human texts come from two Italian newspapers. 15,135 training and
13,268 test texts; the test generators differ from the training ones and
include models trained from scratch on Italian. Six teams, 35 runs. The best
submitted run reaches an accuracy of 0.9458 with a false-positive rate of
0.0048; the baseline reaches 0.8769 and 0.0315. A commercial detector run
outside the competition reaches 0.8893 with no false positive. Models
trained from scratch on Italian are the hardest to detect, with recall near
50%. On the boundary task the best mean error is 52.54 characters, against
57.56 for the baseline.

### Methodology

Shared task with common data and rankings; two sub-tasks.

### Limitations

Figures rechecked in the publisher's PDF (2026-12-24, third pass); the rest
of the text was not read line by line. One domain. Licence of the data not
found. The false-positive rate of the second system is 0.0176 in the table
and 0.178 in the text: recorded as inconsistent, not resolved.

### Relevance

First shared task found on detection in Italian, a project target. The much
lower Italian result of R-0126 is probably due to its training data.

### Potential Project Impact

Research (R05); Q-004

### Reproducibility

Partial (task website desegma.github.io; data terms not verified)

### Status

RELEVANT — record verified, figures rechecked in the text

---

## R-0126 — GenAI Content Detection Task 1: English and Multilingual Machine-Generated Text Detection: AI vs. Human

### Citation

Yuxia Wang, Artem Shelmanov, Jonibek Mansurov, Akim Tsvigun, Vladislav
Mikhailov, Rui Xing, et al. (26 authors). "GenAI Content Detection Task 1:
English and Multilingual Machine-Generated Text Detection: AI vs. Human."
Proceedings of the 1st Workshop on GenAI Content Detection (GenAIDetect),
January 2025, pp. 244-261.

### Source

https://aclanthology.org/2025.genaidetect-1.27/ ; no DOI in the publisher record

### Publication Date

2025-01 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL, EVALUATION

### Languages

English subtask; multilingual test set in 15 languages, among them Italian,
German, Spanish, Dutch, Chinese, Japanese, Russian and Arabic.

### Claims Relevant to Project

Overview of a shared task on binary detection, with a monolingual English
subtask (36 teams) and a multilingual subtask (27 teams).

Full text and the appendix tables on data (arXiv 2501.11012v2, 2026-12-24;
AUTHOR-REPORTED): Best macro-F1: 83.07 in English (baseline 73.42) and 79.16
in the multilingual subtask (baseline 74.16, passed by seven teams only).
For the top team accuracy is 88.3 in German, 89.5 in Spanish, 82.2 in Dutch,
94.2 in Chinese and 77.0 in Japanese (600 texts). Several teams lose 8 to 15
points when the generator is given better prompts.

**Italian needs care.** The 5,296 test texts are news from one source, with
one generator. Nearly every system stops at an accuracy of 52.9%, and one
reaches 78.3%. The authors' prose calls this competitive; their Table 11
does not support that. INFERENCE: 52.9% is the share of machine texts in
that test (2,800 of 5,296), and Table 13 lists no human Italian text in the
training data, so most systems probably label every Italian text as
machine-written. The result would then measure a gap in the training data,
not the difficulty of Italian.

### Methodology

Shared task with common data and rankings.

### Limitations

Full text read (main body, and the data tables of the appendix). The arXiv version was read,
not compared with the published one. Two classes only; possible leakage
between public sources; overlap of the datasets is not analysed.

### Relevance

Multi-team comparison on common data, which KB-008 names as missing outside
English.

### Potential Project Impact

Research (R04, R05, R08)

### Reproducibility

Available (texts and labels described as public on GitHub; not opened)

### Status

PARTIALLY_RELEVANT — record verified, full text read (main body)

---

## R-0127 — EvoBench: Towards Real-world LLM-Generated Text Detection Benchmarking for Evolving Large Language Models

### Citation

Xiao Yu, Yi Yu, Dongrui Liu, Kejiang Chen, Weiming Zhang, Nenghai Yu, Jing
Shao. "EvoBench: Towards Real-world LLM-Generated Text Detection
Benchmarking for Evolving Large Language Models." Findings of the
Association for Computational Linguistics: ACL 2025, July 2025, pp.
14605-14620.

### Source

https://aclanthology.org/2025.findings-acl.754/ ; DOI 10.18653/v1/2025.findings-acl.754

### Publication Date

2025-07 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

Not found in the consulted text.

### Claims Relevant to Project

Dynamic benchmark covering 7 LLM families and 29 versions, both updates over
time and derived models (fine-tuning, pruning). All 14 detection methods
tested struggle to generalize to evolving LLMs (AUTHOR-REPORTED).

Text consulted (publisher PDF, 2026-12-24; AUTHOR-REPORTED): 29 versions of
7 model families, 5 datasets, 21,750 machine texts. Example of drift: the
score of Fast-DetectGPT falls from 0.8003 to 0.7422 between versions of
GPT-4o, and from 0.91 to 0.65 for a Claude Haiku model; a pruned Llama model
gives 0.61.

### Methodology

Benchmark plus a metric of generalization across versions of the same model
family.

### Limitations

Figures rechecked in the publisher's PDF (2026-12-24, third pass); the rest
of the text was not read line by line. Measures drift of the generating
models, not drift of the detectors themselves.

### Relevance

Direct evidence for Q-006: a detector result ages when generators are
updated, even if the detector does not change. Supports DEC-007.

### Potential Project Impact

Research (R04, R07); Validation (re-evaluation triggers)

### Reproducibility

Available (code linked at github.com/happy-Moer/EvoBench; not opened)

### Status

RELEVANT — record verified, figures rechecked in the text

---

## R-0128 — Formatting and Surface Feature Confounds in AI Text Detection: A Clever Hans Effect

### Citation

Koel Dutta Chowdhury, Cristina España-Bonet, Josef Van Genabith. "Formatting
and Surface Feature Confounds in AI Text Detection: A Clever Hans Effect."
Findings of the Association for Computational Linguistics: EMNLP 2026,
October 2026, pp. 22266-22277.

### Source

https://aclanthology.org/2026.findings-emnlp.1051/ ; DOI 10.18653/2026.findings-emnlp.1051

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

English (RAID, the English part of M4, and a news dataset).

### Claims Relevant to Project

Surface form alone strongly separates human from machine text in three
detection benchmarks, but the learned patterns differ between benchmarks.
Detector scores are substantially predictable from surface form, although
detectors keep some signal beyond it. Benchmark performance alone does not
show a stable, transferable signal of machine generation.

Text consulted (publisher PDF, 2026-12-24; AUTHOR-REPORTED): A classifier
that sees only 86 formatting and surface features reaches an AUROC of 0.974,
0.968 and 0.999 inside the three benchmarks, and 0.281 to 0.72 when moved
from one benchmark to another. Those features explain up to 69%, 60% and 77%
of the variance of the scores of ten detectors. Normalising paragraphs
lowers one detector from 0.842 to 0.812 and another from 0.673 to 0.649, and
leaves the others almost unchanged.

### Methodology

Surface-feature classifiers and controlled reformatting on three benchmarks.

### Limitations

Figures rechecked in the publisher's PDF (2026-12-24, third pass); the rest
of the text was not read line by line. English only. Three benchmarks.
Causal effects are described as partial and detector-specific.

### Relevance

Direct evidence for Q-003: a good benchmark score is not sufficient
evidence. Consistent with R-0087 (benchmark contamination) and R-0089.

### Potential Project Impact

Research (R07, R08); Validation (detector protocol)

### Reproducibility

Unknown (no code link found)

### Status

RELEVANT — record verified, figures rechecked in the text

---

## R-0129 — Shortcut-Controlled Evaluation for AI-Generated Text Detection

### Citation

Hee-Young Jung, Jae-Eon Ahn, Seong-Jin Park, Kang-Min Kim.
"Shortcut-Controlled Evaluation for AI-Generated Text Detection."
Proceedings of the 2026 Conference on Empirical Methods in Natural Language
Processing, October 2026, pp. 49501-49530.

### Source

https://aclanthology.org/2026.emnlp-main.2177/ ; DOI 10.18653/2026.emnlp-main.2177

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

Not established in the consulted text.

### Claims Relevant to Project

A logistic regression using only surface shortcut features performs strongly
on existing benchmarks. Existing detectors lose performance consistently
when the shortcuts are removed. Presents a shortcut-controlled benchmark,
AIGT-SignalBench.

Text consulted (publisher PDF, first 100,000 of about 118,000 characters,
2026-12-24; AUTHOR-REPORTED): A logistic regression on nine shortcut
features falls from an AUROC of 0.884 to 0.528 once the shortcuts are
controlled. Zero-shot detectors lose 0.214 to 0.286 on average, trained
detectors 0.097 to 0.123. The controlled benchmark has 1,260 texts, 7
domains and 6 generators.

### Methodology

Decomposition of detection signals; controlled benchmark.

### Limitations

Figures rechecked in the publisher's PDF (2026-12-24, third pass); the rest
of the text was not read line by line. Small benchmark; the authors state
that not every shortcut is removed.

### Relevance

Second source, by a different author group, for the confound reported in
R-0128: two papers from the same month reach the same conclusion.

### Potential Project Impact

Research (R07, R08); Validation (detector protocol)

### Reproducibility

Unknown (not established)

### Status

RELEVANT — record verified, figures rechecked in the text

---

## R-0130 — Almost AI, Almost Human: The Challenge of Detecting AI-Polished Writing

### Citation

Shoumik Saha, Soheil Feizi. "Almost AI, Almost Human: The Challenge of
Detecting AI-Polished Writing." Findings of the Association for
Computational Linguistics: ACL 2025, July 2025, pp. 25414-25431.

### Source

https://aclanthology.org/2025.findings-acl.1303/ ; DOI 10.18653/v1/2025.findings-acl.1303

### Publication Date

2025-07 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

English texts; the paper does not state the language explicitly.

### Claims Relevant to Project

Twelve detectors on 15K samples with different degrees of AI polishing
(APT-Eval). Detectors frequently flag even minimally polished human text as
AI-generated, and do not separate degrees of AI involvement well
(AUTHOR-REPORTED).

Full text (arXiv 2502.15666v2, 2026-12-24; AUTHOR-REPORTED): 14.7K samples
built from 300 human texts in 6 domains, with 5 polishing models. Thresholds
were tuned first, to a false-positive rate of 1% to 8% on untouched human
text. One detector goes from 6.83% on untouched text to 40.87% on extremely
lightly polished text, and flags 26.85% of texts with 1% of words changed.
With one weaker polishing model, extremely light edits are flagged by three
commercial detectors in 32.31%, 42.56% and 64.71% of cases. Another detector
flags 47.69% of lightly and 51.98% of heavily polished texts, so it does not
measure the degree of AI use.

### Methodology

Dataset of human texts refined at controlled levels of AI involvement.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Few source texts (300). Commercial
detectors were measured at one moment.

### Relevance

Light AI revision of human text is the ordinary case for this project's
users. A binary human/AI label does not describe it.

### Potential Project Impact

Research (R04); Scientific Specification (what a detection result may claim)

### Reproducibility

Available (github.com/ShoumikSaha/ai-polished-text; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0131 — When AI-Text Detectors Become Evidence: Rethinking Detection for Human Decisions

### Citation

Jiatao Li, Mao Ye, Xinyu Hu, Cheng Peng, Xunjian Yin, Xiaojun Wan. "When
AI-Text Detectors Become Evidence: Rethinking Detection for Human
Decisions." Findings of the Association for Computational Linguistics: EMNLP
2026, October 2026, pp. 32727-32757.

### Source

https://aclanthology.org/2026.findings-emnlp.1539/ ; DOI 10.18653/2026.findings-emnlp.1539

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

English.

### Claims Relevant to Project

Argues that detection should be evaluated as decision support and not as
proof of authorship. In a controlled user study, participants given evidence
records had decision accuracy 19.8 points higher than with a score alone and
11.3 points higher than with score plus explanation; overtrust when the
detector was wrong was 17.8 and 18.3 points lower (AUTHOR-REPORTED).

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): 90 participants were
kept, 30 per group, each judging the same 18 texts. Accuracy was 54.3% with
a score alone, 62.8% with score and explanation, 74.1% with evidence
records. People trusted a wrong detector in 64.4%, 65.0% and 46.7% of cases.

False accusations were 23.3%, 33.3% and 17.8%: adding a generic explanation
to the score raised accuracy but did not lower false accusations. An audit
found 79 of 90 evidence records (87.8%) fully in order. The authors'
detector has a mean accuracy of 83.93, the best baseline 77.78.

### Methodology

Position, system (AGENT-XTrust), detector benchmark on three domains and
four generators, evidence audit, controlled user study with separate groups.

### Limitations

Full text read (main body; appendices not read). The evaluated system is the
authors' own. Each group saw a different detector as well as a different
interface, so the effect of the evidence alone is not isolated. Unedited
texts only; 18 items.

### Relevance

Supports KB-002 and the reporting design: show local evidence, not a bare
score.

### Potential Project Impact

Architecture (REPORTING-ARCHITECTURE); Scientific Specification

### Reproducibility

Partial (code linked at github.com/leejamesss/AGENT-XTrust; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0132 — Style as a Confound: False Positives in AI Detection of Non-Native Academic Writing

### Citation

Hyeonchu Park, Gahye Jeong, Bugeun Kim. "Style as a Confound: False
Positives in AI Detection of Non-Native Academic Writing." Proceedings of
the 2026 Conference on Empirical Methods in Natural Language Processing:
Industry Track, October 2026, pp. 1872-1887.

### Source

https://aclanthology.org/2026.emnlp-industry.109/ ; DOI 10.18653/2026.emnlp-industry.109

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

English (academic writing by non-native authors).

### Claims Relevant to Project

135,389 document pairs from a professional editing service (2018-2025):
non-native manuscripts and their edited versions. For 13 detectors,
false-positive rates on human text ranged from 0.0% to 100.0%. The same
edits raised scores in some detectors and lowered them in others; score
changes correlated with the extent of editing (AUTHOR-REPORTED).

Full text (arXiv 2608.26710v1, 2026-12-24; AUTHOR-REPORTED): False-positive
rates on manuscripts written before ChatGPT: 88% to 100% for six older or
statistical detectors, 25.2% and 19.9% for two recent zero-shot detectors,
16.7% for a trained one, and below 1% for four others. After professional
human editing the two zero-shot detectors rise to 31.6% and 27.3%, while the
trained one falls to 7.6%. The amount of editing explains at most 4.1% of
the variation in score.

### Methodology

Paired comparison that controls for content and authorship.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Data from a single service. Absolute
rates depend on the thresholds used. No machine-written control texts, so
nothing is measured about detection. No commercial detector.

### Relevance

Extends R-0022 and R-0023 with a design that holds author and content fixed;
relevant to DCQ-007 (bias against non-native writers).

### Potential Project Impact

Research (R04, R07); Scientific Specification (FPR claims)

### Reproducibility

Unknown (no release found in the main body)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0133 — Different Time, Different Language: Revisiting the Bias Against Non-Native Speakers in GPT Detectors

### Citation

Adnan Al Ali, Jindřich Helcl, Jindřich Libovický. "Different Time, Different
Language: Revisiting the Bias Against Non-Native Speakers in GPT Detectors."
Proceedings of the 19th Conference of the European Chapter of the
Association for Computational Linguistics (Volume 4: Student Research
Workshop), March 2026, pp. 277-291.

### Source

https://aclanthology.org/2026.eacl-srw.20/ ; DOI 10.18653/v1/2026.eacl-srw.20

### Publication Date

2026-03 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Czech; one check on English essays.

### Claims Relevant to Project

In Czech, texts by non-native speakers do not have lower perplexity than
texts by native speakers, and detectors from three families show no
systematic bias against non-native speakers (AUTHOR-REPORTED).

Full text (arXiv 2602.05769v1, 2026-12-24; AUTHOR-REPORTED): Entropy is
higher in texts by non-native writers than in those by young native writers
(3.48 against 3.19). On the English essays used by the earlier study on this
bias, the commercial detector tested still flags 23.1% of non-native texts
and none of the native ones; the earlier study reported a mean of 61.3%. The
absence of bias therefore holds for Czech, not in general.

### Methodology

Perplexity analysis and tests of three detector families.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. One main language, not among the 13
project targets. Samples of at most 100 texts, 29 for the advanced learners.
Student research workshop paper.

### Relevance

Contradicts a generalization of R-0022 to other languages. For newer detectors
on English the gap is smaller, but does not disappear. Both findings are preserved, per RESEARCH-MAP.md §22.

### Potential Project Impact

Research (R04, R05); DCQ-007 wording

### Reproducibility

Unknown (no release found in the main body)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0134 — Reliably Bounding False Positives: A Zero-Shot Machine-Generated Text Detection Framework via Multiscaled Conformal Prediction

### Citation

Xiaowei Zhu, Yubing Ren, Yanan Cao, Xixun Lin, Fang Fang, Yangxi Li.
"Reliably Bounding False Positives: A Zero-Shot Machine-Generated Text
Detection Framework via Multiscaled Conformal Prediction." Proceedings of
the 63rd Annual Meeting of the Association for Computational Linguistics
(Volume 1: Long Papers), July 2025, pp. 12298-12319.

### Source

https://aclanthology.org/2025.acl-long.601/ ; DOI 10.18653/v1/2025.acl-long.601

### Publication Date

2025-07 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, EVALUATION

### Languages

Chinese and English.

### Claims Relevant to Project

Uses conformal prediction to put an upper bound on the false-positive rate
of zero-shot detectors. Applied directly, it bounds the rate but
significantly reduces detection; a multiscaled variant is proposed to
recover it (AUTHOR-REPORTED). Presents a calibration dataset, RealDet.

Full text (arXiv 2505.05084v2, 2026-12-24; AUTHOR-REPORTED): The bound is
computed separately for groups of texts of similar length, from 5,000 human
texts. At a false-positive rate of 0.5% on the authors' dataset, detection
rises from 70.16% to 84.34% for one zero-shot detector and from 51.22% to
69.32% for another. The guarantee holds only when the text comes from the
same distribution as the calibration texts. The authors oppose punitive use.

### Methodology

Conformal calibration on human-written text.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. The guarantee is lost when the text
differs from the calibration data. Does not address prevalence (R-0086). Two
languages.

### Relevance

A method for stating a false-positive bound instead of a fixed threshold;
candidate input for Q-003 and Q-004.

### Potential Project Impact

Research (R07); Validation (statistical methodology)

### Reproducibility

Unknown (dataset described; release not checked)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0135 — Interpretable Predictability-Based AI Text Detection: A Replication Study

### Citation

Adam Skurla, Dominik Macko, Jakub Simko. "Interpretable Predictability-Based
AI Text Detection: A Replication Study." Findings of the Association for
Computational Linguistics: EMNLP 2026, October 2026, pp. 43613-43633.

### Source

https://aclanthology.org/2026.findings-emnlp.2049/ ; DOI 10.18653/2026.findings-emnlp.2049

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

AI-DETECTION, REPRODUCIBILITY

### Languages

English, Spanish.

### Claims Relevant to Project

Replicates and extends a system from the AuTexTification shared task
(compare R-0055, R-0056). Exact replication was not possible, because of
data splits, model availability and missing details. Added stylometric
features stay within seed variance once predictability-based features are
used.

Full text (arXiv 2603.15034v2, 2026-12-24; AUTHOR-REPORTED): The replicated
scores differ from the published ones by 0.008 to 0.070 F1 points. Reported
causes: a different data split, Spanish models no longer available, and
early stopping missing from the released code. A single multilingual
configuration is comparable on detection and better on attribution.

### Methodology

Replication over three random seeds, with ablation.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Concerns attribution as well as
detection; one system; three random seeds.

### Relevance

Direct evidence on reproducibility: record splits, model versions and seeds.

### Potential Project Impact

Research (R07); Data (experiment integrity)

### Reproducibility

Partial (documented by the authors as incomplete)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0136 — MASH: Evading Black-Box AI-Generated Text Detectors via Style Humanization

### Citation

Yongtong Gu, Songze Li, Xia Hu. "MASH: Evading Black-Box AI-Generated Text
Detectors via Style Humanization." Findings of the Association for
Computational Linguistics: ACL 2026, July 2026, pp. 29749-29769.

### Source

https://aclanthology.org/2026.findings-acl.1487/ ; DOI 10.18653/v1/2026.findings-acl.1487

### Publication Date

2026-07 (day not given); record verified 2026-12-24.

### Category

ADVERSARIAL-ROBUSTNESS, TEXT-TRANSFORMATION

### Languages

English.

### Claims Relevant to Project

Black-box evasion by style transfer (MASH). Average attack success rate of
92% over 6 datasets and 5 detectors, 24 points on average above the
strongest baselines (AUTHOR-REPORTED).

Text read in part (arXiv 2601.08564v2, 2026-12-24; AUTHOR-REPORTED): Against
commercial detectors the average success is 89%. It is near zero on one
dataset when the attack is moved to another domain. Training the detector
against the attack brings the success rate from 92% to near zero, but costs
18.7% of accuracy on clean texts.

### Methodology

Supervised fine-tuning, preference optimization and refinement at inference.

### Limitations

Main results read in part (method, main tables, limitations). The arXiv
version was read, not compared with the published one. Single group; English
only. Registered as evidence of detector fragility only.

### Relevance

A peer-reviewed measurement of the humanizer risk that KB-009 could trace
only to secondary sources. It does not confirm the specific figure in
KB-009.

### Potential Project Impact

Research (R04, R06); Security

### Reproducibility

Partial (code linked in the abstract; not opened)

### Status

PARTIALLY_RELEVANT — record verified, main results read in part

---

## R-0137 — The Provenance Horizon: Short Regulated Text Resists Reliable Watermarking Under Editing

### Citation

Yanmin Zhao, Jikun Wu, Tengjiao Zheng, Yang Liu, Dongxin Guo, SM Yiu. "The
Provenance Horizon: Short Regulated Text Resists Reliable Watermarking Under
Editing." Proceedings of the 2026 Conference on Empirical Methods in Natural
Language Processing, October 2026, pp. 41316-41333.

### Source

https://aclanthology.org/2026.emnlp-main.1813/ ; DOI 10.18653/2026.emnlp-main.1813

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, EVALUATION

### Languages

English (financial filings and earnings calls).

### Claims Relevant to Project

Proves that a bounded-distortion watermark acting on the token distribution
cannot, below a critical text length, at once avoid flagging third-party
writing, survive routine edits and work on short outputs. The authors
estimate that most sentence-length regulated outputs fall below that length
under realistic paraphrase. A tamper-evident log with calibrated retrieval
avoids the barrier for false positives, without a guarantee on coverage.

Text consulted (publisher PDF, 2026-12-24; AUTHOR-REPORTED): Detection rate
at 100 tokens and a false-positive rate of 1%, for a common watermark: 0.99
unedited, 0.86 after light edits, 0.27 and 0.14 after two kinds of
paraphrase, 0.05 after repeated paraphrase. A second scheme behaves alike
(0.98 to 0.04); the most robust falls from 0.98 to 0.11. Looking the text up
in a log keeps 1.00 to 0.79. The authors' example of a critical length is
about 216 tokens, under assumed parameters.

### Methodology

Theoretical lower bound with a matching bound for one watermark family under
a simplified edit channel.

### Limitations

Figures rechecked in the publisher's PDF (2026-12-24, third pass); the rest
of the text was not read line by line. One domain, one main model of 6.7
billion parameters. The bound is proven for the simplified channel; for
realistic paraphrase it is an estimate. The authors state that the barrier
appears at negligible distortion, not at deployed budgets.

### Relevance

Formal support for caution on short text (S04 FID-082); relevant to the
limits disclosed in R-0042.

### Potential Project Impact

Research (R02, R03); Scientific Specification (short-text limits)

### Reproducibility

Partial (theory; code for the experiments linked at
github.com/phx0i/provenance-horizon, not opened)

### Status

RELEVANT — record verified, figures rechecked in the text

---

## R-0138 — Sandcastles in the Storm: Revisiting the (Im)possibility of Strong Watermarking

### Citation

Fabrice Y Harel-Canada, Boran Erol, Connor Choi, Jason Liu, Gary Jiarui
Song, Nanyun Peng, Amit Sahai. "Sandcastles in the Storm: Revisiting the
(Im)possibility of Strong Watermarking." Proceedings of the 63rd Annual
Meeting of the Association for Computational Linguistics (Volume 1: Long
Papers), July 2025, pp. 29698-29735.

### Source

https://aclanthology.org/2025.acl-long.1436/ ; DOI 10.18653/v1/2025.acl-long.1436

### Publication Date

2025-07 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS

### Languages

English data; the text read does not state the language as a choice.

### Claims Relevant to Project

Tests the assumptions behind the impossibility result for strong
watermarking (R-0096). Automated random-walk attacks removed watermarks 26%
of the time, 10% under human quality review; quality detectors misjudged
edits (77% accuracy) (AUTHOR-REPORTED).

Full text (arXiv 2505.06827v1, 2026-12-24; AUTHOR-REPORTED): Three
watermarks, 270 watermarked texts from one model. Average attack success
26.13%, and 10.47% when a successful attack must also keep quality: people
judged 59.52% of the reviewed successes degraded. The best automatic quality
judge has an F1 of 77.4%.

### Methodology

Large-scale experiments with human-validated assessment.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Three schemes, one generator, ten
volunteer annotators. Covers random-walk attacks only, not LLM paraphrasing
(R-0039) or translation (R-0065, R-0066).

### Relevance

Qualifies R-0096: a theoretical impossibility is not a measured removal
rate. Both are preserved.

### Potential Project Impact

Research (R02, R03)

### Reproducibility

Unknown (no release found in the main body)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0139 — EntroBench: Evaluating LLM Watermarking Under Multi-Entropy Scenarios and Practical User Operations

### Citation

Pengyuan Qin, Linnan Tu, Yuhan Ke, Hefei Ling. "EntroBench: Evaluating LLM
Watermarking Under Multi-Entropy Scenarios and Practical User Operations."
Findings of the Association for Computational Linguistics: ACL 2026, July
2026, pp. 42101-42118.

### Source

https://aclanthology.org/2026.findings-acl.2089/ ; DOI 10.18653/v1/2026.findings-acl.2089

### Publication Date

2026-07 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, EVALUATION

### Languages

English, plus one Chinese-to-English translation task.

### Claims Relevant to Project

Benchmark of 8 watermarking methods over 3 entropy levels and 7 tasks. No
method performs consistently across entropy levels, detectability trades off
with output quality, and common non-adversarial user operations
substantially degrade the signal.

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): the eight methods
were first tuned to find 98% of marked texts at a false-positive rate of 1%
on ordinary web text. With the same settings, average detection over the
seven tasks falls to between 28.6% and 57.5%. In translation, mathematics
and code single methods range from 1.5% to 53%.

After ordinary requests to a second model, detection is 2.6% to 49.4% for a
summary, 2.8% to 59.8% for bullet points and 1.0% to 20.0% when only the
code is kept (Qwen2.5-14B). No method keeps quality in every task.

### Methodology

Benchmark with hyper-parameter search on an anchored dataset.

### Limitations

Full text read (main body; appendices not read). Three simulated user
operations and few models. One results table prints the same method name
twice.

### Relevance

Ordinary editing, not only attack, weakens watermarks; low-entropy text such
as facts and numbers is a distinct condition.

### Potential Project Impact

Research (R02, R03, R08)

### Reproducibility

Available (code and data linked in the abstract; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0140 — DITTO: A Spoofing Attack Framework on Watermarked LLMs via Knowledge Distillation

### Citation

Hyeseon An, Shinwoo Park, Suyeon Woo, Yo-Sub Han. "DITTO: A Spoofing Attack
Framework on Watermarked LLMs via Knowledge Distillation." Proceedings of
the 19th Conference of the European Chapter of the Association for
Computational Linguistics (Volume 1: Long Papers), March 2026, pp.
4922-4936.

### Source

https://aclanthology.org/2026.eacl-long.229/ ; DOI 10.18653/v1/2026.eacl-long.229

### Publication Date

2026-03 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, SECURITY

### Languages

English data; the text read does not state the language as a choice.

### Claims Relevant to Project

Spoofing attack (DITTO): a model distilled from a watermarked model
reproduces its watermark, so text can be falsely attributed to the victim
model.

Full text (arXiv 2510.10987v3, 2026-12-24; AUTHOR-REPORTED): At a
false-positive rate of 1%, text from the imitating model is accepted as the
victim's in 70% of cases for an 8-billion-parameter victim model and 99% for
a smaller one. Against a deployed-type scheme the result depends on the
dataset: 84% to 89% on one, 13% and 6% on another. Across model families:
43% to 55%. No defence is proposed.

### Methodology

Knowledge distillation from a watermarked teacher; uses the effect described
in R-0045.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Quality is measured by perplexity only.
Open models only.

### Relevance

A detected watermark does not prove which model wrote a text. Adds a route
to the spoofing evidence of R-0015 and R-0040.

### Potential Project Impact

Research (R03); Security

### Reproducibility

Available (github.com/hsannn/ditto; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0141 — Rethinking LLM Watermark Detection in Black-Box Settings: A Non-Intrusive Third-Party Framework

### Citation

Zhuoshang Wang, Yubing Ren, Yanan Cao, Fang Fang, Xiaoxue Li, Li Guo.
"Rethinking LLM Watermark Detection in Black-Box Settings: A Non-Intrusive
Third-Party Framework." Findings of the Association for Computational
Linguistics: ACL 2026, July 2026, pp. 19773-19790.

### Source

https://aclanthology.org/2026.findings-acl.990/ ; DOI 10.18653/v1/2026.findings-acl.990

### Publication Date

2026-07 (day not given); record verified 2026-12-24.

### Category

WATERMARKING

### Languages

English data; the text read does not state the language as a choice.

### Claims Relevant to Project

Third-party watermark verification without the provider's key (TTP-Detect),
framed as relative hypothesis testing with a proxy model (AUTHOR-REPORTED
performance).

Text read in part (arXiv 2603.14968v2, 2026-12-24; AUTHOR-REPORTED): The
verifier does not need the key, but does need the provider to generate
reference texts with and without the watermark. AUC above 0.99 for one
common scheme, 0.896 to 0.957 for a second, 0.826 to 0.920 for a third;
weaker for schemes that do not distort the distribution.

### Methodology

Black-box detection with a proxy model and relative measurements.

### Limitations

Main results read in part (method, main tables, limitations). The arXiv
version was read, not compared with the published one. Not usable by a third
party without the provider's cooperation. English only.

### Relevance

Addresses in part the key-agnostic detection question that KB-010 left open:
the provider must still cooperate. R-0042
describes a deployment that can be checked only with the provider's key.

### Potential Project Impact

Research (R03); Architecture (external evidence)

### Reproducibility

Unknown (no release found in the parts read)

### Status

PARTIALLY_RELEVANT — record verified, main results read in part

---

## R-0142 — Factuality Beyond Coherence: Evaluating LLM Watermarking Methods for Medical Texts

### Citation

Rochana Prih Hastuti, Rian Adam Rajagede, Mansour Al Ghanim, Mengxin Zheng,
Qian Lou. "Factuality Beyond Coherence: Evaluating LLM Watermarking Methods
for Medical Texts." Findings of the Association for Computational
Linguistics: EMNLP 2025, November 2025, pp. 15129-15147.

### Source

https://aclanthology.org/2025.findings-emnlp.818/ ; DOI 10.18653/v1/2025.findings-emnlp.818

### Publication Date

2025-11 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, SEMANTIC-PRESERVATION

### Languages

English data; the text read does not state the language as a choice.

### Claims Relevant to Project

Current watermarking methods substantially compromise factual accuracy in
medical text, because they reweight low-entropy tokens that often carry key
terminology (AUTHOR-REPORTED). Proposes a factuality-weighted score.

Full text (arXiv 2509.07755v2, 2026-12-24; AUTHOR-REPORTED): Four watermarks
on medical language models of about 7 billion parameters. A model used as
judge lowers its scores by 12.42% for relevance, 11.58% for coherence and
11.09% for accuracy on average. Automatic consistency metrics hardly move
(less than 1%), so they do not see this damage. On summaries of fewer than
100 tokens a common scheme is detected in 57% of cases with one model and 9%
with another.

### Methodology

LLM judge plus human validation.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. One domain; the composite score is the
authors' own. Quality is judged mostly by a model; six human respondents, on
one task and one scheme.

### Relevance

Watermarking itself can alter facts, not only later rewriting: relevant to
FID-003 and to numeric integrity.

### Potential Project Impact

Research (R02, R06); Scientific Specification (S04)

### Reproducibility

Partial (code linked at github.com/rochanaph; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0143 — Evaluating LLM Watermarking for Clinical EHR: Detectability, Style Shifts, and Helpfulness

### Citation

Rochana Prih Hastuti, Rian Adam Rajagede, Mengxin Zheng, Qian Lou.
"Evaluating LLM Watermarking for Clinical EHR: Detectability, Style Shifts,
and Helpfulness." Proceedings of the 2026 Conference on Empirical Methods in
Natural Language Processing, October 2026, pp. 58616-58639.

### Source

https://aclanthology.org/2026.emnlp-main.2579/ ; DOI 10.18653/2026.emnlp-main.2579

### Publication Date

2026-10 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, SEMANTIC-PRESERVATION

### Languages

English (INFERENCE from the datasets; not stated).

### Claims Relevant to Project

Five watermarking methods on two tasks that simplify clinical notes.
Detection rates are 7.7%-24.2% with default parameters, against more than
90% in narrative tasks; tuning for detection lowers helpfulness by
24.6%-32.5% (AUTHOR-REPORTED).

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): Llama 3 8B, five
types of clinical note, first 200 tokens of each output. Tuning raises
detection to between 72.7% and 93.0% for the three methods that respond to
it. The helpfulness loss of 24.6% to 32.5% is judged by a language model; a
traditional formula gives 4.7% to 11.8%.

In the outputs judged less helpful despite high automatic accuracy, proper
nouns fell by 20.9% and generic nouns rose by 12.4%. The authors consider
the content still accurate but less specific.

### Methodology

Task-based evaluation of accuracy, style and readability.

### Limitations

Full text read (main body; appendices not read). One domain and one main
model. The abstract gives 7.7% as the lowest default detection rate, a table
gives 4.0% for one note type. The averages include two methods that detect
almost nothing. Three health professionals checked 120 items, for one method
only. Shares authors with R-0142, so it is not independent corroboration.

### Relevance

Detection rates measured on narrative text do not transfer to constrained
transformation tasks.

### Potential Project Impact

Research (R02, R03, R07)

### Reproducibility

Partial (code linked at github.com/rochanaph/style-eval-wllm; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0144 — Addressing Tokenization Inconsistency in Steganography and Watermarking Based on Large Language Models

### Citation

Ruiyi Yan, Yugo Murawaki. "Addressing Tokenization Inconsistency in
Steganography and Watermarking Based on Large Language Models." Proceedings
of the 2025 Conference on Empirical Methods in Natural Language Processing,
November 2025, pp. 7076-7098.

### Source

https://aclanthology.org/2025.emnlp-main.361/ ; DOI 10.18653/v1/2025.emnlp-main.361

### Publication Date

2025-11 (day not given); record verified 2026-12-24.

### Category

WATERMARKING

### Languages

English, Japanese, Chinese (one model each).

### Claims Relevant to Project

Differences between generation-time and detection-time tokenization weaken
watermark detection. The tokens responsible are infrequent and temporary; a
post-hoc rollback method improves detectability and robustness
(AUTHOR-REPORTED).

Full text (arXiv 2508.20718v1, 2026-12-24; AUTHOR-REPORTED): At 100 tokens
the mismatch touches 17.7% of texts with the English model, 9.6% with the
Japanese one and 18.1% with the Chinese one; it grows with length. Fewer
than 0.5% of tokens are involved. The gain in watermark detection from the
rollback method is small, as the authors state.

### Methodology

Analysis of inconsistent tokens and proposed corrections.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. One model per language, so language and
model cannot be separated.

### Relevance

One of the four papers that KB-010 listed as identified but unread; now read.

### Potential Project Impact

Research (R02, R03)

### Reproducibility

Available (github.com/ryehr/Consistency; not opened)

### Status

PARTIALLY_RELEVANT — record verified, full text read (main body)

---

## R-0145 — Synthetic Text Detection in the Age of Large Language Models: Watermark vs. Automatic Detection

### Citation

Adaku Uchendu. "Synthetic Text Detection in the Age of Large Language
Models: Watermark vs. Automatic Detection." Proceedings of the 64th Annual
Meeting of the Association for Computational Linguistics (Volume 6: Industry
Track), July 2026, pp. 113-126.

### Source

https://aclanthology.org/2026.acl-industry.9/ ; DOI 10.18653/v1/2026.acl-industry.9

### Publication Date

2026-07 (day not given); record verified 2026-12-24.

### Category

WATERMARKING, AI-DETECTION, EVALUATION

### Languages

English (INFERENCE from the datasets; not stated).

### Claims Relevant to Project

Compares six watermark schemes with two automatic detectors on original and
altered text. No detector is best in all scenarios; automatic detectors do
better on short text, watermark detectors do better against the word-level
attack.

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): on texts of fewer
than 100 words watermarks are detected in less than 10% of cases, with one
exception (about 60% for UPV on the smallest model); above 450 words in more
than 90%. The trained detector MAGE finds 86% to 98% of the short texts, the
zero-shot detector Binoculars 55% to 80%.

Replacing letters with look-alikes defeats almost every detector. Against
misspellings four watermarks hold and the automatic detectors fail. Against
paraphrase only MAGE holds.

### Methodology

Qwen2.5 in six sizes (1.5B to 72B), six watermarks, two automatic detectors,
three alterations; 1,066 short and 1,035 long prompts.

### Limitations

Full text read (main body; appendices not read). No human-written text was tested
(the unmarked texts were generated too), so there is no false-positive rate
on human writing: a detector that calls everything
generated would score well. One watermark (TS) also flags texts without a
mark, so its robustness is partly an artefact. Most results are readable
only from plots. One model family; single author.

### Relevance

One of the few direct comparisons of the two families that this project
studies separately (R03, R04).

### Potential Project Impact

Research (R03, R04, R07)

### Reproducibility

Unknown (not stated in the abstract)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0146 — Stress Testing Factual Consistency Metrics for Long-Document Summarization

### Citation

Zain Muhammad Mujahid, Dustin Wright, Isabelle Augenstein. "Stress Testing
Factual Consistency Metrics for Long-Document Summarization." Proceedings of
the 64th Annual Meeting of the Association for Computational Linguistics
(Volume 1: Long Papers), July 2026, pp. 31914-31933.

### Source

https://aclanthology.org/2026.acl-long.1472/ ; DOI 10.18653/v1/2026.acl-long.1472

### Publication Date

2026-07 (day not given); record verified 2026-12-24.

### Category

SEMANTIC-PRESERVATION, EVALUATION

### Languages

English.

### Claims Relevant to Project

Six widely used reference-free factuality metrics give inconsistent scores
to semantically equivalent summaries when these are paraphrased, simplified,
compressed, given synonyms or logically equivalent negations. Reliability
falls for information-dense claims; no metric is consistent in long
contexts.

Full text (arXiv 2511.07689v2, 2026-12-24; AUTHOR-REPORTED): Metrics tested:
BARTScore, SummaC-Conv, SummaC-ZS, AlignScore, UniEval, MiniCheck.
AlignScore and SummaC-ZS are the least reliable; UniEval and MiniCheck are
relatively robust, but also fail on logically equivalent negations. Giving
the metric more source context helps most of them. Information-dense claims
score lower on two datasets and higher on the third, which qualifies the
abstract.

### Methodology

Seven factuality-preserving perturbations on three long-document datasets.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Summaries of long documents, not
rewriting of a full text. English only. The altered texts were written by a
model and checked by another, not by people; no comparison with human
judgement.

### Relevance

Partly fills the gap stated in KB-012: tests factuality metrics under
paraphrase. Bears on Q-001: a similarity or factuality score can move while
the meaning does not.

### Potential Project Impact

Research (R06); Scientific Specification (S04)

### Reproducibility

Partial (github.com/zainmujahid/metricEval-longSum; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0147 — Multilingual Self-Taught Faithfulness Evaluators

### Citation

Carlo Alfano, Aymen Al Marjani, Zeno Jonke, Amin Mantrach, Saab Mansour,
Marcello Federico. "Multilingual Self-Taught Faithfulness Evaluators."
Findings of the Association for Computational Linguistics: EACL 2026, March
2026, pp. 5035-5051.

### Source

https://aclanthology.org/2026.findings-eacl.266/ ; DOI 10.18653/v1/2026.findings-eacl.266

### Publication Date

2026-03 (day not given); record verified 2026-12-24.

### Category

SEMANTIC-PRESERVATION, MULTILINGUAL

### Languages

English, French, German, Spanish, Hindi, Arabic, Italian.

### Claims Relevant to Project

Framework (STEMF) to train faithfulness evaluators from synthetic
multilingual data only. Reports improvement over existing baselines,
including English evaluators and translation-based approaches; evaluator
quality follows the general language ability of the model (AUTHOR-REPORTED).

Text read in part (arXiv 2507.20752v1, 2026-12-24; AUTHOR-REPORTED): Average
balanced accuracy rises from 65.1 to 77.4 for one open model and from 75.6
to 78.5 for another; a specialised English evaluator has 76.1 and a model of
72 billion parameters, untrained, has 80.0. Training on English data alone
gives the best average gain. In Italian the best evaluator reaches 85.0, on
machine-translated data. Translating the text to English first often lowers
the result.

### Methodology

Synthetic data and cross-lingual transfer; language-specific against mixed
fine-tuning.

### Limitations

Main results read in part (method, main tables, limitations). The arXiv
version was read, not compared with the published one. Italian was tested
only on a machine-translated dataset. Covers faithfulness only. Does not
compare an original with its revision.

### Relevance

A multilingual faithfulness option after R-0109 to R-0112: relevant to
KB-013. It covers five of the 13 target languages, for summaries only.

### Potential Project Impact

Research (R06, R09)

### Reproducibility

Unknown (no release found in the parts read)

### Status

PARTIALLY_RELEVANT — record verified, main results read in part

---

## R-0148 — When Models Lie, We Learn: Multilingual Span-Level Hallucination Detection with PsiloQA

### Citation

Elisei Rykov, Kseniia Petrushina, Maksim Savkin, Valerii Olisov, Artem
Vazhentsev, Kseniia Titova, Alexander Panchenko, Vasily Konovalov, Julia
Belikova. "When Models Lie, We Learn: Multilingual Span-Level Hallucination
Detection with PsiloQA." Findings of the Association for Computational
Linguistics: EMNLP 2025, November 2025, pp. 11663-11682.

### Source

https://aclanthology.org/2025.findings-emnlp.626/ ; DOI 10.18653/v1/2025.findings-emnlp.626

### Publication Date

2025-11 (day not given); record verified 2026-12-24.

### Category

SEMANTIC-PRESERVATION, MULTILINGUAL

### Languages

14 languages, among them English, Italian, Spanish, German, French and
Chinese.

### Claims Relevant to Project

Multilingual dataset with span-level hallucination labels (PsiloQA).
Fine-tuned encoder models perform best across languages and generalize
cross-lingually (AUTHOR-REPORTED).

Text read in part (arXiv 2510.04849v1, 2026-12-24; AUTHOR-REPORTED): 63,792
training and 2,897 test examples. For Italian the best encoder reaches an
average precision of 73.81 and an overlap of 66.57 with the labels. People
checked only 100 English examples (overlap 71.0 with the model's labels).

### Methodology

Automated pipeline on Wikipedia question-answer pairs; spans labelled by
GPT-4o.

### Limitations

Main results read in part (method, main tables, limitations). The arXiv
version was read, not compared with the published one. Labels come from one
model, not from people; no human check outside English. Wikipedia only. The
task is question answering, not comparison of an original with its revision.
Languages are unevenly represented.

### Relevance

Small encoders are compatible with the local-storage constraint (KB-007);
task fit for this project is unproven (KB-013).

### Potential Project Impact

Research (R06, R09)

### Reproducibility

Available (github.com/s-nlp/psiloqa; not opened)

### Status

PARTIALLY_RELEVANT — record verified, main results read in part

---

## R-0149 — Calibrating Beyond English: Language Diversity for Better Quantized Multilingual LLMs

### Citation

Everlyn Asiko Chimoto, Mostafa Elhoushi, Bruce Bassett. "Calibrating Beyond
English: Language Diversity for Better Quantized Multilingual LLMs."
Proceedings of the 19th Conference of the European Chapter of the
Association for Computational Linguistics (Volume 1: Long Papers), March
2026, pp. 4822-4838.

### Source

https://aclanthology.org/2026.eacl-long.223/ ; DOI 10.18653/v1/2026.eacl-long.223

### Publication Date

2026-03 (day not given); record verified 2026-12-24.

### Category

MULTILINGUAL, EVALUATION

### Languages

English, French, Swahili, Chinese, Xhosa, Sesotho, Zulu, Yoruba, Igbo,
Hausa. Italian is not included.

### Claims Relevant to Project

Eight calibration settings with two quantizers (GPTQ, AWQ) on Llama 3.1 8B
and Qwen2.5 7B. Non-English and multilingual calibration sets improve
perplexity over English-only ones; some language-quantizer combinations
degrade (AUTHOR-REPORTED).

Full text (arXiv 2601.18306v1, 2026-12-24; AUTHOR-REPORTED): The choice of
calibration language changes perplexity by up to 3.52 points with GPTQ and
by about 0.35 with AWQ. On downstream tasks accuracy moves by about one or two
points, often within the margin of error.

### Methodology

Controlled comparison of calibration sets.

### Limitations

Full text read (main body; appendices not read). The arXiv version was read,
not compared with the published one. Two of the 13 project languages besides
English. 4-bit only. GPTQ and AWQ are not the llama.cpp formats of R-0119 to
R-0121.

### Relevance

Shows that the question of KB-015 is now being studied: quantization does
not affect all languages equally.

### Potential Project Impact

Research (R09); Architecture (quantization defaults)

### Reproducibility

Unknown (no release found in the main body)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0150 — Multilinguality after Quantization: Low-Bits, Calibration Languages, Mixed-Precisions, and Cross-Linguality

### Citation

Muhammad Rafif Priyo Waskito, Alfan Farizki Wicaksono, Alham Fikri Aji,
Haryo Akbarianto Wibowo. "Multilinguality after Quantization: Low-Bits,
Calibration Languages, Mixed-Precisions, and Cross-Linguality." Findings of
the Association for Computational Linguistics: IJCNLP-AACL 2026, November
2026, pp. 155-180.

### Source

https://aclanthology.org/2026.findings-aacl.9/ ; DOI 10.18653/2026.findings-aacl.9

### Publication Date

2026-11 (day not given); record verified 2026-12-24.

### Category

MULTILINGUAL, EVALUATION

### Languages

English, Tamil, Indonesian, Swahili, Chinese.

### Claims Relevant to Project

GPTQ and mixed-precision variants at three low-bit settings. A suitable
calibration language is generally beneficial, but the effect varies with
bit-width, target language and task difficulty (AUTHOR-REPORTED).

Full text (publisher PDF, 2026-12-24; AUTHOR-REPORTED): at 4 bits,
calibrating on the target language keeps perplexity within about 10% of the
unquantized model. The advantage over other calibration grows at 3 and above
all at 2 bits (one case: 6.7%, 21.1%, 96.8% lower perplexity). Gains on
downstream tasks are rarely substantial. Closeness between two languages
does not predict whether calibration carries over.

### Methodology

GPTQ and two mixed-precision methods at 2, 3 and 4 bits; three models of
about 8 billion parameters; perplexity and two downstream tests.

### Limitations

Full text read (main body; appendices not read). No Italian. No llama.cpp
format. Three small models; correlations are weak.

### Relevance

Second source for KB-015, by a different author group from R-0149, and with
downstream tasks as well as perplexity.

### Potential Project Impact

Research (R09); Architecture (quantization defaults)

### Reproducibility

Partial (code linked at
github.com/rafifpriyo/multilingual-calibration-study; not opened)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0151 — Auditing Cross-Lingual Fairness in Language Model Watermarking

### Citation

Alexander Nemecek, Osama Zafar, Debargha Ganguly, Vikash Singh, Vipin
Chaudhary, Erman Ayday. "Auditing Cross-Lingual Fairness in Language Model
Watermarking." arXiv:2608.20047v2. The arXiv record states acceptance at the
NeurIPS 2026 Evaluations and Datasets Track; not checked at the venue.

### Source

https://arxiv.org/abs/2608.20047

### Publication Date

2026-08-20 (v1); 2026-11-10 (v2, read 2026-12-24)

### Category

WATERMARKING, MULTILINGUAL

### Languages

English, Dutch, French, Spanish, Portuguese, Turkish, Vietnamese, Hindi,
Arabic, Chinese, Japanese. Italian and German are not included.

### Claims Relevant to Project

Six schemes, three open generators, 500 text pairs per case
(AUTHOR-REPORTED). With base models four of the six schemes detect more than
93% of texts on average, at a false-positive rate of 1%. With
instruction-tuned models the average falls below 70% in 16 of 18 cases, if
the same threshold is kept. The signal is mostly still there: separation
stays above chance in 197 of 198 cases, so much of the loss is a threshold
that no longer fits. Differences in detection follow language families more
than chance would give. No single language is always the worst.

### Methodology

Measures detection at a calibrated threshold and, separately, without a
threshold; three kinds of quality measure; comparison with a chance model.

### Limitations

Full text read (main body; appendices not read). Six of the eight language
families are represented by one language. Open models of up to 12 billion
parameters.

### Relevance

First lead of KB-016, verified. A watermark threshold set in one language or
for one kind of model does not transfer. Bears on KB-008 and KB-010.

### Potential Project Impact

Research (R03, R05, R08); Validation (thresholds per language)

### Reproducibility

Unknown (no release found in the main body)

### Status

RELEVANT — record verified, full text read (main body)

---

## R-0152 — BanglaLorica: Design and Evaluation of a Robust Watermarking Algorithm for Large Language Models in Bangla Text Generation

### Citation

Amit Bin Tariqul, A N M Zahid Hossain Milkan, Sahab-Al-Chowdhury, Syed Rifat
Raiyan, Hasan Mahmud, Md Kamrul Hasan. "BanglaLorica: Design and Evaluation
of a Robust Watermarking Algorithm for Large Language Models in Bangla Text
Generation." arXiv:2601.04534v1. Preprint, marked as under review.

### Source

https://arxiv.org/abs/2601.04534

### Publication Date

2026-01-08 (v1, read 2026-12-24)

### Category

WATERMARKING, ADVERSARIAL-ROBUSTNESS, MULTILINGUAL

### Languages

Bangla. Not among the 13 project targets.

### Claims Relevant to Project

Translating a watermarked text to English and back lowers the share of
recognised texts from 88.5% to 9% for one scheme and from 91.2% to 13% for
another. Adding a second watermark after generation recovers 40% to 50%, with
some loss of meaning (AUTHOR-REPORTED).

### Methodology

500 prompts, texts of 100, 150 and 200 tokens, one model, one translation
system.

### Limitations

Full text read (main body; appendices not read). Not peer-reviewed as far as
the record shows. The false-positive rate behind the figures is not given.
The combined method was tested at 100 tokens only.

### Relevance

Second lead of KB-016, verified. Agrees with R-0065 and R-0066 on
translation as a removal route, in a further language.

### Potential Project Impact

Research (R03, R05)

### Reproducibility

Unknown (no release found in the main body)

### Status

PARTIALLY_RELEVANT — record verified, full text read (main body)

---

## R-0153 — European Commission: Code of Practice on Marking and Labelling of AI-Generated Content

### Citation

European Commission. "Code of Practice on marking and labelling of
AI-generated content." Final version announced on 10 June 2026.

### Source

https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content ;
https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content

### Publication Date

2026-06-10; pages consulted 2026-12-24.

### Category

PROVENANCE, WATERMARKING

### Languages

Not applicable.

### Claims Relevant to Project

The Commission's pages state that the code is voluntary and supports the
transparency obligations of Article 50 of the AI Act, which apply from 2
August 2026. Providers must mark outputs in a machine-readable, detectable
way, as far as technically feasible. About 190 organisations had signed by
the end of July 2026.

### Methodology

Not applicable (public policy document).

### Limitations

Only the two web pages were consulted, through an extraction tool. The code
itself was not opened: which techniques it asks for, and what it says about
short or edited text, is TO BE VERIFIED. This entry is not legal advice.

### Relevance

Third lead of KB-016: the code exists and is final. More text may carry
marks from 2026 on; this says nothing on how reliably they survive editing
(R-0137, R-0152).

### Potential Project Impact

Research (R03, R07); no requirement follows from this entry.

### Reproducibility

Not applicable

### Status

PARTIALLY_RELEVANT — existence and dates verified on the Commission's pages, text of the code not read

---

## R-0154 — UniTor at DeSegMa-IT (EVALITA 2026, participant paper)

### Citation

Federico Borazio, Giacomo De Luca, Daniele Pasquini, Danilo Croce, Roberto
Basili. "UniTor at DeSegMa-It: Analyzing Supervision and Encoder
Representations for Italian Machine-Generated Text Detection." Proceedings
of EVALITA 2026, February 2026, pp. 78-95.

### Source

https://aclanthology.org/2026.evalita-1.10/

### Publication Date

2026 (day not given); consulted 2026-12-24.

### Category

AI-DETECTION, MULTILINGUAL

### Languages

Italian (news only).

### Claims Relevant to Project

One system of the task of R-0125, seen from inside (AUTHOR-REPORTED). A
trained classifier reaches an accuracy of 92.87% as submitted. A zero-shot
detector, without training, reaches 82.86%. **On texts shorter than 128
tokens accuracy is 76.83%**, and the errors are mostly machine texts taken
for human.

### Methodology

Fine-tuned encoder models, with extra training data and an error analysis.

### Limitations

Figures rechecked in the publisher's PDF (2026-12-24, third pass); the rest
of the text was not read line by line. In the training data human texts are
about twice as long as machine texts, so length may act as a shortcut
(compare R-0129). Some figures in the paper are not consistent with each
other.

### Relevance

Fourth lead of KB-016. The only figure found so far on short Italian texts.

### Potential Project Impact

Research (R02, R04, R05)

### Reproducibility

Unknown (not established)

### Status

RELEVANT — record verified, figures rechecked in the text

---

# Research Governance

Research sources must be versioned and traceable.

A change in scientific interpretation should produce:

1. a research-registry update;
2. an impact assessment;
3. documentation changes where necessary;
4. validation changes where necessary;
5. an explicit decision if production behavior changes.