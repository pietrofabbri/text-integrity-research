# Text Integrity Research

A research project on AI-generated text detection and text watermarking.

The repository currently contains project documentation, one audit tool and four `EXPERIMENTAL` capabilities that compare the structure of a text, measure how much it changed, compare its numbers, dates and amounts, and compare negation and modal verbs. No detection or watermarking capability is implemented, and nothing here should be read as a claim of validated performance.

Start with [`docs/00-project/START-HERE.md`](docs/00-project/START-HERE.md); to resume work, read [`docs/00-project/HANDOFF.md`](docs/00-project/HANDOFF.md).

Run the audit with `python3 tools/verify_docs.py .`
Run the tests with `python3 -m unittest discover -s tests`
