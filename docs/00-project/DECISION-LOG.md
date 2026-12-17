# Decision Log

## Purpose

This document records project decisions that have been explicitly made.

It is the authoritative historical record of project decisions.

A decision must not be inferred solely from implementation.

---

# Decision States

- PROPOSED
- ACCEPTED
- SUPERSEDED
- REJECTED

---

# Decision Template

## DEC-XXX — Title

### Date

YYYY-MM-DD

### Status

ACCEPTED

### Decision

Clear statement of the decision.

### Rationale

Why the decision was made.

### Alternatives Considered

Alternative approaches.

### Consequences

Expected consequences.

### Affected Areas

Documents/components affected.

### Reversal Conditions

Conditions under which the decision should be reconsidered.

### Related Research

Research IDs.

### Related Questions

Open-question IDs.

---

# Initial Decisions

## DEC-001 — Core Runtime Must Not Depend on Generative AI Services

### Status

ACCEPTED

### Decision

The production runtime must be executable without requiring a remote
generative AI service.

### Rationale

The project requires reproducibility, predictable behavior, cost control
and independence between development-time AI assistance and runtime
execution.

### Consequences

Generative AI may be used during development and maintenance, but runtime
dependencies must be separately specified and validated.

---

## DEC-002 — External Detection Services Are Optional Evidence Sources

### Status

ACCEPTED

### Decision

External detectors may be integrated through explicit adapters but are
not part of the mandatory offline core.

### Rationale

This preserves offline operation while allowing the research and
validation framework to evaluate external evidence.

---

## DEC-003 — Capability Lifecycle Must Include Retirement

### Status

ACCEPTED

### Decision

Every production capability must have a defined lifecycle and a safe
retirement path.

### Rationale

The scientific and technical environment is expected to evolve.

---

## DEC-004 — Human Approval Is Required at Macro-Tranche Boundaries

### Status

ACCEPTED

### Decision

Human approval applies to bounded macro-tranches rather than individual
implementation actions.

### Rationale

This minimizes interruption while retaining meaningful human governance.

---

## DEC-005 — Claude Code May Not Weaken Requirements to Resolve Failures

### Status

ACCEPTED

### Decision

The autonomous development agent may modify implementation, tests or
documentation within its authority, but may not weaken normative
requirements or validation criteria merely to obtain a passing result.

---

## DEC-006 — Documentation Is a First-Class Project Artifact

### Status

ACCEPTED

### Decision

Documentation, registries, specifications and implementation must remain
traceable and mutually consistent.

---

## DEC-007 — Effectiveness Is Versioned

### Status

ACCEPTED

### Decision

Effectiveness must be evaluated through versioned capability/evaluation
profiles rather than treated as a permanent binary property.

---

## DEC-008 — Minimality Is a First-Class Quality Objective

### Status

ACCEPTED

### Decision

Where transformations are performed, unnecessary modification should be
minimized subject to the applicable validation constraints.

---

## DEC-009 — Scientific Claims Must Be Distinguished From Normative Requirements

### Status

ACCEPTED

### Decision

A research finding does not automatically become a system requirement.

A deliberate specification decision is required.

---

## DEC-010 — Project Knowledge Must Not Exist Only in Conversation

### Status

ACCEPTED

### Decision

Important knowledge discovered during project discussion must be recorded
in a persistent project artifact.

---

## DEC-011 — Duplicate S02/S03 Identifiers Resolved by Renumbering

### Date

2026-08-22

### Status

ACCEPTED

### Decision

`S02-fidelity-requirements.md` and `S03-transformation-requirements.md`
(both previously `Status: NORMATIVE / DRAFT FOR CONSOLIDATION`) are
renumbered to `S04-fidelity-requirements.md` and
`S05-transformation-requirements.md` respectively, and promoted to
`Status: NORMATIVE`. `S02-scientific-requirements.md` and
`S03-experimental-model.md` keep their existing identifiers unchanged.

### Rationale

A documentation consolidation review found two documents each claiming
`S02` and two each claiming `S03`. Content review showed the "draft"
documents cover content-preservation and transformation-minimality
requirements — boundary categories already listed in
`SPECIFICATION-MAP.md` §3 that are distinct from S02-scientific-requirements'
general requirement conversion and S03-experimental-model's measurement
framework. Renumbering (rather than merging) was chosen because the
documents are complementary, not redundant.

### Alternatives Considered

Merging the draft documents' content into `S02-scientific-requirements.md`
and `S03-experimental-model.md` and retiring the drafts. Rejected because
a full content comparison found no substantive overlap, and merging would
have produced two very large, less navigable documents.

### Consequences

Any future reference to "S02" or "S03" without a filename is ambiguous
and should be disambiguated. `SPECIFICATION-MAP.md` §44.1 now indexes all
existing S0x documents.

### Affected Areas

`docs/03-scientific-specification` (S02-fidelity-requirements.md,
S03-transformation-requirements.md, SPECIFICATION-MAP.md);
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` (DCQ-005, closed).

### Related Research

None — this is a documentation-identity decision, not a research finding.

### Related Questions

None.

---

## DEC-012 — Disposition of Q001 Audit's Human-Decision-Required Items

### Date

2026-08-29

### Status

ACCEPTED

### Decision

Four items the Q001 cross-area audit left as HUMAN DECISION REQUIRED
(`docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md`, SECOND PASS, §13S) are
resolved as follows:

1. **Vocabulary reconciliation timing** (lifecycle-state
   `SPECIFICATION-MAP.md` §5 / `S02-scientific-requirements.md` §24;
   network-mode `SECURITY-MAP.md` §14 / `OPERATIONS-MAP.md` §136;
   release-status `VALIDATION-MAP.md` §57 / `CERTIFICATION-MAP.md` §3):
   deferred until 04-architecture through 10-certification leave
   structural-definition phase. The cross-references added 2026-08-29
   stand as the interim state — divergence documented and traceable, not
   unified.
2. **Release-readiness checklists and human-approval-gate lists**
   (`OPERATIONS-MAP.md` §183, `DATA-MAP.md` §117,
   `DEVELOPMENT-MAP.md` §108, `CERTIFICATION-MAP.md` §149;
   `SECURITY-MAP.md` §19/§77, `DEVELOPMENT-MAP.md` §14/§20): remain
   separate, area-specific documents, cross-referenced rather than
   consolidated into a single authoritative list.
3. **DCQ-007 execution timing** (non-native-writer detection bias
   R-0022; base-rate/prevalence argument for FPR R-0086): remains
   `PENDING`, matching DCQ-006's treatment — deferred until the relevant
   03-10 areas are past definition phase, including
   03-scientific-specification despite that area already being out of
   structural-definition phase generally.
4. **`docs/03-scientific-specification/_to_delete/` housekeeping** (the
   two superseded S02/S03 files parked there 2026-08-22): left in place
   indefinitely as an informal historical record. No removal required by
   any project rule.

### Rationale

All four choices match the audit report's own recommendations
(§14S), given as the owner's explicit answer to a direct question rather
than inferred from proceeding silently, per this log's own rule that "a
decision must not be inferred solely from implementation."

### Alternatives Considered

For (1): reconciling now, or declaring the vocabularies permanently
distinct. For (2): consolidating into single authoritative documents now.
For (3): executing DCQ-007 immediately against
03-scientific-specification, which — unlike 04-10 — is already past
definition phase. For (4): scheduling manual deletion, or reminding the
owner to do so later. All rejected in favor of deferral/status quo, to
avoid document churn while 04-10 are still being drafted.

### Consequences

No further action needed on these four items until 04-10 leave
definition phase. The cross-references added 2026-08-29 remain the
authoritative record of the known divergence in the meantime.

### Affected Areas

`docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md` (§13S/§14S);
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` (DCQ-007, stays PENDING).

### Related Research

R-0022, R-0086.

### Related Questions

None — this decision concerns audit-finding disposition, not a tracked
open question.

---

## DEC-013 — R09 (Local Deployment Feasibility Research) Confirmed as a New Research Domain

### Date

2026-09-12

### Status

ACCEPTED

### Decision

`docs/02-research/R09-local-deployment-feasibility-research.md`, written to
answer `OPEN-QUESTIONS.md` Q-008's confirmed research gap, is accepted as a
permanent ninth research domain under the identifier `R09`. Its addition
to `RESEARCH-MAP.md`'s domain diagram (§2) and domain-status table (§34) is
now confirmed, not proposed. The document's own status is changed from
`PROPOSED` to `ACTIVE`.

### Rationale

The owner approved the proposal as presented (`RESEARCH-MAP.md` §38,
2026-09-12), matching this project's own recommendation that R09 was the
best-supported option given the depth and citation quality of the research
already completed (20 sources, R-0102-R-0121, each independently verified
against primary repository/benchmark sources). No structural alternative
(merging into an existing R0x domain, or scoping it differently) was
requested.

### Alternatives Considered

Per `RESEARCH-MAP.md` §38's original proposal: merging these findings into
an existing domain (rejected — the findings are project-specific
deployment-engineering questions, not literature review of the kind R01-R08
perform, per §2 of the R09 document itself); leaving the findings
unstructured in the registry alone (rejected — would violate
`RESEARCH-MAP.md` §4's requirement that research domains have a defined
relationship to the rest of the project).

### Consequences

`RESEARCH-MAP.md` §2 and §34 are updated to include R09 as a confirmed
domain. `docs/00-project/OPEN-QUESTIONS.md` Q-008,
`docs/00-project/KNOWLEDGE-BACKLOG.md` KB-007/KB-013/KB-014/KB-015, and
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` DCQ-008 are updated to
refer to R09 as confirmed rather than proposed. No document's substantive
findings changed as a result of this decision — only their status
language.

### Affected Areas

`docs/02-research/RESEARCH-MAP.md`;
`docs/02-research/R09-local-deployment-feasibility-research.md`;
`docs/00-project/OPEN-QUESTIONS.md` (Q-008);
`docs/00-project/KNOWLEDGE-BACKLOG.md` (KB-007, KB-013, KB-014, KB-015);
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` (DCQ-008).

### Reversal Conditions

If a future review finds R09's scope should be merged, split, or
retired, that would itself require a new decision (per RESEARCH-MAP.md
§29, Deprecation) rather than a silent edit.

### Related Research

R-0102 through R-0121.

### Related Questions

Q-008.

---

## DEC-014 — 04-Architecture Begins Exiting Definition Phase (Tranche 1)

### Date

2026-09-12

### Status

ACCEPTED

### Decision

The owner approved the Tranche 1 plan proposed in
`docs/04-architecture/ARCHITECTURE-MAP.md` §64. Two new architecture
sub-documents are created: `docs/04-architecture/CAPABILITY-ARCHITECTURE.md`
(formalizing `ARCHITECTURE-MAP.md` §23-26) and
`docs/04-architecture/DATA-MODEL.md` (formalizing `ARCHITECTURE-MAP.md`
§32-33). 04-architecture is no longer a single-MAP-document area.

### Rationale

Both documents formalize generic mechanisms (a capability record schema
and lifecycle state machine; a data/model layer interface contract) that
do not depend on which specific detector, watermark scheme, model or
algorithm the project eventually adopts — matching `ARCHITECTURE-MAP.md`
§64.1's readiness criterion and `ARCHITECTURE-MAP.md` §2's principle that
no single algorithm should define the architecture. Neither document
selects a specific technical component; both explicitly list what they do
not decide (`CAPABILITY-ARCHITECTURE.md` §15, `DATA-MODEL.md` §12).

### Alternatives Considered

Per `ARCHITECTURE-MAP.md` §64: drafting `VALIDATION-ARCHITECTURE.md`
instead or in addition (deferred to Tranche 2 — still blocked on a scoping
decision for KB-013's multilingual factual-consistency gap); drafting
`ANALYSIS-ARCHITECTURE.md` or `LANGUAGE-ARCHITECTURE.md` (deferred to
Tranche 3 — premature until DCQ-006/007/008 resolve per-language
capability-state questions); doing no architecture work until 03-10
fully resolve their pending items (rejected — Tranche 1's two documents
do not depend on those resolutions).

### Consequences

`docs/04-architecture/ARCHITECTURE-MAP.md` §58 and §62 are updated to
record that these two documents now exist. `docs/00-project/START-HERE.md`
should be corrected the next time it is revised, since its "04-architecture
through 10-certification" summary line no longer accurately describes
04-architecture specifically. Tranche 2 (`VALIDATION-ARCHITECTURE.md`)
and Tranche 3 remain not started, pending the scoping decisions
`ARCHITECTURE-MAP.md` §64.3-§64.4 describe.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §62);
`docs/04-architecture/CAPABILITY-ARCHITECTURE.md` (new);
`docs/04-architecture/DATA-MODEL.md` (new);
`docs/00-project/START-HERE.md` (now stale on this point).

### Reversal Conditions

If either document is found to have implicitly made a technical decision
it disclaims (contrary to its own §15/§12 respectively), that content
should be removed and, if a real decision is needed, recorded separately
in this log rather than left implicit in an architecture document.

### Related Research

R-0102 through R-0121 (illustrative examples only, per both documents'
explicit non-adoption disclaimers).

### Related Questions

None directly — this decision concerns architecture-document creation,
not resolution of a tracked open question.

---

## DEC-015 — Scope Decision for Multilingual Factual/Claim Validation (Unblocks Tranche 2)

### Date

2026-09-12

### Status

ACCEPTED

### Decision

`ARCHITECTURE-MAP.md` §64.3 identified KB-013 (no evidence-backed
multilingual factual-consistency option) as the blocker for drafting
`VALIDATION-ARCHITECTURE.md`. This is resolved by splitting factual
validation into two distinct capability categories rather than treating
it as one:

1. **`VALIDATE-FACTUAL-STRUCTURED`** — deterministic checks against
   `S04-fidelity-requirements.md` FID-003's explicit scope (names,
   entities, dates, quantities, units, identifiers, citations). This is
   not blocked by KB-013: it does not depend on MiniCheck- or
   mDeBERTa-style holistic factual-consistency models, only on
   per-language entity/number extraction, which is a separate (and, per
   this decision, separately tracked) evidence question.
2. **`VALIDATE-FACTUAL-CLAIM`** — claim/proposition-level consistency
   checking (`S04-fidelity-requirements.md` FID-002, the holistic
   factual-consistency territory R09 actually researched). For English,
   MiniCheck (R-0109) is a well-evidenced candidate eligible to pursue
   `CAPABILITY-ARCHITECTURE.md`'s Activation Gate. For all 12 other
   target languages, no capability may reach `VALIDATED` on this
   dimension: mDeBERTa-v3-xnli (R-0111) may be registered only as
   `EXPERIMENTAL`, explicitly ineligible for `VALIDATED` until a bridging
   study addresses its task-fit, per KB-013.
3. Per `S04-fidelity-requirements.md` FID-043 (Missing Evidence): any
   validation run for a language/capability pair without a `VALIDATED`
   `VALIDATE-FACTUAL-CLAIM` capability must report that dimension as
   `not measurable` or `unsupported`, never silently omit it or default
   to a pass.

### Rationale

FID-003's own scope is already narrower than "factual consistency" in
the general sense R09 researched — it lists concrete, largely
deterministic categories (entities, dates, quantities) distinct from
FID-002's claim/proposition-level scope. Recognizing this distinction
means KB-013's gap (which is specifically about holistic,
entailment-style factual-consistency checking) does not need to block
architecture work on the deterministic half of factual validation, which
has no comparable evidence gap. This avoids both overclaiming evidence
(adopting an unverified-task-fit model as a production default) and
unnecessarily blocking unrelated architecture work.

### Alternatives Considered

Accepting mDeBERTa-v3-xnli provisionally as `ACTIVE` for non-English
`VALIDATE-FACTUAL-CLAIM` (rejected — would violate
`CAPABILITY-ARCHITECTURE.md` §7's Activation Gate, which requires
evidence that is not solely `UNVERIFIED`, and KB-013 found exactly that:
unverified task-fit); deferring all factual-validation architecture work
until KB-013 is fully resolved (rejected — unnecessarily blocks the
deterministic half of factual validation, which is not implicated by
KB-013's finding).

### Consequences

`docs/04-architecture/VALIDATION-ARCHITECTURE.md` may now be drafted
(Tranche 2). `docs/00-project/KNOWLEDGE-BACKLOG.md` KB-013 remains open
and unresolved as a research question — this decision only unblocks the
architecture work, it does not supply the missing multilingual evidence
KB-013 describes.

### Affected Areas

`docs/04-architecture/VALIDATION-ARCHITECTURE.md` (new);
`docs/03-scientific-specification/S04-fidelity-requirements.md`
(FID-002/FID-003 distinction now load-bearing at the architecture level,
no content changed);
`docs/00-project/KNOWLEDGE-BACKLOG.md` (KB-013, unchanged, still open).

### Reversal Conditions

If a future bridging study (per KB-013's own required-action) establishes
mDeBERTa-v3-xnli's (or another candidate's) task-fit for
`VALIDATE-FACTUAL-CLAIM`, that capability may then pursue `VALIDATED`
status through the normal Activation Gate — this decision does not
permanently prohibit it, only withholds `VALIDATED` status absent that
evidence.

### Related Research

R-0109, R-0110, R-0111, R-0112.

### Related Questions

None directly tracked — this decision operationalizes KB-013 rather than
resolving a numbered open question.

---

## DEC-016 — Execute DCQ-006/007/008's 03-Scientific-Specification Propagation Now; Continue Deferring the 04-10 Portions

### Date

2026-09-12

### Status

ACCEPTED

### Decision

The owner instructed ("affrontiamola") that DCQ-006, DCQ-007 and DCQ-008 be
tackled now, rather than continuing the blanket deferral `DEC-012` (point 3)
and the DCQ items' own "Notes" sections had established. This decision
scopes that instruction narrowly rather than treating it as blanket
un-deferral:

1. The portions of DCQ-006, DCQ-007 and DCQ-008 that target
   `docs/03-scientific-specification` (`SPECIFICATION-MAP.md` §17, §19-22,
   §25-26; `S02-scientific-requirements.md`; `S04-fidelity-requirements.md`)
   are executed now. This area left structural-definition phase before this
   session began (`START-HERE.md` §3), so there is a concrete, normative
   document to edit, and `DEC-012` point 3's rationale for not touching it
   earlier no longer applies once the owner has explicitly asked to
   proceed.
2. The portions targeting `docs/04-architecture`, `docs/05-validation`,
   `docs/06-security`, and `docs/10-certification` remain deferred, because
   those areas (with the narrow exception of `CAPABILITY-ARCHITECTURE.md`,
   `DATA-MODEL.md`, `VALIDATION-ARCHITECTURE.md` per `DEC-014`/`DEC-015`,
   which already name no specific detector/model) are still in
   structural-definition phase in substance — there is no concrete
   normative document there yet that could cite a specific `R-XXXX` finding
   without pre-empting a technical choice `DEC-009` reserves for later.
3. Within `docs/04-architecture/ARCHITECTURE-MAP.md` specifically,
   DCQ-008's request that "any local validation/detection component should
   cite the specific candidate models" remains deferred: citing specific
   candidate models in that document would itself be the kind of premature
   technical commitment `ARCHITECTURE-MAP.md` §64.5 and
   `CAPABILITY-ARCHITECTURE.md`/`DATA-MODEL.md`/`VALIDATION-ARCHITECTURE.md`'s
   own "What This Document Does Not Decide" sections all explicitly
   withhold.
4. This decision does not resolve KB-008, KB-011, KB-013 or KB-014, or
   R-0022/R-0086, as open research questions — it only propagates their
   existing findings into the specification layer as required by
   `RESEARCH-MAP.md` §20's propagation rule.

### Rationale

The owner's explicit "affrontiamola" instruction is new information
`DEC-012` did not have when it chose blanket deferral; per this project's
own change-control convention (a decision may be revisited when new
evidence is identified — `S02-scientific-requirements.md` §25 — and an
explicit owner instruction qualifies), that instruction is itself the
trigger for revisiting `DEC-012`'s stance, but only for the parts of it
that are now technically actionable (03-scientific-specification).
Applying the same instruction to areas still in definition phase would not
propagate an evidenced finding into a normative requirement — it would
manufacture a normative document prematurely, which `DEC-009` and every
Tranche-3 architecture document explicitly caution against.

### Alternatives Considered

Treating "affrontiamola" as authorizing all of DCQ-006/007/008 including
their 04-10 portions (rejected — no concrete document exists yet in
05-validation/06-security/10-certification to receive a citation, and
forcing one into existence to satisfy this instruction would itself be an
invented structural decision, contrary to `NO-INVENTION-RULES.md`);
continuing `DEC-012`'s full deferral and treating "affrontiamola" as
referring only to future work (rejected — the instruction was explicit and
immediate, and the 03-scientific-specification portion is genuinely
actionable now).

### Consequences

`SPECIFICATION-MAP.md` §17, §19-22, §25-26; `S02-scientific-requirements.md`;
and `S04-fidelity-requirements.md` receive evidence-cited propagation notes
per DCQ-006/007/008 (see those documents' own change history for
specifics). DCQ-006, DCQ-007 and DCQ-008 move from `PENDING` to a
partially-executed state in `DOCUMENTATION-CHANGE-QUEUE.md`, with their
still-deferred 04-10 portions explicitly restated rather than silently
dropped.

### Affected Areas

`docs/03-scientific-specification/SPECIFICATION-MAP.md`;
`docs/03-scientific-specification/S02-scientific-requirements.md`;
`docs/03-scientific-specification/S04-fidelity-requirements.md`;
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` (DCQ-006/007/008 status);
`docs/00-project/KNOWLEDGE-BACKLOG.md` (affected items' Required Action
status).

### Reversal Conditions

If any of the added propagation notes are found to assert confidence
beyond their cited `R-XXXX` evidence class, or to implicitly make a
technical choice reserved for 04-architecture/05-validation, the note
should be corrected or removed rather than left standing.

### Related Research

R-0022, R-0046 through R-0073, R-0086, R-0109 through R-0121.

### Related Questions

Q-003, Q-008.

---

## DEC-017 — Tranche 3 Reassessed Post-DCQ Propagation; Remains Premature

### Date

2026-09-12

### Status

ACCEPTED

### Decision

Following `DEC-016`'s execution, the owner selected, from a set of
proposed next steps, revisiting whether `ARCHITECTURE-MAP.md` §64.4's
Tranche 3 documents (`ANALYSIS-ARCHITECTURE.md`, `LANGUAGE-ARCHITECTURE.md`,
`TRANSFORMATION-ARCHITECTURE.md`) are now ready to draft, given that
DCQ-006/007/008's evidence has since been propagated into
`03-scientific-specification`. Reassessed against §64.1's readiness
signal, the conclusion is that Tranche 3 **remains premature**: the
propagation added evidence-cited cross-reference notes to
`SPECIFICATION-MAP.md` and related documents, but did not — and explicitly
disclaimed — assigning actual per-language, per-capability states. Those
states, not the underlying research evidence, are what Tranche 3's
documents would need to reference without inventing a capability
assignment themselves. This decision records that reassessment outcome
so it is not re-litigated from scratch later, and identifies the concrete
unblocked next step: populating real per-language/per-capability state
values in `SPECIFICATION-MAP.md` §22 (and the corresponding
`S02-scientific-requirements.md` REQ-LANG-006 evidence record) — itself a
substantive `03-scientific-specification` content decision, proposed here
as a candidate follow-up rather than begun unilaterally.

### Rationale

`ARCHITECTURE-MAP.md` §64.1's own readiness signal distinguishes evidence
existing "elsewhere in the corpus" from a document actually being drafted
against it. DCQ-006/007/008's propagation satisfied the former for
`03-scientific-specification` but not the state-assignment step Tranche 3
actually depends on. Drafting Tranche 3 now would require inventing
per-language capability states as a side effect of writing the
architecture document — exactly what §64.1, §25 (Capability Activation)
and `DEC-005` caution against.

### Alternatives Considered

Treating the DCQ-006/007/008 propagation as sufficient to begin Tranche 3
(rejected — would require inventing capability-state assignments inside
an architecture document rather than sourcing them from
`03-scientific-specification`, contrary to `NO-INVENTION-RULES.md`);
leaving the Tranche 3 blocker's description unchanged from before DEC-016
(rejected — the blocker's actual shape has narrowed now that the evidence
is propagated, and leaving the old, less precise description would
understate what is now known).

### Consequences

`ARCHITECTURE-MAP.md` §64.4 gains a `§64.4.1 Reassessment` subsection
recording this outcome. No architecture document is drafted under this
decision. The candidate follow-up (populating `SPECIFICATION-MAP.md` §22's
real per-language capability states) is proposed, not started, pending
owner direction.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§64.4.1, new).

### Reversal Conditions

If the owner instead wants Tranche 3 drafted using provisional or
placeholder capability states, that would need its own explicit decision
recorded here, since it would reverse this decision's core finding that
doing so risks inventing evidence.

### Related Research

R-0022, R-0046 through R-0073, R-0086, R-0109 through R-0121.

### Related Questions

None directly — this decision concerns document-readiness sequencing, not
resolution of a numbered open question.

---

## DEC-018 — Per-Language Capability-State Assignment Populated in SPECIFICATION-MAP.md §22.1

### Date

2026-09-12

### Status

ACCEPTED

### Decision

The owner approved (`"va bene se procedi con quello"`) the candidate
follow-up `DEC-017` identified: populating real per-language,
per-capability state values in `SPECIFICATION-MAP.md` §22, grounded in
the evidence DCQ-006/007/008 already propagated (`DEC-016`). This is now
done as `SPECIFICATION-MAP.md` §22.1, covering three capabilities with
sufficient per-language literature detail: AI-generated-text detection,
watermarking, and factual/claim-consistency validation
(`VALIDATE-FACTUAL-CLAIM`, per `DEC-015`). Semantic-similarity validation
is explicitly excluded from this assignment: the available evidence
(R-0103/R-0106) supports a general multilingual capability claim but was
not found broken down per specific target language, and assigning 13
differentiated states for it would invent detail the evidence does not
contain — this is recorded in §22.1 as a scope limitation, not silently
defaulted.

Every assigned state is `RESEARCH_ONLY` or `NOT_SUPPORTED` only —
`EXPERIMENTAL`, `VALIDATED`, `ACTIVE`, `DEGRADED`, `DEPRECATED` and
`RETIRED` all describe a capability's standing *within this project*,
which does not yet exist for anything in the table (no capability has
been implemented or run through `CAPABILITY-ARCHITECTURE.md`'s Activation
Gate). This follows `KNOWLEDGE-BACKLOG.md` KB-008's own original proposal.
For factual/claim-consistency specifically, the 12 non-English languages
are marked `NOT_SUPPORTED` rather than `RESEARCH_ONLY`, even though a
candidate model (mDeBERTa-v3-xnli, R-0111) exists, because its task-fit is
itself unverified and `KNOWLEDGE-BACKLOG.md` KB-013 found no
evidence-backed option exists for those languages — a candidate existing
is not the same as an evidence-backed capability existing.

### Rationale

`ARCHITECTURE-MAP.md` §64.4.1 (`DEC-017`) identified this exact gap as
the actual prerequisite for Tranche 3 architecture documents, and framed
it as a distinct, substantive content decision requiring explicit owner
direction before being started — which the owner then gave. Doing this
now, using only the two states that require no project-level
implementation evidence (`RESEARCH_ONLY`/`NOT_SUPPORTED`), keeps the
assignment strictly within what the already-registered research supports,
consistent with `NO-INVENTION-RULES.md` and `DEC-005` (requirements must
not be weakened, nor evidence overstated, to obtain a result).

### Alternatives Considered

Assigning `EXPERIMENTAL` states to the strongest candidates (e.g. English
factual-consistency via MiniCheck, or Japanese detection via R-0057)
(rejected — `EXPERIMENTAL` per `CAPABILITY-ARCHITECTURE.md`'s lifecycle
implies a project-registered candidate under evaluation, which does not
yet exist for anything in this project); marking mDeBERTa-v3-xnli's 12
non-English languages `RESEARCH_ONLY` since a candidate model is
documented (rejected — would overstate KB-013's own finding that no
evidence-backed option exists, conflating "a candidate exists" with "the
capability is evidenced"); including a semantic-similarity row using
general multilingual claims applied uniformly across all 13 languages
(rejected — would invent per-language detail the cited evidence, R-0103/
R-0106, does not contain).

### Consequences

`SPECIFICATION-MAP.md` §22.1 (new) and `S02-scientific-requirements.md`
REQ-LANG-006 are updated. `ARCHITECTURE-MAP.md` §64.4.1's identified
prerequisite for Tranche 3 is now partially satisfied for two of its
three capability families (detection, watermarking) and the factual-
consistency family already had architecture-level treatment via
`DEC-015` — whether this is now sufficient to reopen Tranche 3 readiness
is a separate question, not decided here, and should be assessed
explicitly if and when Tranche 3 is next considered.

### Affected Areas

`docs/03-scientific-specification/SPECIFICATION-MAP.md` (§22.1, new);
`docs/03-scientific-specification/S02-scientific-requirements.md`
(REQ-LANG-006).

### Reversal Conditions

Any cell in §22.1 should be revised (not silently left stale) once: (a)
a capability is actually registered and evaluated under
`CAPABILITY-ARCHITECTURE.md`'s Activation Gate for that language, moving
it beyond `RESEARCH_ONLY`/`NOT_SUPPORTED`; or (b) new research evidence is
registered that changes a language's evidence tier (e.g. a dedicated
watermarking study for a currently `NOT_SUPPORTED` language, or a
bridging study resolving mDeBERTa-v3-xnli's task-fit per KB-013's required
action).

### Related Research

R-0019, R-0021, R-0046 through R-0073, R-0109 through R-0118.

### Related Questions

Q-003, Q-008.

---

## DEC-019 — Tranche 3 Re-Reassessed Post-DEC-018: ANALYSIS-ARCHITECTURE.md and LANGUAGE-ARCHITECTURE.md Now Structurally Ready; TRANSFORMATION-ARCHITECTURE.md Still Premature

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Following the owner's approval to proceed with `DEC-017`'s identified
follow-up (executed as `DEC-018`), the owner asked that Tranche 3
readiness be reassessed a second time. Re-running `ARCHITECTURE-MAP.md`
§64.1's readiness test against `SPECIFICATION-MAP.md` §22.1's new
per-language state assignments:

1. **`ANALYSIS-ARCHITECTURE.md`** and **`LANGUAGE-ARCHITECTURE.md`**:
   their specific blocker (no per-language/per-capability state
   assignments existed for detection or watermarking) is now resolved by
   `DEC-018`. Both are reassessed as **structurally ready to draft** —
   as generic-mechanism documents that reference `SPECIFICATION-MAP.md`
   §22.1 for current per-language readiness, in the same non-invention
   style as `CAPABILITY-ARCHITECTURE.md`/`DATA-MODEL.md`/
   `VALIDATION-ARCHITECTURE.md`.
2. **`TRANSFORMATION-ARCHITECTURE.md`** remains premature: it needs
   validation families with actual `VALIDATED` capabilities to check
   transformations against, not merely a documented default state.
   `DEC-018` assigned only `RESEARCH_ONLY`/`NOT_SUPPORTED` states, by
   design, because no capability in this project has been implemented or
   passed `CAPABILITY-ARCHITECTURE.md`'s Activation Gate. This is a
   different kind of blocker than `ANALYSIS-ARCHITECTURE.md`'s, and no
   documentation update can resolve it — only actual implementation and
   evaluation work can.
3. Per `DEC-004` (human approval required at macro-tranche boundaries)
   and this project's practice for Tranches 1-2, this decision records
   the reassessment only. Drafting `ANALYSIS-ARCHITECTURE.md` and
   `LANGUAGE-ARCHITECTURE.md` requires a further, separate owner
   confirmation before it begins.

### Rationale

§64.1's readiness signal turns on whether drafting a document would
require inventing capability-specific choices the evidence does not
support. `DEC-018` closed exactly the gap `DEC-017` identified for two of
the three Tranche 3 documents. The third document's blocker was
mischaracterized as the same gap in the original §64.4 text but is
actually a distinct, deeper dependency (on actual capability validation,
not on documented per-language defaults) — this decision corrects that
distinction explicitly rather than letting it stay conflated.

### Alternatives Considered

Treating all of Tranche 3 as unblocked together (rejected —
`TRANSFORMATION-ARCHITECTURE.md`'s dependency is not satisfied by
`DEC-018` and treating it as such would misrepresent what `RESEARCH_ONLY`/
`NOT_SUPPORTED` states actually mean); treating none of Tranche 3 as
unblocked, deferring re-evaluation further (rejected — would ignore that
`ANALYSIS-ARCHITECTURE.md`/`LANGUAGE-ARCHITECTURE.md`'s specific,
narrower blocker is genuinely resolved).

### Consequences

`ARCHITECTURE-MAP.md` §64.4 gains a `§64.4.2 Second Reassessment`
subsection. No document is drafted under this decision — drafting
`ANALYSIS-ARCHITECTURE.md`/`LANGUAGE-ARCHITECTURE.md` awaits explicit
owner confirmation, to be sought next.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§64.4.2, new).

### Reversal Conditions

If, once drafting is attempted, either document turns out to require an
undocumented technical choice after all, that finding should be recorded
here and the document's readiness downgraded rather than drafted anyway.

### Related Research

R-0022, R-0046 through R-0073, R-0086, R-0109 through R-0121.

### Related Questions

None directly — this decision concerns document-readiness sequencing.

---

## DEC-020 — Tranche 3a Executed: ANALYSIS-ARCHITECTURE.md and LANGUAGE-ARCHITECTURE.md Drafted

### Date

2026-09-13

### Status

ACCEPTED

### Decision

The owner confirmed drafting (`"vai"`), the macro-tranche-boundary
confirmation `DEC-019` said would be sought separately. Two new
architecture sub-documents are created:

1. **`docs/04-architecture/ANALYSIS-ARCHITECTURE.md`** — formalizes
   `ARCHITECTURE-MAP.md` §9-12 (Analysis Layer, Watermark Analysis,
   AI-Generated-Text Assessment, Provenance Analysis). Gives concrete
   architectural treatment to watermark analysis and AI-generation
   assessment (both grounded in `SPECIFICATION-MAP.md` §22.1's
   per-language states) and to provenance analysis (for which it
   explicitly records the absence of any comparable per-language or even
   general evidence, rather than inventing one). Implements
   `S02-scientific-requirements.md` §27 (Scientific Ground-Truth Rule) as
   an architectural output-category tag, and cross-analyzer independence
   per `ARCHITECTURE-MAP.md` §2 and REQ-DET-005/006.
2. **`docs/04-architecture/LANGUAGE-ARCHITECTURE.md`** — formalizes
   `ARCHITECTURE-MAP.md` §34-35 (Language Architecture, Language
   Capability Registry). Defines a language-centric registry view that is
   explicitly *derived* from `CAPABILITY-ARCHITECTURE.md` §10's
   capability-centric per-language states, not a second place where those
   states are recorded — avoiding the kind of duplicated bookkeeping
   `ARCHITECTURE-MAP.md` §57 (No Hidden Scientific State) and
   `DATA-MAP.md` §94 already caution against. Also formalizes tokenizer/
   script-level risk factors (R-0044/R-0049/R-0062/R-0071) as a distinct,
   non-substitutable category from capability-level evidence.

Neither document selects any specific detector, watermark scheme,
tokenizer, or model — both follow the same non-invention discipline as
`CAPABILITY-ARCHITECTURE.md`, `DATA-MODEL.md` and
`VALIDATION-ARCHITECTURE.md` before them, per DEC-009.
`TRANSFORMATION-ARCHITECTURE.md` is not drafted under this decision — its
blocker (needing actually-`VALIDATED` capabilities) is unresolved, per
`DEC-019`.

### Rationale

`DEC-019` established that these two documents' specific readiness
blocker was resolved by `DEC-018`, and that drafting required a separate,
explicit owner confirmation per `DEC-004`. That confirmation was given.
Drafting now, following the established Tranche 1/2 pattern exactly
(generic mechanism, explicit "What This Document Does Not Decide"
section, illustrative non-binding examples), keeps the documents
consistent with the rest of the corpus and avoids inventing any
capability-specific choice the evidence does not support.

### Alternatives Considered

Drafting all of Tranche 3 together, including `TRANSFORMATION-ARCHITECTURE.md`
(rejected — `DEC-019` found its dependency genuinely unresolved; drafting
it now would require assuming which validation families are `VALIDATED`,
which none currently are); deferring drafting further pending a fourth
reassessment (rejected — the owner's confirmation was explicit and
`DEC-019`'s readiness finding for these two documents specifically was
not in question).

### Consequences

`docs/04-architecture/ANALYSIS-ARCHITECTURE.md` and
`docs/04-architecture/LANGUAGE-ARCHITECTURE.md` exist.
`ARCHITECTURE-MAP.md` §58, §62 and §64.4 are updated to record their
creation. 04-architecture now has five sub-documents beyond the MAP
itself, all still in substance within the structural-definition phase per
`ARCHITECTURE-MAP.md` §62's restated principle. `TRANSFORMATION-ARCHITECTURE.md`
and the six unevaluated candidates from §64.4 remain open for a future
tranche.

### Affected Areas

`docs/04-architecture/ANALYSIS-ARCHITECTURE.md` (new);
`docs/04-architecture/LANGUAGE-ARCHITECTURE.md` (new);
`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §62, §64.4.3).

### Reversal Conditions

If either document is found to have implicitly made a technical decision
it disclaims (contrary to its own §10/§9 "What This Document Does Not
Decide" sections respectively), that content should be removed and, if a
real decision is needed, recorded separately in this log rather than left
implicit in an architecture document — the same reversal condition
`DEC-014` set for Tranche 1.

### Related Research

R-0022, R-0039, R-0044, R-0046 through R-0073, R-0086, R-0109 through
R-0121.

### Related Questions

None directly — this decision concerns architecture-document creation.

---

## DEC-021 — Tranche 4: CORE-ARCHITECTURE.md Drafted; Remaining Candidates Triaged

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Following the owner's request for a recommendation on the next priority,
and having completed Tranches 1, 2 and 3a, `ARCHITECTURE-MAP.md` §64.4's
six previously-unevaluated candidates (`CORE-ARCHITECTURE.md`,
`PIPELINE-ARCHITECTURE.md`, `EXTERNAL-INTEGRATION-ARCHITECTURE.md`,
`CONFIGURATION-ARCHITECTURE.md`, `REPORTING-ARCHITECTURE.md`,
`PLUGIN-ARCHITECTURE.md`) were triaged against whether
`ARCHITECTURE-MAP.md` already contains enough conceptual definition to
formalize without inventing new software-architecture concepts — a
different readiness test than §64.1's evidence-sufficiency signal, since
none of these six depend on per-language or per-model research evidence
at all.

1. **`docs/04-architecture/CORE-ARCHITECTURE.md`** is drafted, formalizing
   `ARCHITECTURE-MAP.md` §3-8 (High-Level Architecture, Architectural
   Layers, Interface Layer, Orchestration Layer, Text Representation
   Layer, Preservation Snapshot) — the execution backbone every capability
   document drafted so far (`CAPABILITY-ARCHITECTURE.md`, `DATA-MODEL.md`,
   `VALIDATION-ARCHITECTURE.md`, `ANALYSIS-ARCHITECTURE.md`,
   `LANGUAGE-ARCHITECTURE.md`) assumes exists. It selects no interface
   technology, data format, or algorithm, and explicitly leaves open
   whether a separate `PIPELINE-ARCHITECTURE.md` is warranted beyond its
   own §6 (Orchestration Layer) treatment.
2. **`EXTERNAL-INTEGRATION-ARCHITECTURE.md`** (§29-31) is assessed as
   likely similarly ready (well-specified, evidence-independent, grounded
   in DEC-001) but not drafted in this pass — recorded as the next
   candidate, not begun unilaterally.
3. **`CONFIGURATION-ARCHITECTURE.md`** (§36) and
   **`REPORTING-ARCHITECTURE.md`** (§38) are noted as reasonably specified
   but were not evaluated to the same depth.
4. **`PLUGIN-ARCHITECTURE.md`** has no parent section in
   `ARCHITECTURE-MAP.md` defining a plugin mechanism at all — triaged as
   **not assessable** without first scoping what "plugin" would mean in
   this architecture, which this decision does not attempt, per
   `NO-INVENTION-RULES.md`.

### Rationale

`ARCHITECTURE-MAP.md` §64.4's original text deferred these six
candidates purely for pacing ("would extend this proposal beyond what the
current research/specification base can actually support... revisit
after Tranches 1-2"), not because of any evidence gate like §64.1's. With
Tranches 1-3a complete, revisiting is due. `CORE-ARCHITECTURE.md` is the
strongest candidate precisely because its readiness never depended on
research evidence — it is arguably less blocked than any prior tranche
document, and its absence was becoming a real gap: five sub-documents
already assume an orchestration/preservation-snapshot layer that nothing
had formalized.

### Alternatives Considered

Drafting all six remaining candidates in one pass (rejected —
`PLUGIN-ARCHITECTURE.md` has no source material to formalize without
inventing one, and `PIPELINE-ARCHITECTURE.md`'s relationship to
`CORE-ARCHITECTURE.md` §6 needed to be resolved by drafting the latter
first, not decided in the abstract); starting technical implementation
instead of continuing documentation-layer work (considered as an
alternative next priority but not chosen — the architecture remains in
definition phase in substance, per `ARCHITECTURE-MAP.md` §62, and jumping
to implementation would require the specific technical choices §64.5
explicitly defers).

### Consequences

`docs/04-architecture/CORE-ARCHITECTURE.md` exists. `ARCHITECTURE-MAP.md`
§58, §62 and a new §64.6 record its creation and the triage outcome for
the other five candidates. `EXTERNAL-INTEGRATION-ARCHITECTURE.md` is the
recorded next candidate should the owner want to continue this line of
work.

### Affected Areas

`docs/04-architecture/CORE-ARCHITECTURE.md` (new);
`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §62, §64.6).

### Reversal Conditions

If `CORE-ARCHITECTURE.md` is found to have implicitly made a technical
decision it disclaims (contrary to its own §10), that content should be
removed and, if a real decision is needed, recorded separately in this
log — the same reversal condition set for every prior tranche document.
If `PIPELINE-ARCHITECTURE.md` is later drafted and found to duplicate
`CORE-ARCHITECTURE.md` §6 rather than add distinct content, that
duplication should be resolved by merging rather than left standing.

### Related Research

None — this decision concerns software-architecture mechanics
independent of the research layer.

### Related Questions

None directly — this decision concerns architecture-document creation.

---

## DEC-022 — EXTERNAL-INTEGRATION-ARCHITECTURE.md Drafted

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Following the owner's explicit confirmation to proceed with the next
candidate DEC-021 identified, `docs/04-architecture/
EXTERNAL-INTEGRATION-ARCHITECTURE.md` is drafted, formalizing
`ARCHITECTURE-MAP.md` §29-31 (External Integration Layer, External Data
Boundary, Cloud Detector Integration). It defines: the adapter isolation
principle (§3, narrowing §27's general Dependency Isolation to the exact
boundary where data or a request crosses outside the local system); a
distinction between outbound integrations (user text sent externally) and
inbound-only ones (an artifact fetched, nothing of the user's sent) that
the earlier sections did not separately name; the concrete obligations
§30's external-data-boundary requirements impose at that adapter boundary
specifically, rather than left to interface-layer convention; how a cloud
detector's result must be tagged and reported as an external observation
per `ANALYSIS-ARCHITECTURE.md` §7, never substituted for a local
capability's own result (§31); a fifth failure/availability state
("external boundary unreachable") that extends `CORE-ARCHITECTURE.md`
§9's four-state taxonomy, distinguishing "the boundary itself was
unreachable" from "the capability ran and failed"; and the single
crossing point at which `ARCHITECTURE-MAP.md` §49's security controls for
downloaded artifacts must attach. It selects no specific external
provider, protocol, data format, or security-control mechanism.

### Rationale

`DECISION-LOG.md` DEC-021 already assessed this document as "likely
ready" on the same evidence-independent test that made
`CORE-ARCHITECTURE.md` draftable — §29-31 describe boundary and isolation
mechanics, not a scientific claim requiring per-language or per-model
evidence — and identified it as the recorded next candidate. The owner's
confirmation to proceed with that recommendation is the authorization
this decision executes.

### Alternatives Considered

Drafting `CONFIGURATION-ARCHITECTURE.md` or `REPORTING-ARCHITECTURE.md`
instead (rejected for this pass — DEC-021 assessed both as "reasonably
specified but not evaluated to the same depth," meaning a diligent
drafting pass would need to start with that evaluation, not proceed
straight to drafting as `EXTERNAL-INTEGRATION-ARCHITECTURE.md` could);
attempting `PLUGIN-ARCHITECTURE.md` (rejected — DEC-021 found no parent
section exists for it at all, so drafting it now would mean inventing a
scope, contrary to `NO-INVENTION-RULES.md`).

### Consequences

`docs/04-architecture/EXTERNAL-INTEGRATION-ARCHITECTURE.md` exists,
formalizing generic adapter/boundary mechanics only.
`ARCHITECTURE-MAP.md` §58, §62 and §64.6 should be updated to record its
creation. `CONFIGURATION-ARCHITECTURE.md` and `REPORTING-ARCHITECTURE.md`
remain the next candidates if the owner wants to continue this line of
work, still pending the deeper evaluation DEC-021 deferred for both.

### Affected Areas

`docs/04-architecture/EXTERNAL-INTEGRATION-ARCHITECTURE.md` (new);
`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §62, §64.6).

### Reversal Conditions

If `EXTERNAL-INTEGRATION-ARCHITECTURE.md` is found to have implicitly
selected a specific provider, protocol, or security mechanism contrary to
its own §10, that content should be removed and, if a real decision is
needed, recorded separately in this log — the same reversal condition set
for every prior tranche document. If the outbound/inbound-only
distinction (§4) proves not to match how `CAPABILITY-ARCHITECTURE.md`
capabilities actually use external integrations once implemented, that
distinction should be revised rather than left standing as a mismatch.

### Related Research

None — this decision concerns software-architecture mechanics
independent of the research layer.

### Related Questions

None directly — this decision concerns architecture-document creation.

---

## DEC-023 — REPORTING-ARCHITECTURE.md Assessed Ready; CONFIGURATION-ARCHITECTURE.md Found Blocked by an Unrecorded Scoping Overlap

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Following the owner's confirmation to proceed with the deeper evaluation
DEC-021 deferred, `CONFIGURATION-ARCHITECTURE.md` (§36) and
`REPORTING-ARCHITECTURE.md` (§38) were each evaluated against §64.6's
readiness test. Findings, recorded in `ARCHITECTURE-MAP.md` §64.7:

1. **`REPORTING-ARCHITECTURE.md`** is assessed **structurally ready**.
   Its obligations are already scattered concretely across every
   sub-document drafted so far (`CORE-ARCHITECTURE.md` §9,
   `ANALYSIS-ARCHITECTURE.md` §7, `VALIDATION-ARCHITECTURE.md` §9,
   `EXTERNAL-INTEGRATION-ARCHITECTURE.md` §5-7), plus §38's own content
   list and the reinforcing principles in §21, §51 and §56. Drafting it
   would unify already-required obligations, not invent new ones. It is
   **not drafted by this decision** — only assessed — pending the
   owner's separate confirmation to draft, consistent with this
   project's macro-tranche-boundary practice (`DEC-004`).
2. **`CONFIGURATION-ARCHITECTURE.md`** is assessed **not yet ready**, for
   a reason distinct from any prior tranche document's blocker: this
   evaluation found that §36's content list substantially overlaps §37's
   (Evaluation Profiles) content list, and `ARCHITECTURE-MAP.md` nowhere
   states whether an Evaluation Profile is a specialization of
   Configuration, a separate parallel concept, or the same thing under
   two names. This gap was previously unrecorded. Per
   `docs/99-backlog/POST-INVENTORY-QUEUE.md`'s Governing Rule and
   `NO-INVENTION-RULES.md`, this decision does not resolve the
   relationship — it records the gap and leaves
   `CONFIGURATION-ARCHITECTURE.md` undrafted pending a scoping decision.

### Rationale

The owner asked specifically for the deeper evaluation DEC-021 had
deferred for both documents — "not evaluated to the same depth" as
`CORE-ARCHITECTURE.md` and `EXTERNAL-INTEGRATION-ARCHITECTURE.md`.
Applying that same depth surfaced a real, previously unnoticed
overlap for one of the two candidates — exactly the kind of finding
`docs/99-backlog/CLAUDE-CONSOLIDATION-INSTRUCTIONS.md`'s
Inventory → Audit → Change → Verify discipline exists to catch before it
gets baked into a new document silently. Drafting
`CONFIGURATION-ARCHITECTURE.md` around the overlap (by picking either
reading of the Configuration/Evaluation-Profile relationship without
recording the choice) would have repeated the exact failure mode
`NO-INVENTION-RULES.md` exists to prevent — an unrecorded structural
decision presented as if it were already settled.

### Alternatives Considered

Drafting `CONFIGURATION-ARCHITECTURE.md` anyway, treating Evaluation
Profiles as a subset of Configuration or vice versa (rejected — either
choice is a real scoping decision, not something this evaluation is
authorized to make silently); deferring the `REPORTING-ARCHITECTURE.md`
evaluation until `CONFIGURATION-ARCHITECTURE.md`'s overlap was resolved,
on the theory the two should proceed together (rejected — the two
documents' readiness turned out to be independent, and gating one on the
other would delay a document that is genuinely ready without cause).

### Consequences

`ARCHITECTURE-MAP.md` §64.6's `CONFIGURATION-ARCHITECTURE.md`/
`REPORTING-ARCHITECTURE.md` bullet and a new §64.7 record these findings.
`REPORTING-ARCHITECTURE.md` becomes the recorded next candidate for
drafting, pending separate confirmation.
`CONFIGURATION-ARCHITECTURE.md` is blocked until a scoping decision on
its relationship to Evaluation Profiles (§37) is proposed and recorded in
this log in its own right.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§64.6, new §64.7). No new
sub-document created by this decision.

### Reversal Conditions

If the Configuration/Evaluation-Profile scoping decision, once made,
finds the overlap was illusory (e.g. the two lists were always intended
to describe the same object under two names, and no real ambiguity
existed), this decision's characterization of `CONFIGURATION-ARCHITECTURE.md`
as blocked should be revised and the document drafted without further
delay.

### Related Research

None — this decision concerns software-architecture mechanics
independent of the research layer.

### Related Questions

None directly — this decision concerns architecture-document evaluation
and a documentation-scoping gap, not a scientific question.

---

## DEC-024 — REPORTING-ARCHITECTURE.md Drafted

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Following the owner's explicit confirmation to proceed with the
candidate DEC-023 assessed as structurally ready,
`docs/04-architecture/REPORTING-ARCHITECTURE.md` is drafted, formalizing
`ARCHITECTURE-MAP.md` §38 (Reporting Layer) together with §21 (Evaluation
Layer). Rather than formalizing a section range no other document yet
touched (as `CORE-ARCHITECTURE.md` and `EXTERNAL-INTEGRATION-ARCHITECTURE.md`
did), this document's task was to consolidate reporting obligations
already required, individually, by four documents already drafted:
`CORE-ARCHITECTURE.md` §9's failure/eligibility taxonomy (extended to a
fifth state by `EXTERNAL-INTEGRATION-ARCHITECTURE.md` §7);
`ANALYSIS-ARCHITECTURE.md` §7's output-category tagging;
`VALIDATION-ARCHITECTURE.md` §9's missing-evidence states (`FID-043`),
generalized in this document to every dimension a report covers, not
only validation; and `EXTERNAL-INTEGRATION-ARCHITECTURE.md` §5-6's
external-observation tagging and data-transfer logging. It organizes the
report schema into an observation tier (individual, unaggregated results
with every field the source documents already require intact) and a
summary tier (any human-readable rollup, required to be derived from,
and traceable back to, the observation tier — never an independent,
potentially divergent record). It selects no specific serialization
format, storage technology, or rendering/UI, and explicitly does not
resolve the `CONFIGURATION-ARCHITECTURE.md`/Evaluation-Profile scoping
overlap `DECISION-LOG.md` DEC-023 recorded.

### Rationale

`DECISION-LOG.md` DEC-023 already assessed this document as structurally
ready, finding its content already scattered across every sub-document
drafted so far rather than merely conceptually available in
`ARCHITECTURE-MAP.md`. The owner's confirmation to proceed is the
authorization this decision executes, consistent with this project's
macro-tranche-boundary practice (`DEC-004`) of drafting only after
separate, explicit confirmation distinct from the evaluation step itself.

### Alternatives Considered

Waiting for the `CONFIGURATION-ARCHITECTURE.md` scoping question to
resolve before drafting this document (rejected — DEC-023 already found
the two documents' readiness to be independent, and this document's own
§2 and §11 make explicit that it depends on neither the existence nor the
resolution of that overlap, only on being able to record whichever
configuration/evaluation-profile information exists); inventing a
concrete serialization format or UI to make the document feel more
"complete" (rejected — `ARCHITECTURE-MAP.md` §43 reserves this for
Development, and doing so here would violate the same discipline every
prior tranche document has followed).

### Consequences

`docs/04-architecture/REPORTING-ARCHITECTURE.md` exists, the eighth
sub-document in 04-architecture. `ARCHITECTURE-MAP.md` §58, §62 and §64.7
should be updated to record its creation.
`CONFIGURATION-ARCHITECTURE.md` remains the last of Tranche 4's original
six candidates still blocked, pending its own scoping decision;
`PIPELINE-ARCHITECTURE.md` and `PLUGIN-ARCHITECTURE.md` remain open
scoping questions as before.

### Affected Areas

`docs/04-architecture/REPORTING-ARCHITECTURE.md` (new);
`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §62, §64.7).

### Reversal Conditions

If `REPORTING-ARCHITECTURE.md` is found to have implicitly selected a
specific serialization format, storage technology, or certification
criterion contrary to its own §11, that content should be removed and, if
a real decision is needed, recorded separately in this log — the same
reversal condition set for every prior tranche document. If the
observation-tier/summary-tier split (§3) proves unworkable once a
concrete schema is implemented, that split should be revised rather than
left standing as a mismatch.

### Related Research

None — this decision concerns software-architecture mechanics
independent of the research layer.

### Related Questions

None directly — this decision concerns architecture-document creation.

---

## DEC-025 — Configuration/Evaluation-Profile Scoping Resolved; CONFIGURATION-ARCHITECTURE.md Drafted

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Resolving the scoping question `DECISION-LOG.md` DEC-023 recorded (an
unrecorded overlap between `ARCHITECTURE-MAP.md` §36's Configuration
Layer content list and §37's Evaluation Profile content list): the two
are distinct, composable concepts, not the same object under two names,
and not a strict subset relationship either.

- **Configuration** (§36) governs a single request/run's operational
  settings — what a specific execution actually does (language, pipeline,
  enabled capabilities, transformation constraints, which profile(s)
  apply, external services, resource limits, output format, logging
  level).
- **An Evaluation Profile** (§37) is a versioned, named, explicitly-scoped
  bundle of techniques, detectors, languages, datasets, transformations,
  metrics, thresholds, date, and evidence baseline — grounded not only in
  §37 but, decisively, in `docs/03-scientific-specification/
  SPECIFICATION-MAP.md` §27 ("No Universal Success Claim": "effectiveness
  is evaluated against a versioned, explicitly defined evaluation
  profile") and §28 (Effectiveness Profiles: baseline, conservative,
  multilingual, research, regression, release certification). Its purpose
  is scientific/evidentiary — scoping an effectiveness claim to an
  explicit, reproducible basis — not operational.

The overlap in field names (languages, transformations, detectors/
analyzers, thresholds) reflects composition, not duplication: a
Configuration selects *which* Evaluation Profile (by name/version)
governs a given run's effectiveness framing; the Evaluation Profile is
the versioned definition being selected. This is the same relationship
already implicit, but never made explicit until now, in
`ARCHITECTURE-MAP.md` §5 and `CORE-ARCHITECTURE.md` §5 (both already list
"configuration" and "evaluation profile" as two separate, coexisting
interface inputs) and in `ARCHITECTURE-MAP.md` §40 (Reproducibility, which
already lists "configuration" and "evaluation profile" as two separate
reproducibility inputs, side by side).

With this resolved, `docs/04-architecture/CONFIGURATION-ARCHITECTURE.md`
is drafted, formalizing §36 and its now-explicit relationship to §37.

### Rationale

This resolution does not invent a relationship between the two concepts;
it makes explicit a distinction the corpus's own cross-references already
assumed. Three independent places in the already-existing corpus treat
Configuration and Evaluation Profile as separate: `ARCHITECTURE-MAP.md`
§5 and its restatement in `CORE-ARCHITECTURE.md` §5 (an interface accepts
both, as two distinct selections), `ARCHITECTURE-MAP.md` §40 (both listed
as separate reproducibility inputs), and, most decisively,
`SPECIFICATION-MAP.md` §27-28 — an authoritative scientific-specification
document, not merely an architectural one — which defines an evaluation
profile's purpose as preventing an unscoped, universal effectiveness
claim. That purpose has no operational-configuration analogue: a single
production run's Configuration does not itself make a scientific
effectiveness claim, so treating the two as the same concept would have
required ignoring §27-28's own stated rationale for the term.

### Alternatives Considered

Treating Configuration and Evaluation Profile as the same concept under
two names (rejected — directly contradicted by §5/`CORE-ARCHITECTURE.md`
§5 and §40 already listing both as separate, coexisting items; if they
were one concept, listing both would be redundant, and the corpus does
not otherwise duplicate list items this way); treating Evaluation Profile
as a strict subset of Configuration (rejected — `SPECIFICATION-MAP.md`
§27-28 grounds Evaluation Profile in the scientific/evidentiary layer,
with named profiles such as "release certification" that a single
request's operational Configuration would not itself define or version);
leaving `CONFIGURATION-ARCHITECTURE.md` blocked indefinitely pending
further evidence (rejected — the ambiguity was resolvable from evidence
already in the corpus; further deferral would have been avoidable delay,
not genuine caution).

### Consequences

`docs/04-architecture/CONFIGURATION-ARCHITECTURE.md` exists, the ninth
sub-document in 04-architecture and the last of Tranche 4's original six
candidates to be resolved one way or another (`PIPELINE-ARCHITECTURE.md`
and `PLUGIN-ARCHITECTURE.md` remain open scoping questions, unaffected by
this decision). `ARCHITECTURE-MAP.md` §58, §62 and §64.7 should be updated
to record both the scoping resolution and the document's creation.
Separately, this evaluation noted that §36's own term "validation
profile" is not itself defined by `VALIDATION-ARCHITECTURE.md` or any
other document — a smaller, distinct gap this decision does not resolve;
`CONFIGURATION-ARCHITECTURE.md` treats it as an open field name pending
its own definition rather than inventing a meaning for it.

### Affected Areas

`docs/04-architecture/CONFIGURATION-ARCHITECTURE.md` (new);
`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §62, §64.7).

### Reversal Conditions

If a future document finds that Configuration and Evaluation Profile were
in fact intended as a single concept (contrary to the reading in this
decision), or that the composition relationship described here does not
match how `CAPABILITY-ARCHITECTURE.md` capabilities or
`VALIDATION-ARCHITECTURE.md` validators actually consume a Configuration
once implemented, this decision should be revisited and revised rather
than left standing as a mismatch. If `CONFIGURATION-ARCHITECTURE.md` is
found to have implicitly selected a specific configuration format,
schema, or storage mechanism contrary to its own "What This Document Does
Not Decide" section, that content should be removed and, if a real
decision is needed, recorded separately in this log.

### Related Research

None — this decision concerns software-architecture and scientific-
specification cross-referencing, not new research evidence.

### Related Questions

None directly — this decision concerns architecture-document scoping and
creation.

---

## DEC-026 — PIPELINE-ARCHITECTURE.md Resolved as Not Needed; Evaluation Layer Gap Recorded

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Resolving the last readily-resolvable scoping question from Tranche 4's
original six candidates: `PIPELINE-ARCHITECTURE.md` is **not needed as a
separate document**. Its full plausible scope — pipeline construction,
stage execution order, dispatch flow — is already formalized by
`docs/04-architecture/CORE-ARCHITECTURE.md` §6 (Orchestration Layer,
including a concrete 7-step dispatch flow) and §3 (High-Level Pipeline,
restated from `ARCHITECTURE-MAP.md` §3). An exhaustive search of
`ARCHITECTURE-MAP.md` for any pipeline concept beyond this single, fixed,
linear flow — composition, branching, multiple pipeline "shapes," a
versioned pipeline registry, conditional or parallel stage execution —
found none: the terms do not appear anywhere in the corpus. Drafting a
separate `PIPELINE-ARCHITECTURE.md` would therefore either duplicate
`CORE-ARCHITECTURE.md` §6 verbatim or invent pipeline concepts the corpus
does not support — both contrary to `NO-INVENTION-RULES.md`.

Separately, this evaluation surfaced a genuine, distinct, and previously
unflagged gap: `ARCHITECTURE-MAP.md` §21-22 (Evaluation Layer,
Experimental Matrix) — the pipeline's EVALUATION stage — is not
formalized by any current or candidate document.
`docs/04-architecture/CORE-ARCHITECTURE.md` §3 explicitly disclaims
formalizing it beyond result-aggregation; `REPORTING-ARCHITECTURE.md`
formalizes only the reporting of results, not the evaluation/benchmarking
mechanics themselves (benchmark execution, detector comparison,
regression analysis, statistical analysis, per §21). This decision does
not add a new candidate document to resolve that gap — proposing a new
§58 candidate that was never on the original list would itself be a
structural decision beyond what this evaluation was asked to do — it only
records the gap for the owner's future consideration.

### Rationale

The same evidence-based method that resolved DEC-025's Configuration/
Evaluation-Profile overlap applies here: before treating a scoping
question as blocked indefinitely, check whether the corpus's own text
already resolves it. Here it does, but in the opposite direction from
DEC-025 — rather than finding a real, distinct scope that merely needed
articulating, this evaluation found no distinct scope exists at all.
Recording "not needed" is itself a real scoping decision (per this
project's standing practice that structural/scope decisions must be
proposed and recorded, not silently skipped) — it prevents a future
contributor from treating `PIPELINE-ARCHITECTURE.md`'s continued absence
from `docs/04-architecture/` as an oversight rather than a considered
conclusion.

### Alternatives Considered

Drafting a placeholder `PIPELINE-ARCHITECTURE.md` anyway, restating
`CORE-ARCHITECTURE.md` §6 under a different title (rejected — pure
duplication serves no purpose and risks the two documents silently
drifting apart over time, the exact failure `ARCHITECTURE-MAP.md` §57 and
`LANGUAGE-ARCHITECTURE.md` §5 warn against for other duplicated-bookkeeping
cases); silently leaving the Evaluation Layer gap unrecorded now that
`PIPELINE-ARCHITECTURE.md` is resolved (rejected —
`docs/99-backlog/POST-INVENTORY-QUEUE.md`'s Governing Rule requires a gap
found during an audit be recorded, not silently dropped because it fell
outside the specific question being resolved); unilaterally proposing a
new `EVALUATION-ARCHITECTURE.md` candidate to close that gap (rejected —
adding a candidate document not on the original `§58` list is itself a
scope decision the owner should weigh in on, not something to decide
unilaterally while resolving an unrelated question).

### Consequences

`ARCHITECTURE-MAP.md` §58's candidate list and §64.6/§64.7 should mark
`PIPELINE-ARCHITECTURE.md` as resolved ("not needed — see
`CORE-ARCHITECTURE.md` §6") rather than a pending candidate.
`CORE-ARCHITECTURE.md` §2 and §10's "left open" language about
`PIPELINE-ARCHITECTURE.md` should be updated to reflect the resolution.
The Evaluation Layer (§21-22) gap is recorded as an open finding, not
resolved by this decision. `PLUGIN-ARCHITECTURE.md` remains the only
genuinely unresolved scoping question among Tranche 4's original six
candidates — unlike `PIPELINE-ARCHITECTURE.md` and
`CONFIGURATION-ARCHITECTURE.md`, its blocker is a total absence of any
corpus text to reason from, not an overlap or duplication question this
kind of evidence-based analysis can resolve; it requires the owner's own
scoping input on what "plugin" should mean for this project, if anything.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§58, §64.6, §64.7, new
§64.8); `docs/04-architecture/CORE-ARCHITECTURE.md` (§2, §10). No new
sub-document created by this decision.

### Reversal Conditions

If a future need arises for a pipeline concept `ARCHITECTURE-MAP.md`
does not currently describe (e.g. conditional branching, multiple
named pipeline topologies), that need should be proposed and recorded as
its own decision — at which point `PIPELINE-ARCHITECTURE.md` (or an
equivalent) may become genuinely necessary, and this decision's "not
needed" conclusion should be revisited rather than treated as permanent.

### Related Research

None — this decision concerns software-architecture document scoping.

### Related Questions

None directly — the Evaluation Layer gap noted above is an architecture-
documentation gap, not a research question, and is recorded in
`ARCHITECTURE-MAP.md` rather than `OPEN-QUESTIONS.md` for that reason,
consistent with how the `PIPELINE-ARCHITECTURE.md`/`PLUGIN-ARCHITECTURE.md`
scoping questions have been recorded throughout Tranche 4.

---

## DEC-027 — Cross-Reference Consolidation Pass Over `docs/04-architecture/`

### Date

2026-09-13

### Status

ACCEPTED

### Decision

With Tranche 4 concluded (DEC-021 through DEC-026), `docs/04-architecture/`
now holds ten files (nine sub-documents plus `ARCHITECTURE-MAP.md`), most
written or edited in rapid succession over a few days. Following this
project's own precedent (`docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md`,
which performed the same kind of pass over `00-project` through early
`03-scientific-specification`), this decision records a consolidation
pass scoped to `docs/04-architecture/` alone: a check for stale
cross-references, contradictions, duplication, terminology drift, and
missing cross-references among the ten files, per
`docs/99-backlog/CLAUDE-CONSOLIDATION-INSTRUCTIONS.md` Phases 1-6. Per
that document's Phase 10, only changes classified as mechanical (no new
scope or content judgment) were applied directly; anything else is
recorded below for the owner rather than resolved.

**Mechanical fixes applied directly** (cross-reference additions and
citation corrections only — no requirement, schema, or scope content was
changed):

1. `CORE-ARCHITECTURE.md` §9 — its four-state failure taxonomy was
   presented as closed even though `EXTERNAL-INTEGRATION-ARCHITECTURE.md`
   §7 (drafted afterward, DEC-022) adds a fifth state, restated by
   `REPORTING-ARCHITECTURE.md` §4. Added a forward pointer; also replaced
   the placeholder "a Reporting Layer document, §10" with a direct
   pointer to `REPORTING-ARCHITECTURE.md`.
2. `CORE-ARCHITECTURE.md` §9 and `REPORTING-ARCHITECTURE.md` §4 both
   cited "`CAPABILITY-ARCHITECTURE.md` §10's `NOT_SUPPORTED` state" — but
   that section defines only the per-language map structure, not the
   state itself. Corrected both citations to `SPECIFICATION-MAP.md` §22,
   the state's actual origin, matching the attribution
   `LANGUAGE-ARCHITECTURE.md` §3 already used correctly.
3. `CAPABILITY-ARCHITECTURE.md` §13 cited "`ARCHITECTURE-MAP.md` §2 and
   §29 (Independent Detectors)" — verified that `ARCHITECTURE-MAP.md` §29
   is "External Integration Layer," not "Independent Detectors," and
   that the "Independent Detectors" heading exists only in
   `docs/02-research/R04-ai-generated-text-detection-research.md` §29.
   Corrected the citation to name that document.
4. `CAPABILITY-ARCHITECTURE.md` §6 — its `DEGRADED`-state reporting
   requirement pointed only at `ARCHITECTURE-MAP.md` §38; added a pointer
   to `REPORTING-ARCHITECTURE.md`, which now formalizes that requirement
   concretely.
5. `CAPABILITY-ARCHITECTURE.md` §10 — added a note that
   `CONFIGURATION-ARCHITECTURE.md` §3 depends on this section's
   eligibility rule and was drafted after this document, previously
   unreferenced here.
6. `VALIDATION-ARCHITECTURE.md` §9 — added a pointer from its
   missing-evidence discipline to `REPORTING-ARCHITECTURE.md` §5, which
   generalizes it to every report dimension.
7. `VALIDATION-ARCHITECTURE.md` §14 (renumbered §15 by DEC-031, which
   inserted a new §14) — added an acknowledgment that
   `CONFIGURATION-ARCHITECTURE.md` §5 names this document as owning the
   still-undefined "validation profile" field; not resolved, only
   acknowledged on both sides now.
8. `ANALYSIS-ARCHITECTURE.md` §7 — added a pointer from Output Category
   Tagging to `REPORTING-ARCHITECTURE.md` §6, which requires the tag
   travel into the report schema.
9. `LANGUAGE-ARCHITECTURE.md` §9 — its "does not resolve DCQ-006/007/008"
   language was stale now that all three (External Integration,
   Reporting, Configuration) are resolved by name; updated, and added a
   pointer from its `validation_status: mixed` discipline to
   `REPORTING-ARCHITECTURE.md` §5.
10. `DATA-MODEL.md` §2 — added the reverse of a relationship
    `EXTERNAL-INTEGRATION-ARCHITECTURE.md` §2 already stated one-way
    (the boundary-crossing vs. post-arrival distinction between the two
    documents).
11. `CONFIGURATION-ARCHITECTURE.md` §3 — its restatement of
    `ARCHITECTURE-MAP.md` §36's field list had silently replaced §36's
    literal "validation profile" with "which profile(s) apply" without
    flagging that this folds in DEC-025's separate Evaluation Profile
    concept. Clarified the attribution: §36 itself names only "validation
    profile"; the Evaluation Profile reference comes from DEC-025, not
    from §36's own text.

**Recorded, not resolved — requires owner decision:**

`CAPABILITY-ARCHITECTURE.md` §6 defines a capability's *own* lifecycle
enum (`DISCOVERED → EXPERIMENTAL → VALIDATED → ACTIVE → DEGRADED →
DEPRECATED → RETIRED`) and §10 states that a capability's per-language
`languages` map holds "a map from language code to lifecycle state (§6)."
But `LANGUAGE-ARCHITECTURE.md`, `ANALYSIS-ARCHITECTURE.md`, and
`REPORTING-ARCHITECTURE.md` (all drafted after `CAPABILITY-ARCHITECTURE.md`)
populate that same per-language map with `RESEARCH_ONLY` and
`NOT_SUPPORTED` — values that are not members of §6's enum and that
originate instead in `SPECIFICATION-MAP.md` §22's separate default
vocabulary. No document states whether `NOT_SUPPORTED`/`RESEARCH_ONLY`
should become additional members of §6's own enum, or remain a distinct
vocabulary layered on top of it. This is the same class of "lifecycle-
state vocabulary drift" `docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md`
already found and deferred once at the cross-area level (§5/§13 there);
it now reproduces inside `04-architecture`'s own sub-documents. A note
recording this gap, without resolving it, was added to
`CAPABILITY-ARCHITECTURE.md` §10.

### Rationale

The same discipline applied throughout Tranche 4 — apply what the
evidence already settles, record rather than guess at what it does not —
extends naturally to consolidation work: additive cross-references and
citation corrections change no requirement or scope and are safe to
apply directly, per `CLAUDE-CONSOLIDATION-INSTRUCTIONS.md` Phase 10's own
"safe automatic change" category and the precedent already set by
`docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md` §11. The one genuine
content question found (the lifecycle-enum/per-language-vocabulary
relationship) involves a real choice among plausible resolutions and is
therefore left for the owner, exactly as DCQ-005 was in the prior
consolidation pass.

### Alternatives Considered

Silently reconciling the lifecycle-enum/vocabulary gap by picking one of
the plausible resolutions unilaterally (rejected — this is a content
decision about a formal enum's membership, not a mechanical fix, and
`NO-INVENTION-RULES.md` and this project's standing practice both require
such decisions to be proposed and recorded, not silently made);
performing the full Q001 cross-area audit instead of a scoped
04-architecture-only pass (deferred — Q001 remains a separate, larger
undertaking per the prior consolidation report §13/§14, not something to
fold into this pass without being asked); leaving the stale
cross-references uncorrected on the grounds that no reader had yet been
confused by them (rejected — the prior consolidation report's own
precedent already established mechanical fixes as safe to apply
proactively rather than waiting for a symptom).

### Consequences

The ten `docs/04-architecture/` files are more internally consistent and
their cross-references reflect the documents that actually exist as of
DEC-026, rather than the state each was written in. No requirement,
schema field, taxonomy, or scope decision was changed by this pass — only
pointers and citations. The lifecycle-enum/vocabulary gap remains open
and is now visible in `CAPABILITY-ARCHITECTURE.md` §10 itself, not only
in this log entry.

### Affected Areas

`docs/04-architecture/CORE-ARCHITECTURE.md` (§9),
`docs/04-architecture/CAPABILITY-ARCHITECTURE.md` (§6, §10, §13),
`docs/04-architecture/VALIDATION-ARCHITECTURE.md` (§9, §14 — renumbered
§15 by DEC-031),
`docs/04-architecture/ANALYSIS-ARCHITECTURE.md` (§7),
`docs/04-architecture/LANGUAGE-ARCHITECTURE.md` (§9),
`docs/04-architecture/DATA-MODEL.md` (§2),
`docs/04-architecture/REPORTING-ARCHITECTURE.md` (§4),
`docs/04-architecture/CONFIGURATION-ARCHITECTURE.md` (§3). No new
sub-document created; no existing requirement or scope changed.

### Reversal Conditions

If the owner resolves the lifecycle-enum/vocabulary gap in a future
decision, the note in `CAPABILITY-ARCHITECTURE.md` §10 should be replaced
with whatever concrete rule that decision establishes, rather than left
alongside it.

### Related Research

None — this decision concerns documentation cross-reference consistency,
not scientific content.

### Related Questions

None new — the lifecycle-enum/vocabulary gap is an architecture-
documentation gap in the same family as the Evaluation Layer gap DEC-026
recorded, not a research question for `OPEN-QUESTIONS.md`.

---

## DEC-028 — Correct a Mislabeled DCQ Cross-Reference in Three `docs/04-architecture/` Documents

### Date

2026-09-13

### Status

ACCEPTED

### Decision

While applying DEC-027's consolidation fixes, a further, more
significant citation error was found and is corrected by this decision:
`CORE-ARCHITECTURE.md` §10, `EXTERNAL-INTEGRATION-ARCHITECTURE.md` §10,
and (introduced by DEC-027's own edit, then corrected in the same pass)
`LANGUAGE-ARCHITECTURE.md` §9 all stated that the External Integration,
Reporting, and Configuration Layers being undefined was tracked as
`DCQ-006`, `DCQ-007`, and/or `DCQ-008` in
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md`, and that drafting
`EXTERNAL-INTEGRATION-ARCHITECTURE.md`, `REPORTING-ARCHITECTURE.md`, and
`CONFIGURATION-ARCHITECTURE.md` resolved those items.

This is factually wrong. `DOCUMENTATION-CHANGE-QUEUE.md`'s actual
DCQ-006 ("Propagate R02/R03/R04/R05 Literature Findings Beyond the
Research Layer"), DCQ-007 ("Propagate Two Scientific-Integrity Gaps
Found by the Q001 Audit"), and DCQ-008 ("Propagate Q-008/R09
Local-Deployment Findings to Architecture and Specification") are all
about propagating specific research findings into per-language
capability states and requirements — the same items `DEC-016` through
`DEC-019` already correctly used to explain why `ANALYSIS-` and
`LANGUAGE-ARCHITECTURE.md` (Tranche 3) were blocked. None of the eight
items in `DOCUMENTATION-CHANGE-QUEUE.md` is about the External
Integration, Reporting, or Configuration Layers specifically — the
closest match is `DCQ-004` ("Introduce External Evidence Boundary,"
still `PENDING`), whose "Required Updates" list includes "Architecture,"
and which genuinely is the subject `EXTERNAL-INTEGRATION-ARCHITECTURE.md`
addresses. No DCQ item exists at all for Reporting or Configuration
Layer creation — those gaps were simply never filed in
`DOCUMENTATION-CHANGE-QUEUE.md`, and the "DCQ-006/007/008" label attached
to them in the three documents above appears to have been an
unverified restatement, not a citation to anything that actually says
that.

Corrected: `CORE-ARCHITECTURE.md` §10 and `EXTERNAL-INTEGRATION-ARCHITECTURE.md`
§10 now state plainly that DCQ-006/007/008 are unrelated
research-propagation items, and separately that the External
Integration/Reporting/Configuration Layers are formalized by their own
three documents with no DCQ item ever tracking that fact — except for
the External Integration Layer specifically, where `DCQ-004` is now
named as the actual (still-`PENDING`) matching item, recorded in
`DOCUMENTATION-CHANGE-QUEUE.md` itself with a note, not marked resolved.
`LANGUAGE-ARCHITECTURE.md` §9's version of the same error, introduced
minutes earlier in this same consolidation pass (DEC-027), is corrected
identically.

### Rationale

`NO-INVENTION-RULES.md` requires that a citation actually say what it is
cited for; a governance document that confidently cites the wrong
tracking item is worse than one that cites nothing, because it looks
verified when it is not. This was caught only because DEC-027's own
verification step — reading the actual target of every citation before
trusting a sub-agent's cross-reference audit — was applied to a citation
outside that audit's original findings list, on the general principle
that a consolidation pass should follow every citation it touches back
to its stated source, not just the ones flagged by the tool that
produced the initial findings.

### Alternatives Considered

Leaving the error in place since it does not affect any requirement or
technical decision (rejected — a governance log whose own citations are
unverified undermines the traceability this project's documentation
exists to provide, per `docs/01-governance/P00-project-governance.md`'s
authority hierarchy and `NO-INVENTION-RULES.md`'s evidentiary discipline
generally); marking `DCQ-004` `VERIFIED` or `CLOSED` now that
`EXTERNAL-INTEGRATION-ARCHITECTURE.md` exists (rejected — DCQ-004's
Required Updates list five areas, only one of which,
Architecture, has anything drafted against it; declaring the whole item
resolved would overstate what has actually been done, and deciding
whether a partially-addressed item's status should change is a content
judgment for the owner, not a mechanical fix).

### Consequences

`CORE-ARCHITECTURE.md`, `EXTERNAL-INTEGRATION-ARCHITECTURE.md`, and
`LANGUAGE-ARCHITECTURE.md` no longer misattribute a documentation-gap
resolution to DCQ items that do not track it.
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` DCQ-004 carries a note
identifying `EXTERNAL-INTEGRATION-ARCHITECTURE.md` as addressing its
Architecture line, without changing its `PENDING` status. No requirement
or scope content was changed.

### Affected Areas

`docs/04-architecture/CORE-ARCHITECTURE.md` (§10),
`docs/04-architecture/EXTERNAL-INTEGRATION-ARCHITECTURE.md` (§10),
`docs/04-architecture/LANGUAGE-ARCHITECTURE.md` (§9),
`docs/00-project/DOCUMENTATION-CHANGE-QUEUE.md` (DCQ-004, note added).

### Reversal Conditions

If the owner decides `DCQ-004` should be marked resolved, partially
resolved, or re-scoped now that its Architecture line has a document
against it, that decision should be recorded as its own entry rather
than inferred from this one.

### Related Research

None — this decision concerns a documentation citation error, not
scientific content.

### Related Questions

None — this is a citation-accuracy correction, not a new open question.

---

## DEC-029 — Record a Confirmed Contradiction in `ANALYSIS-ARCHITECTURE.md` §4/§5's Use of `DISCOVERED`

### Date

2026-09-13

### Status

ACCEPTED

### Decision

While researching DEC-030's lifecycle-enum question (below), a distinct,
confirmed textual contradiction was found and is recorded here without
being resolved. `CAPABILITY-ARCHITECTURE.md` §6 defines `DISCOVERED` as
requiring an existing research-registry entry: "a candidate method or
model has been identified in the research layer (an `R-XXXX` entry
exists) but no capability record has been created yet." But
`ANALYSIS-ARCHITECTURE.md` §4 states that a watermark-analysis capability
for a language with **no** citable scientific source "may still be
proposed as `DISCOVERED` (`CAPABILITY-ARCHITECTURE.md` §6) if a
project-internal experiment is planned, which is a different claim than
citing existing evidence" — proposing `DISCOVERED` status precisely where
§6's own precondition (an `R-XXXX` entry already existing) is not met, a
*planned* experiment being explicitly distinguished from "citing existing
evidence."

Separately, `ANALYSIS-ARCHITECTURE.md` §5 uses `DISCOVERED` as if it were
already a valid value inside the same per-language `languages` map that
`SPECIFICATION-MAP.md` §22.1 populates with `RESEARCH_ONLY` ("for any
capability whose `languages` map includes Russian or Indonesian at any
state above `DISCOVERED`") — mixing the two vocabularies DEC-030 (below)
addresses, without itself acknowledging that they come from different
documents.

This decision does not resolve either point. Whether a *planned but
not-yet-conducted* project-internal experiment should be sufficient
grounds for `DISCOVERED` status (loosening §6's literal precondition), or
whether `ANALYSIS-ARCHITECTURE.md` §4 should be corrected to require an
actual `R-XXXX` entry first, is a content decision about what evidentiary
bar `DISCOVERED` requires — not a citation error this pass can fix
mechanically, and not settled by DEC-030's sequencing resolution, which
addresses a different question (where `RESEARCH_ONLY`/`NOT_SUPPORTED`
sit relative to §6's enum, not what `DISCOVERED` itself requires).

### Rationale

`NO-INVENTION-RULES.md` and this project's standing practice require a
contradiction found during any audit to be recorded, not silently
resolved by picking whichever reading seems more convenient. This one
surfaced incidentally while researching a different, related question
(DEC-030) — exactly the kind of adjacent finding `POST-INVENTORY-QUEUE.md`'s
Governing Rule already requires recording rather than dropping because it
fell outside the specific question being researched.

### Alternatives Considered

Silently correcting `ANALYSIS-ARCHITECTURE.md` §4 to remove the
"planned experiment" language (rejected — this may reflect a genuine,
intended project position that a planned internal experiment is grounds
enough for `DISCOVERED`, which is a legitimate policy choice, not
obviously wrong; deciding which reading is correct is the owner's call);
silently loosening `CAPABILITY-ARCHITECTURE.md` §6's `DISCOVERED`
definition to accommodate `ANALYSIS-ARCHITECTURE.md`'s usage (rejected
for the same reason, in the other direction).

### Consequences

`ANALYSIS-ARCHITECTURE.md` §4/§5's use of `DISCOVERED` and
`CAPABILITY-ARCHITECTURE.md` §6's definition of it remain in tension.
Anyone relying on `DISCOVERED`'s precise precondition should read both
sections and be aware of this unresolved conflict rather than assume
either alone is authoritative.

### Affected Areas

`docs/04-architecture/ANALYSIS-ARCHITECTURE.md` (§4, §5),
`docs/04-architecture/CAPABILITY-ARCHITECTURE.md` (§6). No file was
edited by this decision beyond this log entry and the cross-reference
DEC-030 adds to `CAPABILITY-ARCHITECTURE.md` §10.

### Reversal Conditions

Resolved when the owner decides which reading of `DISCOVERED`'s
precondition governs, at which point either `ANALYSIS-ARCHITECTURE.md`
§4 or `CAPABILITY-ARCHITECTURE.md` §6 (or both) should be corrected to
match.

### Related Research

None — this is an internal documentation-consistency question, not a
scientific one.

### Related Questions

None new — related to but distinct from the gap DEC-027 recorded and
DEC-030 resolves.

---

## DEC-030 — Resolve the Relationship Between `CAPABILITY-ARCHITECTURE.md` §6's Lifecycle Enum and `SPECIFICATION-MAP.md` §22's Per-Language Vocabulary

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Resolving the gap `DECISION-LOG.md` DEC-027 recorded (and
`docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md` §5S/§13S first flagged
at the cross-area level as unresolved "lifecycle-state vocabulary
drift"), per the owner's explicit direction: `NOT_SUPPORTED` and
`RESEARCH_ONLY` (`SPECIFICATION-MAP.md` §22) are **not** additional
members of `CAPABILITY-ARCHITECTURE.md` §6's enum
(`DISCOVERED → EXPERIMENTAL → VALIDATED → ACTIVE → DEGRADED →
DEPRECATED → RETIRED`). They are a **distinct vocabulary describing a
language's standing before §6's per-language lifecycle state begins to
apply to it** — before any capability-record-level candidate, even a
`DISCOVERED`-level one, has been proposed specifically for that
language. Once a `DISCOVERED`-or-later candidate is proposed for a given
language, that language's entry in the relevant capability's `languages`
map (`CAPABILITY-ARCHITECTURE.md` §10) moves onto §6's own enum; the two
vocabularies are never both populated for the same language at the same
time — one precedes the other, they do not coexist as alternatives.

This is consistent with, though not dictated by, `SPECIFICATION-MAP.md`
§22.1's own Method note ("no capability in this project has yet been
implemented or run through `CAPABILITY-ARCHITECTURE.md`'s Activation
Gate, [so] no cell below is `EXPERIMENTAL`, `VALIDATED`, `ACTIVE`,
`DEGRADED`, `DEPRECATED` or `RETIRED`... Every cell is therefore either
`RESEARCH_ONLY`... or `NOT_SUPPORTED`... A state recorded here is a
documentation default, not a runtime configuration — it must be
revisited once a capability is actually registered"), and with
`CAPABILITY-ARCHITECTURE.md` §6's own definition of `DISCOVERED`
requiring an `R-XXXX` entry to exist (i.e., `DISCOVERED` already
describes a pre-record-creation state, one step before `RESEARCH_ONLY`/
`NOT_SUPPORTED` would need to persist).

This decision does **not** resolve `DECISION-LOG.md` DEC-029's separate,
narrower finding: whether `ANALYSIS-ARCHITECTURE.md` §4's specific use of
`DISCOVERED` (for a language with no existing `R-XXXX` evidence, based on
a merely planned experiment) is itself valid under §6's precondition.
That is a question about what `DISCOVERED` requires, not about where
`RESEARCH_ONLY`/`NOT_SUPPORTED` sit relative to the enum, and remains
open.

### Rationale

A dedicated research pass (not a guess) confirmed the corpus does not
settle this question outright — evidence is suggestive but genuinely
mixed (see the research findings summarized in this decision's
Alternatives Considered). Given that, the owner's explicit choice among
the two live options (`SPECIFICATION-MAP.md` §22.1's "documentation
default, not yet registered" framing supports treating the vocabulary as
prior-and-separate rather than merged into §6's enum) is recorded here as
the resolution, consistent with this project's practice that a genuine
content decision — not resolvable by evidence alone — is the owner's to
make and this log's job to record once made.

### Alternatives Considered

Extending §6's enum to formally include `NOT_SUPPORTED`/`RESEARCH_ONLY`
as its first two members (considered — this was the owner's non-chosen
alternative; it would also have been internally consistent, since
`SPECIFICATION-MAP.md` §22's own flat list already places them before
`EXPERIMENTAL`, but the owner preferred keeping the vocabularies formally
distinct rather than merging them into one enum); leaving the gap
unresolved for a later decision (considered — also offered as an option,
not chosen, since the owner elected to resolve it now); inferring a
resolution silently from the suggestive-but-mixed evidence without
asking (rejected — `ANALYSIS-ARCHITECTURE.md` §4's conflicting use of
`DISCOVERED` for a no-evidence language, found during this same research
pass, is direct proof the evidence does not cleanly converge on one
reading, so resolving this without the owner's explicit choice would
have risked recording an inference as fact).

### Consequences

`CAPABILITY-ARCHITECTURE.md` §10 now states this relationship directly
rather than as an open gap. `LANGUAGE-ARCHITECTURE.md`,
`ANALYSIS-ARCHITECTURE.md`, and `REPORTING-ARCHITECTURE.md`'s existing
use of `RESEARCH_ONLY`/`NOT_SUPPORTED` in the per-language map remains
correct under this resolution and needs no further correction. DEC-029's
narrower `DISCOVERED`-precondition question remains genuinely open and is
not closed by this decision.

### Affected Areas

`docs/04-architecture/CAPABILITY-ARCHITECTURE.md` (§10).

### Reversal Conditions

If, once actual capabilities exist and are registered, this sequencing
proves unworkable in practice (e.g. a language needs to be marked both
"no evidence" and "an experiment is underway" simultaneously in a way
that does not fit a strict before/after ordering), this decision should
be revisited rather than worked around silently.

### Related Research

None — this decision concerns a documentation vocabulary relationship,
not scientific content. The underlying per-language evidence itself
(`SPECIFICATION-MAP.md` §22.1) is unaffected.

### Related Questions

None new — DEC-029 remains the one directly related open item.

---

## DEC-031 — Define "Validation Profile" (`ARCHITECTURE-MAP.md` §36), Resolving `CONFIGURATION-ARCHITECTURE.md` §5's Recorded Gap

### Date

2026-09-13

### Status

ACCEPTED

### Decision

Resolving the gap `DECISION-LOG.md` DEC-025 recorded (and
`CONFIGURATION-ARCHITECTURE.md` §5 confirmed, after a full corpus search,
was defined nowhere at all — not merely uncited, but never elaborated by
any document), per the owner's explicit direction: "validation profile"
is defined as **the same structural pattern as Evaluation Profile,
applied to validation instead of effectiveness**. Concretely, a
Validation Profile is a named, versioned bundle specifying which
validation families (`VALIDATION-ARCHITECTURE.md` §4) apply to a request,
which validator and minimum capability lifecycle state governs each,
which of each family's checks are hard constraints versus soft
objectives (§7) and their acceptance thresholds (documented per §11's
`FID-038`/`FID-039` requirements), and whether regression validation
(§12) against a prior baseline is required. This is defined in full in
`VALIDATION-ARCHITECTURE.md`'s new §14, per that document's own
established authority over validation-family scope (§4) and the
ownership `CONFIGURATION-ARCHITECTURE.md` §5 already assigned it.

An Evaluation Profile and a Validation Profile remain structurally
parallel but evidentially distinct, per this project's existing
Configuration/Evaluation-Profile resolution (DEC-025): the former scopes
a scientific effectiveness *claim*, the latter scopes what evidentiary
bar a specific transformation or output must clear to be reported as
validated. A Configuration selects a Validation Profile by name and
version only — the same one-way-reference discipline DEC-025 established
for Evaluation Profile — never embedding or restating its content
inline.

This decision defines the field's *meaning* only. It does not populate
any specific named Validation Profile (e.g. a concrete "conservative" or
"research" validation profile) — that remains a later, separate task,
consistent with every other sub-document's practice of defining
mechanism before content.

### Rationale

A dedicated research pass confirmed this gap was a clean
`UNKNOWN — INSUFFICIENT PROJECT EVIDENCE`, not a contested-but-resolvable
question like DEC-025's Configuration/Evaluation-Profile overlap had
been — no corpus text anywhere defines or gestures at what "validation
profile" should contain, so no evidence-based resolution was available
(per `NO-INVENTION-RULES.md`, this rules out inferring a definition
silently). The owner's explicit choice to model it on the already-
established, already-successful Evaluation Profile pattern gives this
decision a concrete, non-invented anchor: it borrows a structure this
project has already adopted and reasoned through once (DEC-025), rather
than inventing a new one from nothing.

### Alternatives Considered

Retiring the field as redundant (offered as an option, not chosen by the
owner — this would have required deciding that §36's own "validation
profile" listing was simply an error, which the evidence does not
support any more than it supports a definition: nothing indicates it was
a mistake, only that it was never elaborated); leaving the gap open for
later (offered, not chosen — the owner elected to resolve it now, in the
same session as DEC-030); inventing a definition disconnected from any
existing project concept (rejected outright — would have violated
`NO-INVENTION-RULES.md` regardless of what the owner wanted, since a
definition must still be grounded in what the project's own validation
concepts (families, hard/soft constraints, thresholds, regression) can
actually support, which the adopted definition is).

### Consequences

`ARCHITECTURE-MAP.md` §36's "validation profile" field now has a defined
meaning, symmetrical with "evaluation profile" (§37) in structure and
distinct from it in evidentiary purpose.
`docs/04-architecture/VALIDATION-ARCHITECTURE.md` gains a new §14,
renumbering its former §14 ("What This Document Does Not Decide") to
§15 and former §15 ("Final Principle") to §16 — the two external
citations to the former §14, both in this log's own DEC-027 entry, are
annotated in place with the renumbering rather than rewritten.
`docs/04-architecture/CONFIGURATION-ARCHITECTURE.md` §5, §8, and §9 are
updated to reflect the resolution instead of the prior "undefined" state.
No specific named Validation Profile exists yet — populating one remains
open, consistent with this whole tranche's practice of formalizing
mechanism ahead of content.

### Affected Areas

`docs/04-architecture/VALIDATION-ARCHITECTURE.md` (new §14; former §14→§15,
former §15→§16), `docs/04-architecture/CONFIGURATION-ARCHITECTURE.md`
(§5, §8, §9), `docs/00-project/DECISION-LOG.md` (DEC-027's two citations
of the former §14, annotated).

### Reversal Conditions

If, once actual Validation Profiles are populated, this structure proves
inadequate (e.g. a validation concern arises that doesn't fit the
family/validator/threshold/regression shape defined here), this
decision should be revisited rather than patched silently.

### Related Research

None — this decision concerns a documentation/configuration mechanism,
not scientific content.

### Related Questions

None new — this closes the gap `DECISION-LOG.md` DEC-025 recorded.

---

## DEC-032 — Add the Evaluation Layer as a New Candidate and Draft `EVALUATION-ARCHITECTURE.md`

### Date

2026-09-13

### Status

ACCEPTED

### Decision

`DECISION-LOG.md` DEC-026 found the Evaluation Layer (`ARCHITECTURE-MAP.md`
§21-22 — benchmark execution, detector comparison, transformation
comparison, robustness experiments, regression analysis, statistical
analysis, report generation, and the Experimental Matrix's ten
dimensions) unformalized by any current or candidate document, and
deliberately did not add it as a new §58 candidate, reasoning that doing
so unilaterally would itself be an unrequested scope decision. Per the
owner's explicit confirmation, this decision adds it as a new candidate
and drafts it: `docs/04-architecture/EVALUATION-ARCHITECTURE.md` now
exists, the tenth sub-document in `docs/04-architecture/`.

The document formalizes §21-22 as the mechanism that combines individual
analysis/validation/external-integration measurements (already governed
by `ANALYSIS-ARCHITECTURE.md`, `VALIDATION-ARCHITECTURE.md`, and
`EXTERNAL-INTEGRATION-ARCHITECTURE.md`) into comparative experiment
results, while carefully distinguishing itself from four adjacent
mechanisms already formalized, to avoid duplicating any of them:

- it is not the Analysis Layer (a single measurement is its raw input,
  not its subject);
- it is not `VALIDATION-ARCHITECTURE.md` §12's Regression Validation
  (which asks whether a changed capability still passes previously-
  passing outcomes; this document's regression analysis asks whether
  *measured performance* has changed, independent of pass/fail);
- it is not the Reporting Layer (it produces results;
  `REPORTING-ARCHITECTURE.md` defines how they are presented);
- it does not redefine `CAPABILITY-ARCHITECTURE.md` §6's `DEGRADED`
  determination, only supplies the evidence such a determination would
  be grounded in.

### Rationale

The owner's "facciamole" ("let's do them") response, given after this
session presented the Evaluation Layer alongside three other open items
each requiring a distinct decision, is treated here as authorizing this
specific item's own explicit sub-choice ("sì, aggiungilo e scrivilo ora")
rather than as blanket authorization to invent scope for items that
genuinely have no textual grounding (contrast `PLUGIN-ARCHITECTURE.md`,
where the owner's answer was "not sure, let's talk" — correctly left
undecided rather than guessed at). Unlike `PLUGIN-ARCHITECTURE.md`, the
Evaluation Layer already has extensive corpus grounding
(`ARCHITECTURE-MAP.md` §21-22 itself, plus `ANALYSIS-ARCHITECTURE.md`
§8's explicit forward reference to "`ARCHITECTURE-MAP.md` §21's
Evaluation Layer treatment," `CAPABILITY-ARCHITECTURE.md` §7's regression-
test requirement, and `CORE-ARCHITECTURE.md` §4's explicit "not yet
formalized" flag) — drafting it does not require inventing content, only
organizing what the corpus already requires, consistent with how every
other Tranche 4 document was justified.

### Alternatives Considered

Adding it as a candidate but deferring the actual drafting (offered as an
option in the question put to the owner; not chosen — the owner elected
to draft it in the same step); continuing to treat it as only a recorded
gap without ever promoting it to a candidate (rejected — the owner's
explicit "facciamole" and specific selection supersede DEC-026's earlier
self-imposed restraint, which was itself conditional on not having asked
the owner yet).

### Consequences

`docs/04-architecture/` now has ten sub-documents.
`ARCHITECTURE-MAP.md` §58's candidate list and `CORE-ARCHITECTURE.md`
§4/§10 are updated to reflect the Evaluation Layer as formalized rather
than open. `PLUGIN-ARCHITECTURE.md` remains the only genuinely open
architectural scoping question from the original Tranche 4 list, still
awaiting the owner's own input on what "plugin" should mean, if anything.

### Affected Areas

`docs/04-architecture/EVALUATION-ARCHITECTURE.md` (new),
`docs/04-architecture/ARCHITECTURE-MAP.md` (§58),
`docs/04-architecture/CORE-ARCHITECTURE.md` (§4, §10).

### Reversal Conditions

None anticipated absent a future finding that this document's boundary
with `VALIDATION-ARCHITECTURE.md` §12 or `REPORTING-ARCHITECTURE.md`
proves unworkable in practice, at which point it should be revisited
rather than patched silently.

### Related Research

None — this decision concerns an architecture-documentation mechanism,
not scientific content.

### Related Questions

None new.

---

## DEC-033 — Post-Batch Consolidation Pass: `ARCHITECTURE-MAP.md` §62 Changelog Gap, and Verification That `LANGUAGE-ARCHITECTURE.md` §4 Is Not a New DEC-029-Class Contradiction

### Date

2026-09-14

### Status

ACCEPTED

### Decision

Following the same precedent `DEC-027` set (a mechanical consolidation
pass after a batch of substantive decisions), a follow-up audit was run
after the `DEC-029`–`DEC-032` batch was committed (`8cadb61`). The audit
checked, corpus-wide: stale "Evaluation Layer not yet formalized"
language; stale "nine sub-documents" counts; stale citations to
`VALIDATION-ARCHITECTURE.md`'s pre-`DEC-031` §14/§15 numbering; any other
occurrence of `RESEARCH_ONLY`/`NOT_SUPPORTED` phrased as if it were a
member of `CAPABILITY-ARCHITECTURE.md` §6's enum, beyond
`ANALYSIS-ARCHITECTURE.md` §5 (`DEC-029`); any other language-specific
use of `DISCOVERED` beyond `ANALYSIS-ARCHITECTURE.md` §4 (`DEC-029`); and
general cross-reference/TODO health. Two items surfaced:

1. **A genuine mechanical gap, fixed directly.**
   `ARCHITECTURE-MAP.md` §62 ("Current Architectural State") is a running,
   dated changelog. Its `DEC-026`-dated entry states the Evaluation Layer
   "remains unformalized by any current or candidate document," and no
   later §62 entry ever retracted that statement — unlike §58's own
   candidate list, which `DEC-032` correctly updated. A reader following
   §62 alone (as several other documents, e.g. `START-HERE.md`, direct
   readers to do) would not learn the Evaluation Layer was formalized.
   Fixed mechanically by appending a `DEC-032`-dated entry to §62 in the
   same style as every prior entry in that section, cross-referencing §58
   and `DEC-032`. No content, scope, or requirement changed.

2. **A candidate finding, investigated and confirmed to be a false
   positive — recorded here so it is not re-raised by a future pass.**
   `LANGUAGE-ARCHITECTURE.md` §4 derives `supported_operations` by
   including any capability record whose per-language state is "at any
   state above `NOT_SUPPORTED`." On its face this resembles the phrasing
   `DEC-029` flagged as a problem in `ANALYSIS-ARCHITECTURE.md` §5 ("at
   any state above `DISCOVERED`"). Checked directly against `DEC-030`'s
   own text rather than assumed: `DEC-030`'s Consequences section already
   explicitly names `LANGUAGE-ARCHITECTURE.md`'s existing per-language-map
   usage of `RESEARCH_ONLY`/`NOT_SUPPORTED` and states it "remains correct
   under this resolution and needs no further correction." The two
   phrasings are not equivalent: `ANALYSIS-ARCHITECTURE.md` §5 places
   `RESEARCH_ONLY` *above* `DISCOVERED`, contradicting `DEC-030`'s stated
   precedence (the pre-enum vocabulary comes *before* `DISCOVERED`, not
   after it) — which is why `DEC-029` recorded it as a genuine
   contradiction. `LANGUAGE-ARCHITECTURE.md` §4 instead treats
   `NOT_SUPPORTED` as the floor and everything else — `RESEARCH_ONLY` and
   the full §6 enum alike — as "above" it, which is consistent with, not
   contradictory to, `DEC-030`'s resolution. No gap; no edit made.

### Rationale

`NO-INVENTION-RULES.md` and this project's standing practice require an
audit's findings to be recorded, including a candidate finding that
verification clears — recording the clearance here, with the reasoning
that distinguishes it from `DEC-029`'s genuine case, prevents a future
pass from re-flagging the same surface-level phrasing and re-spending
research effort on an already-settled question. The §62 fix itself
follows `DEC-027`'s own precedent for mechanical, no-content-change
corrections applied directly rather than routed through an
`AskUserQuestion` cycle.

### Alternatives Considered

Leaving §62 unfixed on the reasoning that `DEC-032` and §58 already
document the change elsewhere (rejected — §62 is maintained specifically
as the authoritative running narrative of architectural state, and other
documents point readers to it); recording the `LANGUAGE-ARCHITECTURE.md`
§4 phrasing as a new open gap alongside `DEC-029` without first checking
`DEC-030`'s own text (rejected — this would have misstated an already-
settled question as open, the same class of error `DEC-028` corrected
for a citation instead of a status).

### Consequences

`ARCHITECTURE-MAP.md` §62 now accurately reflects the ten-document state
of `docs/04-architecture/` through `DEC-032`. `LANGUAGE-ARCHITECTURE.md`
§4 needs no correction and should not be re-flagged absent new evidence.
`DEC-029` remains the sole open item from this lineage.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§62).

### Reversal Conditions

The `LANGUAGE-ARCHITECTURE.md` §4 clearance should be revisited only if
`DEC-030` itself is reopened or reinterpreted.

### Related Research

None — this is an internal documentation-consistency question, not a
scientific one.

### Related Questions

None new — `DEC-029` remains the one directly related open item.

---

## DEC-034 — Resolve `PLUGIN-ARCHITECTURE.md` as Not Needed: "Plugin" Scoped as a Generic Extensibility Synonym

### Date

2026-09-14

### Status

ACCEPTED

### Decision

`PLUGIN-ARCHITECTURE.md` was the last of Tranche 4's original six
candidates (`ARCHITECTURE-MAP.md` §64.6) left genuinely open, for a
reason distinct from every other candidate: it had no corpus text to
reason from at all, not an overlap or duplication question resolvable by
evidence alone. Resolving it required the owner's own scoping input on
whether, and what, "plugin" should mean for this project — which this
decision now records.

Presented with three grounded readings distilled from the corpus's own
two "plugin" mentions — (a) a generic extensibility synonym, per
`P00-project-governance.md` §14's Additive-by-Default Principle, which
lists "component, adapter, plugin or registry entry" side by side; (b) a
distinct, heavier concept — dynamic loading of untrusted third-party
code — per `SECURITY-MAP.md` §51-52's "untrusted plugin execution" and
"Plugin Security" (trust boundaries, declared permissions); or (c) no
plugin system intended at all, the term appearing only incidentally in
both places above — the owner chose **(a): generic extensibility
synonym**.

Under this reading, `PLUGIN-ARCHITECTURE.md` is **resolved as not needed
as a separate document**. Each of §14's four terms is already formalized
elsewhere in the corpus except "plugin" itself, which under this reading
names no mechanism beyond them: "adapter" is
`EXTERNAL-INTEGRATION-ARCHITECTURE.md` §3's Adapter Isolation Principle
(external providers isolated behind an adapter boundary the rest of the
system depends on exclusively); "registry entry" is
`CAPABILITY-ARCHITECTURE.md`'s capability registry (lifecycle states,
`R-XXXX` linkage, per-language `languages` maps); "component" is this
corpus's own generic term for its building blocks (analyzers, validators,
detectors, transformations), each already formalized in its own
sub-document. §14's sentence lists four near-synonymous ways to extend
the system without touching unrelated core functionality; under the
owner's chosen reading, "plugin" is not a fifth, distinct mechanism.

This decision does **not** resolve or extend to `SECURITY-MAP.md`
§51-52's separate "untrusted plugin execution" concept — that reading was
offered and not chosen. `SECURITY-MAP.md` §51-52 is unaffected and
remains available should the project later actually plan dynamic or
untrusted code loading; no new architecture document is created for that
scenario by this decision, since no corpus text currently describes such
a mechanism as planned.

### Rationale

This mirrors `DEC-026`'s resolution of `PIPELINE-ARCHITECTURE.md`: a
candidate closed not by drafting new content but by confirming, once the
missing scoping input existed, that its plausible scope is already
covered by already-formalized documents — avoiding both duplication risk
(`ARCHITECTURE-MAP.md` §57 and `LANGUAGE-ARCHITECTURE.md` §5's drift
warning: two places recording the same mechanism can silently disagree)
and invention (`NO-INVENTION-RULES.md`: drafting a document for a
concept the corpus never defined). Presenting three corpus-grounded
readings rather than inventing one, and letting the owner choose, follows
this project's standing practice (the same pattern used for `DEC-030` and
`DEC-031`'s AskUserQuestion cycles) for a genuine content decision no
amount of further evidence-mining could settle unilaterally.

### Alternatives Considered

Reading (b), "untrusted code execution" (would have made
`PLUGIN-ARCHITECTURE.md` a genuinely new document formalizing dynamic
loading/sandboxing per `SECURITY-MAP.md` §51-52; offered, not chosen).
Reading (c), "no plugin system at all" (would have retired the candidate
for lack of intent rather than for being already-covered; offered, not
chosen — though the practical documentation outcome, no new document, is
the same as (a)'s). Drafting `PLUGIN-ARCHITECTURE.md` anyway under
reading (a), restating "component/adapter/registry entry" content already
covered elsewhere (rejected — would duplicate
`CAPABILITY-ARCHITECTURE.md`'s registry and
`EXTERNAL-INTEGRATION-ARCHITECTURE.md`'s adapter boundary, risking drift,
the exact reasoning `DEC-026` applied to `PIPELINE-ARCHITECTURE.md`).

### Consequences

`PLUGIN-ARCHITECTURE.md` is resolved as not needed as a separate
document, closing the last of Tranche 4's original six candidates — all
six now resolved: four drafted (`CORE-`, `EXTERNAL-INTEGRATION-`,
`REPORTING-`, `CONFIGURATION-ARCHITECTURE.md`), two resolved as not
needed (`PIPELINE-`, `PLUGIN-ARCHITECTURE.md`). `docs/04-architecture/`
remains at ten sub-documents. `SECURITY-MAP.md` §51-52's narrower
"untrusted plugin execution" concept is unaffected and remains available
for a future, actually-planned dynamic-loading mechanism.

### Affected Areas

`docs/04-architecture/ARCHITECTURE-MAP.md` (§58 candidate list, new
§64.9, §62 changelog), `docs/00-project/START-HERE.md`.

### Reversal Conditions

If the project later actually plans dynamic or untrusted plugin loading
(not merely an example in a principle statement), this decision should be
revisited — it resolved only the generic-extensibility reading, not the
security/trust-boundary one `SECURITY-MAP.md` §51-52 separately
describes.

### Related Research

None — this is a documentation-scoping decision, not a scientific one.

### Related Questions

None new — this closes the last item from `ARCHITECTURE-MAP.md` §64.6's
original Tranche 4 candidate list.

---

## DEC-035 — Resolve DEC-029: Loosen `CAPABILITY-ARCHITECTURE.md` §6's `DISCOVERED` Precondition to Accept a Planned Experiment

### Date

2026-09-15

### Status

ACCEPTED

### Decision

`DEC-029` recorded, without resolving, a confirmed contradiction:
`CAPABILITY-ARCHITECTURE.md` §6 defines `DISCOVERED` as requiring an
existing `R-XXXX` research-registry entry, but `ANALYSIS-ARCHITECTURE.md`
§4 proposes `DISCOVERED` status for a language with no existing evidence
at all, grounded only in a planned, not-yet-conducted project-internal
experiment. `DEC-029` explicitly left two readings open as the owner's
call: loosen §6 to match §4's usage, or tighten §4 to match §6's literal
precondition.

Per the owner's explicit choice, presented as two corpus-grounded
readings: **`CAPABILITY-ARCHITECTURE.md` §6's `DISCOVERED` precondition is
loosened.** A candidate may now be `DISCOVERED` either because an
`R-XXXX` entry already exists in the research layer, or because a
planned, project-internal experiment (not yet conducted) has been
proposed for it. `ANALYSIS-ARCHITECTURE.md` §4's existing use of
`DISCOVERED` is confirmed correct under this resolution and requires no
correction. `CAPABILITY-ARCHITECTURE.md` §6 (the `DISCOVERED` definition)
and §10 (the cross-reference that previously described `DEC-029` as
unresolved) are both edited accordingly.

### Rationale

`DEC-029` explicitly identified this as a genuine policy choice neither
reading could be inferred correctly without inventing the owner's intent
(`NO-INVENTION-RULES.md`) — consistent with this project's established
practice (`DEC-030`, `DEC-031`, `DEC-034`) of presenting corpus-grounded
alternatives and recording the owner's explicit choice rather than
picking one silently.

### Alternatives Considered

The opposite resolution — tightening `ANALYSIS-ARCHITECTURE.md` §4 to
require an actual `R-XXXX` entry before `DISCOVERED`, correcting §4
rather than §6 (offered to the owner, not chosen). Leaving `DEC-029` open
pending further research (not a live option here — the corpus itself
does not resolve this; it is a pure policy choice, not an evidentiary gap
further research could close, as `DEC-029` itself already established).

### Consequences

`CAPABILITY-ARCHITECTURE.md` §6's `DISCOVERED` definition now explicitly
accepts either an existing `R-XXXX` entry or a planned, project-internal
experiment. §10's cross-reference to `DEC-029` is updated to record this
resolution. No other document required correction —
`ANALYSIS-ARCHITECTURE.md` §4/§5 were already consistent with the chosen
reading and needed no edit. This closes the last open content-decision
gap this project's `DEC-027` consolidation pass and its aftermath
(`DEC-028` through `DEC-034`) surfaced.

### Affected Areas

`docs/04-architecture/CAPABILITY-ARCHITECTURE.md` (§6, §10).

### Reversal Conditions

If, once actual research activity begins, "planned but not yet conducted"
proves too permissive in practice (e.g. capabilities accumulate
`DISCOVERED` status for experiments that are repeatedly deferred or never
actually run), this decision should be revisited — for example by adding
an expiry or a required review interval for experiment-only `DISCOVERED`
entries — rather than silently tightened back.

### Related Research

None — this is a documentation/policy decision, not a scientific one.

### Related Questions

None new — this closes `DEC-029`.

---

## DEC-036 — Exit Structural-Definition Phase for 05-Validation: Establish Tranche Plan and Draft STATISTICAL-VALIDATION-METHODOLOGY.md

### Date

2026-10-01

### Status

ACCEPTED

### Decision

Following the owner's instruction to advance beyond the definition phase and the successful macro-tranche precedent established in `docs/04-architecture/ARCHITECTURE-MAP.md` §58/§64, `docs/05-validation/` formally exits its single-MAP structural-definition phase.

1. **Validation Architecture Tranche Roadmap:** `docs/05-validation/VALIDATION-MAP.md` §76 defines four candidate sub-documents:
   - `STATISTICAL-VALIDATION-METHODOLOGY.md` (Tranche 1);
   - `FIDELITY-VALIDATION-PROTOCOL.md` (Tranche 2);
   - `DETECTOR-VALIDATION-PROTOCOL.md` (Tranche 3);
   - `VALIDATION-GATES.md` (Tranche 4).
2. **Execution of Tranche 1:** `docs/05-validation/STATISTICAL-VALIDATION-METHODOLOGY.md` is drafted and made active. It formalizes:
   - The primary metric convention: TPR@1%FPR and TPR@0.1%FPR, rejecting unconstrained accuracy and headline AUROC;
   - Prevalence / base-rate sensitivity analysis (R-0086);
   - Rules against pseudoreplication and definition of independent experimental units (R07 §71-74);
   - Paired evaluation architecture for transformations (S05 / VALIDATION-MAP §29);
   - Confounder controls, specifically non-native writer bias (R-0022 / REQ-AID-004) and text length stratification;
   - 95% bootstrap confidence intervals and expected calibration error (ECE);
   - The Minimum Experiment Record schema satisfying `EVALUATION-ARCHITECTURE.md` §7.

### Rationale

`04-architecture` is fully drafted across ten sub-documents, leaving `05-validation` through `10-certification` as the principal remaining definition-phase gap identified in `START-HERE.md` §6. `R07` (Evaluation and Statistical Methodology) and `S02` (`REQ-STAT-*`) provide all necessary research and normative requirements to formalize statistical rigor without inventing application-specific models or algorithms.

### Consequences

`docs/05-validation/` is no longer a single-MAP area. `STATISTICAL-VALIDATION-METHODOLOGY.md` governs all subsequent benchmark evaluations and experimental validation passes.

### Affected Areas

`docs/05-validation/VALIDATION-MAP.md` (§76, §77), `docs/05-validation/STATISTICAL-VALIDATION-METHODOLOGY.md`, `docs/00-project/START-HERE.md`.

### Related Research

`R-0022`, `R-0027`, `R-0086`, `R-0087`, `R-0090`, `R-0093`, `R-0094`, `R-0098`.

### Related Decisions

`DEC-001`, `DEC-002`, `DEC-011`, `DEC-014`, `DEC-032`.

---

## DEC-037 — Execute Tranche 2 of the 05-Validation Roadmap: Draft FIDELITY-VALIDATION-PROTOCOL.md

### Date

2026-10-06

### Status

ACCEPTED

### Decision

Following the owner's instruction to proceed with "the next one" after the Tranche
roadmap established by `DEC-036` became visible, `docs/05-validation/FIDELITY-VALIDATION-PROTOCOL.md`
is drafted and made active as Tranche 2 of `VALIDATION-MAP.md` §76.

The document formalizes §12–21 (Input/Output Integrity, Semantic Preservation,
Semantic Acceptance, Factual Preservation, Numerical Integrity, Entity Integrity,
Structural Integrity, Linguistic Quality, Minimality, Transformation Budget)
across nine numbered sections:

1. Purpose & Scope, governed by `FID-100` (Final Fidelity Principle);
2. Input/Output Integrity (`TRN-001`/`TRN-002`/`FID-024`/`TRN-015`);
3. Semantic Preservation Measurement — requires ≥2 methodologically-distinct
   metrics per `FID-037` (R06 §58.2) and separately-reported Semantic Acceptance
   dimensions per `FID-006`/`FID-007`/`FID-002`/`FID-047`;
4. Factual Preservation, split per `DEC-015` into a Structured Tier
   (deterministic, `FID-003`/`FID-008`/`FID-009`/`FID-012`, not blocked by
   `KB-013`) and a Claim Tier (`FID-002`, English-only via MiniCheck `R-0109`,
   all other languages capped per `FID-043` Missing Evidence reporting — no
   non-English tool or threshold is invented, consistent with `NO-INVENTION-RULES.md`);
5. Numerical and Entity Integrity (§16–17), with an explicit caveat per
   `FID-090`/`FID-091` that a PASS is deterministic-extraction-under-declared-conditions
   only;
6. Structural Integrity (§18, `FID-016`/`FID-017`/`FID-033`–`FID-035`);
7. Linguistic Quality, titled "An Acknowledged Evidence Gap" — `R06-transformation-preservation-research.md`
   §58 registers zero `R-XXXX` citations for fluency/linguistic-quality measurement
   for this use case; no metric is selected; `not measurable` reporting is required
   per `FID-043`, and the gap is flagged (not unilaterally added) as a
   `KNOWLEDGE-BACKLOG.md` candidate;
8. Minimality and Transformation Budget (§20–21), framing minimality as
   constraint-satisfaction rather than a primary objective (R06 §58.1), requiring
   the minimality/fidelity trade-off be reported as an explicit Pareto curve per
   `FID-040` (R06 §58.5, `R-0075` "The Mark Fades");
9. Governance & Traceability, including Preservation-Before-Optimization ordering
   per `FID-094` and a forward pointer to `VALIDATION-GATES.md` (Tranche 4,
   still Candidate) as the eventual consumer of this document's output for
   transition-criteria decisions.

### Rationale

`VALIDATION-MAP.md` §76 (established 2026-10-01 under `DEC-036`) explicitly names
`FIDELITY-VALIDATION-PROTOCOL.md` as Tranche 2 and scopes it to §12–21. The owner's
"procediamo con la prox" directly authorizes executing this pre-identified next
candidate; it does not authorize inventing new scope beyond what `DEC-036` already
named. All citations (`FID-*`, `TRN-*`, `R-XXXX`) were verified against `S04-fidelity-requirements.md`,
`S05-transformation-requirements.md`, and `R06-transformation-preservation-research.md`
§58 before drafting, per `NO-INVENTION-RULES.md`.

### Alternatives Considered

- **Deferring Tranche 2 to instead address the larger `06-security`–`10-certification`
  structural gap:** rejected because the owner's instruction was a direct,
  unqualified "proceed," and `DEC-036`'s own roadmap makes Tranche 2 the
  explicitly-named next step within the area already being extended — no
  separate scope decision is needed to continue a roadmap the owner's own
  prior session already authorized.
- **Inventing a linguistic-quality metric to avoid leaving §7 incomplete:**
  rejected per `NO-INVENTION-RULES.md` — the research layer (`R06` §58)
  registers no citation for this dimension, so the gap is recorded, not
  silently filled.
- **Replicating `DEC-036`'s shortened decision-record template:** rejected
  in favor of this project's dominant full template (used in ~35 of ~36
  prior decisions), for consistency.

### Consequences

`docs/05-validation/FIDELITY-VALIDATION-PROTOCOL.md` governs all subsequent
fidelity/transformation-preservation validation passes. `VALIDATION-MAP.md`
§76 and §77 are updated to mark Tranche 2 Executed. One evidence gap
(linguistic quality / fluency measurement) remains open and flagged as a
`KNOWLEDGE-BACKLOG.md` candidate, not yet formally added. Tranche 3
(`DETECTOR-VALIDATION-PROTOCOL.md`) and Tranche 4 (`VALIDATION-GATES.md`)
remain open candidates.

### Affected Areas

`docs/05-validation/FIDELITY-VALIDATION-PROTOCOL.md` (new),
`docs/05-validation/VALIDATION-MAP.md` (§76, §77),
`docs/00-project/START-HERE.md`.

### Reversal Conditions

If future empirical work surfaces `R-XXXX` evidence for linguistic-quality
measurement in this use case, §7 of `FIDELITY-VALIDATION-PROTOCOL.md` should
be revised to select a metric rather than continuing to report `not measurable`.

### Related Research

`R-0024`, `R-0074`–`R-0085`, `R-0109` (cited via `R06` §58 and `DEC-015`).

### Related Questions

None new.

---

## DEC-038 — Execute Tranche 3 of the 05-Validation Roadmap: Draft DETECTOR-VALIDATION-PROTOCOL.md

### Date

2026-10-06

### Status

ACCEPTED

### Decision

Following the owner's instruction "vai con 3 e con 4" (go with 3 and 4), `docs/05-validation/DETECTOR-VALIDATION-PROTOCOL.md`
is drafted and made active as Tranche 3 of `VALIDATION-MAP.md` §76, formalizing
§22–27 (Watermark Measurement, Watermark Families, Detector Registry, Detector
Independence, Cloud Detector Validation, Detector Drift), §36 (Evaluation Against
AI Detectors), and §48–50 (Robustness Testing, Distribution Shift, Longitudinal
Validation) across ten numbered sections, grounded in `R02-watermark-research.md`
§37, `R03-watermark-detection-research.md` §43, `R04-ai-generated-text-detection-research.md`
§39, and `R08-benchmark-dataset-research.md` §69.

The document records eight named evidence gaps instead of inventing methodology to
close them: (1) detector-registry-as-practice has no dedicated `R-XXXX` citation;
(2) quantitative/pairwise detector independence is explicitly stated by `R03` §43.5
as "not performed in this pass"; (3) cloud/external detector drift has no dedicated
measurement study, only attack-surface evidence; (4) cross-language distribution
shift is confirmed thin for 9 of the project's 13 target languages (`R04` §39.4);
(5) longitudinal/temporal detector decay has no dedicated study, only mechanistic
grounding (`R-0028`); (6) `M4GT-Bench`, named alongside RAID in `VALIDATION-MAP.md`
§76's original Tranche-3 brief, has no independent `R-XXXX` citation of its own —
only M4's (`R-0019`) successor-lineage status; (7) train/test separation for
detector benchmarks specifically has no populated citation in `R08` §69; (8)
watermark translation-evasion evidence (CWRA/X-SIR, "Uncovering the Hidden Threat,"
ESPERANTO, SynthID robustness) is held only in `KNOWLEDGE-BACKLOG.md` KB-011
(status TRIAGED) and has not yet been propagated into `R02`/`R03`'s own Literature
Findings — this document reports that status accurately rather than citing KB-011's
content as if it were already native R02/R03 evidence.

### Rationale

`VALIDATION-MAP.md` §76 (established 2026-10-01 under `DEC-036`) explicitly names
`DETECTOR-VALIDATION-PROTOCOL.md` as Tranche 3 and scopes it to §22–27, §36, §48–50.
The owner's explicit "vai con 3" authorizes executing this pre-identified candidate;
it does not authorize inventing new scope. Every citation was verified against the
actual R02/R03/R04/R08 Literature Findings sections and `S02-scientific-requirements.md`
before drafting, per `NO-INVENTION-RULES.md`.

### Alternatives Considered

- **Treating KB-011's translation-evasion findings (R-0065/R-0066/R-0068/R-0069) as
  equivalent to native R02/R03 citations**, since `VALIDATION-MAP.md` §76's own
  original text names them this way: rejected — KB-011 itself states its required
  propagation into R02/R03 "remains not yet performed," so this document reports
  the evidence's actual current location and status rather than overstating it.
- **Inventing an M4GT-Bench-specific research citation** to match RAID's citation
  standard: rejected per `NO-INVENTION-RULES.md` — no such citation exists in the
  corpus; M4GT-Bench's lineage from M4 (`R-0019`) is reported instead.
- **Silently performing the quantitative detector-independence analysis `R03` §43.5
  flags as not performed**, to present a cleaner independence story: rejected — the
  research layer itself flags this as open; this document inherits that status.

### Consequences

`docs/05-validation/DETECTOR-VALIDATION-PROTOCOL.md` governs all subsequent
watermark/detector measurement, independence, drift, robustness, and benchmark
evaluation. `VALIDATION-MAP.md` §76 and §77 are updated to mark Tranche 3 Executed.
Eight evidence gaps remain open, flagged as `KNOWLEDGE-BACKLOG.md` candidates, not
yet formally added. Tranche 4 (`VALIDATION-GATES.md`) is executed alongside this
decision under `DEC-039`.

### Affected Areas

`docs/05-validation/DETECTOR-VALIDATION-PROTOCOL.md` (new),
`docs/05-validation/VALIDATION-MAP.md` (§76, §77),
`docs/00-project/START-HERE.md`.

### Reversal Conditions

If future research work closes any of the eight named gaps (e.g. a dedicated
pairwise detector-independence study, or KB-011's required R02/R03 propagation
being performed), the relevant section of this document should be revised to cite
the new evidence rather than continuing to report the gap as open.

### Related Research

`R-0001`, `R-0013`–`R-0015`, `R-0020`, `R-0022`–`R-0024`, `R-0027`–`R-0029`,
`R-0032`–`R-0036`, `R-0038`–`R-0042`, `R-0044`, `R-0049`.

### Related Questions

None new.

---

## DEC-039 — Execute Tranche 4 of the 05-Validation Roadmap: Draft VALIDATION-GATES.md

### Date

2026-10-06

### Status

ACCEPTED

### Decision

Following the owner's instruction "vai con 3 e con 4" (go with 3 and 4),
`docs/05-validation/VALIDATION-GATES.md` is drafted and made active as Tranche 4
of `VALIDATION-MAP.md` §76, formalizing §44–46 (Acceptance Thresholds, Threshold
Versioning, Confidence), §55–59 (Capability Validation Gate, Release Validation,
Release Status, Certification Boundary, Evidence Package), and §73 (Validation
Quality Gate), across nine numbered sections.

This document's scope sits directly on a lifecycle/status-vocabulary contradiction
the project had already found, via `CLAUDE-CONSOLIDATION-REPORT.md`'s SECOND PASS
§5S/§13S, and explicitly deferred via `DEC-012`: `VALIDATION-MAP.md` §57's
vocabulary (`NOT_EVALUATED, EXPERIMENTAL, CONDITIONALLY_VALIDATED, VALIDATED,
DEGRADED, DEPRECATED, RETIRED`) versus `CERTIFICATION-MAP.md` §3's
(`UNTESTED, EXPERIMENTAL, VALIDATED, CERTIFIED, DEPRECATED, RETIRED`). §5S also
records a related lifecycle-state mismatch (`SPECIFICATION-MAP.md` §5 vs.
`S02-scientific-requirements.md` §24) and a network-mode mismatch
(`SECURITY-MAP.md` §14 vs. `OPERATIONS-MAP.md` §136), and notes the audit counted
"8–10 non-identical capability-lifecycle enumerations scattered across the corpus"
without itemizing them. This document identifies `CAPABILITY-ARCHITECTURE.md` §6
(`DISCOVERED, EXPERIMENTAL, VALIDATED, ACTIVE, DEGRADED, DEPRECATED, RETIRED`) as
one specific instance within that uncounted set — not previously named alongside
the three vocabulary pairs §5S does itemize. Per `NO-INVENTION-RULES.md`'s
Ambiguous Information protocol, this document does **not** perform the
reconciliation — it writes its own text in `VALIDATION-MAP.md`'s vocabulary (since
that is this document's Parent) while stating explicitly that this is a choice of
which document's vocabulary to write in, not a determination that it is
authoritative over the others. DEC-012's own stated trigger for revisiting the
reconciliation — "until 04-architecture through 10-certification leave
structural-definition phase" — is not yet met (06-security through 10-certification
remain single-MAP-document), so this document continues that deferral rather than
treating 05-validation's own completion as sufficient grounds to force it.

**Correction to an earlier drafting error, recorded here per this project's own
"verify fourth" discipline (`CLAUDE-CONSOLIDATION-REPORT.md` §14S.6):** an initial
draft of this document and decision stated that `CLAUDE-CONSOLIDATION-REPORT.md`'s
"SECOND PASS, §5S/§13S" could not be located in the repository, based on a research
subagent's read of an incomplete file snapshot that happened not to include
`docs/99-backlog/CLAUDE-CONSOLIDATION-REPORT.md`. Direct verification against the
live repository found the file, and its SECOND PASS section, present and exactly as
cited. That incorrect "documentation-integrity finding" has been removed from both
this decision and `VALIDATION-GATES.md` §2 before either was finalized against the
owner's repository — no incorrect claim was committed to the project's history.

### Rationale

`VALIDATION-MAP.md` §76 (established 2026-10-01 under `DEC-036`) explicitly names
`VALIDATION-GATES.md` as Tranche 4 and scopes it to §44–46, §55–59, §73. The
owner's explicit "vai con 4" authorizes executing this pre-identified candidate.
`DEC-029` (records a related contradiction without resolving it) and `DEC-030`
(resolves a narrower, adjacent question while explicitly declining to resolve the
broader one) are the project's own established precedent for how to proceed when
a new document's scope sits on top of a deliberately-deferred contradiction — this
decision follows that same precedent rather than inventing a resolution or silently
picking a vocabulary as authoritative.

### Alternatives Considered

- **Picking one of the vocabularies as authoritative** to make this document's own
  text cleaner: rejected — this is precisely the content decision `DEC-012` already
  deferred pending 04–10 leaving structural-definition phase, and
  `NO-INVENTION-RULES.md` requires preserving, not silently resolving,
  ambiguous/contradictory information.
- **Treating 05-validation's own exit from structural-definition phase (this
  Tranche roadmap's completion) as grounds to force the reconciliation now:**
  rejected — `DEC-012`'s trigger condition names all of 04-architecture through
  10-certification, not any single area, and five of those areas remain
  single-MAP-document.
- **Leaving the newly-identified `CAPABILITY-ARCHITECTURE.md` §6 instance
  unmentioned** since §5S does not itemize it by name: rejected — §5S's own text
  acknowledges a larger, uncounted set of lifecycle enumerations exists; naming one
  specific member of that set is recording an existing, already-acknowledged gap
  more precisely, not inventing a new one.

### Consequences

`docs/05-validation/VALIDATION-GATES.md` governs all subsequent capability-gate,
release-validation, and evidence-package decisions for this project. It names
`CAPABILITY-ARCHITECTURE.md` §7's Activation Gate as the concrete mechanism
implementing `VALIDATION-MAP.md` §55's nine-point gate test. `VALIDATION-MAP.md`
§76 and §77 are updated to mark Tranche 4 Executed, closing the four-tranche
roadmap `DEC-036` established. The lifecycle/status vocabulary contradiction
remains deferred per `DEC-012`, now with `CAPABILITY-ARCHITECTURE.md` §6 named as
one additional, specific instance of the uncounted set §5S already flagged.
`06-security` through `10-certification` remain the project's largest outstanding
structural gap, and are also DEC-012's own stated precondition for revisiting the
reconciliation.

### Affected Areas

`docs/05-validation/VALIDATION-GATES.md` (new),
`docs/05-validation/VALIDATION-MAP.md` (§76, §77),
`docs/00-project/START-HERE.md`.

### Reversal Conditions

Per `DEC-012`, once `06-security` through `10-certification` also leave
structural-definition phase, the owner should make the HUMAN DECISION REQUIRED
call on which lifecycle/status vocabulary (now at least four partially-overlapping
candidates) is authoritative, or how they are to be reconciled; this document
should then be revised to reflect that decision rather than continuing to write in
`VALIDATION-MAP.md`'s vocabulary by default.

### Related Research

None directly — this is a governance/methodology decision built on
`R07-evaluation-statistical-methodology.md` §80's statistical-threshold findings
(`R-0086`, `R-0093`–`R-0097`), not new primary research.

### Related Questions

None new — the vocabulary reconciliation remains deferred per `DEC-012`.

---

## DEC-040 — Propose Exit from Structural-Definition Phase for 08-Development: Five-Tranche Roadmap

### Date

2026-11-09

### Status

ACCEPTED

### Decision

The owner explicitly approved the boundaries below on 2026-11-09, as `DEVELOPMENT-MAP.md` §197 requires. No tranche is executed by this entry.

1. `docs/08-development/` would exit its single-MAP phase through five sub-documents, defined in `DEVELOPMENT-MAP.md` §202 using the fields required by §196:
   - `AGENT-WORK-MODEL.md` (Tranche 1): §2–24, §115–125, §170–173, §188–201;
   - `TEST-AND-VERIFICATION-POLICY.md` (Tranche 2): §46–66, §159–169, §187;
   - `ENGINEERING-STANDARDS.md` (Tranche 3): §67–82, §104–109, §126–132;
   - `CAPABILITY-EVOLUTION-POLICY.md` (Tranche 4): §25–35, §83–103;
   - `DOCUMENTATION-AND-MAINTENANCE-POLICY.md` (Tranche 5): §36–45, §110–114, §133–158, §174–186;
2. Every section §2–§201 is assigned to exactly one tranche. `DEVELOPMENT-MAP.md` stays the entry point and is not rewritten.
3. Each tranche, when executed, is its own `DECISION-LOG.md` entry and is logged in §203.

### Rationale

`08-development` is the area most directly tied to writing code, and the project roadmap of 2026-10-06 ranks it first among the five remaining single-MAP areas (a cost/benefit judgment, not a project rule). The map currently contains zero `R-XXXX`, `FID-`, `TRN-` or `REQ-` citations (verified by direct search, 2026-11-09), so traceability is the main substantive gap each tranche must address. The grouping is a thematic judgment by the drafting agent; it is not derived from an existing source.

### Alternatives Considered

- Executing Tranche 1 in the same decision, as `DEC-036` did: rejected here because §197 requires approval of the boundary first.
- Keeping one document per block of the map's numbering: rejected because related topics are scattered (for example verification in §46–66 and §159–169).
- Starting from `06-security`: the roadmap places it second; available if the owner prefers.

### Consequences

If accepted, `08-development` leaves the single-MAP phase on execution of Tranche 1. Until then nothing normative changes. Known contradictions listed in §202 are carried forward as recorded items, not resolved.

### Affected Areas

`docs/08-development/DEVELOPMENT-MAP.md` (§202, §203), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection or redefinition of the boundaries; discovery during execution that a tranche cannot meet §198 within its boundary (handled per §199).

### Related Research

None cited yet; evidence mapping is part of each tranche.

### Related Questions

None new. Lifecycle vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-012`, `DEC-036`.


---

## DEC-041 — Execute Tranche 1 of the 08-Development Roadmap: Draft AGENT-WORK-MODEL.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-040` boundaries and instruction to proceed (2026-11-09), `docs/08-development/AGENT-WORK-MODEL.md` is drafted and made active as Tranche 1 of `DEVELOPMENT-MAP.md` §202, formalizing §2–24, §115–125, §170–173 and §188–201. `docs/08-development/` leaves its single-MAP phase.

The document adds no requirement or numeric value beyond its sources. It records eight contradictions or vocabulary mismatches (AWM-C1 to AWM-C8) and six gaps (AWM-G1 to AWM-G6). Pending reconciliation, approval and stop lists stay separate per `DEC-012` and are read cumulatively, an inference labelled as such in the document.

**New findings recorded, not resolved:** `P00-project-governance.md` §3 and §5 are two further human-authority lists, not counted by `CLAUDE-CONSOLIDATION-REPORT.md` SECOND PASS §4S, which counts four. The change scales `LOW–CRITICAL` and `C0–C4` have no mapping.

**Corrections to `DEC-040` and its §202 text, recorded per the project's "verify fourth" discipline:**

1. §202 Tranche 5 described `KB-004` and `KB-005` as TRIAGED, relying on the roadmap of 2026-10-06. Direct verification shows both INCORPORATED (`KNOWLEDGE-BACKLOG.md`, notes of 2026-10-01). §202 is corrected.
2. §202 defined tranches with the fields of `DEVELOPMENT-MAP.md` §196 only. `P00-project-governance.md` §10 also requires authorized changes, Definition of Done, resource budget and stop conditions. §202 now states how these apply to every tranche.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-040`. Tranche 1 comes first because the later tranches are executed under the rules it formalizes.

### Alternatives Considered

- Merging the six human-authority lists into one: rejected; `DEC-012` keeps them separate and only cross-referenced.
- Proposing a mapping between the two change scales: rejected; no source supports one and it would be invented.
- Editing `P00-project-governance.md` or `SECURITY-MAP.md` to add cross-references: not done; both are outside this tranche's boundary (`DEVELOPMENT-MAP.md` §199).

### Consequences

Later tranches use the document's tranche fields. Gaps AWM-G1, G2, G4 and G6 need owner decisions before implementation begins, not before Tranches 2–5.

### Affected Areas

`docs/08-development/AGENT-WORK-MODEL.md`, `docs/08-development/DEVELOPMENT-MAP.md` (§202, §203), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` that changes the lists it reads cumulatively.

### Related Research

None applicable. No research finding on AI-assisted development was located in `RESEARCH-REGISTRY.md`.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-001`, `DEC-004`, `DEC-005`, `DEC-006`, `DEC-010`, `DEC-012`, `DEC-036`, `DEC-040`.


---

## DEC-042 — Execute Tranche 2 of the 08-Development Roadmap: Draft TEST-AND-VERIFICATION-POLICY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-040` boundaries and instruction to proceed with all remaining tranches (2026-11-09), `docs/08-development/TEST-AND-VERIFICATION-POLICY.md` is drafted and made active as Tranche 2 of `DEVELOPMENT-MAP.md` §202, formalizing §46–66, §159–169 and §187. It adds no requirement or numeric value beyond its sources and records TVP-C1 to TVP-C3 and TVP-G1 to TVP-G5, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-040`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

Test rules apply from the first implementation batch. Tolerances and blocking checks (TVP-G1, TVP-G2) must be set per capability before they are relied on.

### Affected Areas

`docs/08-development/TEST-AND-VERIFICATION-POLICY.md`, `docs/08-development/DEVELOPMENT-MAP.md` (§202, §203), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

`R-0087`, `R-0088`, `R-0089` (as recorded in `R07` §80.2).

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-005`, `DEC-012`, `DEC-036`–`DEC-039`, `DEC-040`, `DEC-041`.


---

## DEC-043 — Execute Tranche 3 of the 08-Development Roadmap: Draft ENGINEERING-STANDARDS.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-040` boundaries and instruction to proceed with all remaining tranches (2026-11-09), `docs/08-development/ENGINEERING-STANDARDS.md` is drafted and made active as Tranche 3 of `DEVELOPMENT-MAP.md` §202, formalizing §67–82, §104–109 and §126–132. It adds no requirement or numeric value beyond its sources and records ENG-C1 to ENG-C4, risk ENG-R1 and gaps ENG-G1 to ENG-G5, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-040`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

Implementation needs a language and tooling decision (ENG-G1). The two root generator scripts would overwrite newer documents if run and must not be run until the owner decides their disposition (ENG-R1, ENG-G4).

### Affected Areas

`docs/08-development/ENGINEERING-STANDARDS.md`, `docs/08-development/DEVELOPMENT-MAP.md` (§202, §203), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None applicable.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-005`, `DEC-012`, `DEC-040`, `DEC-041`.


---

## DEC-044 — Execute Tranche 4 of the 08-Development Roadmap: Draft CAPABILITY-EVOLUTION-POLICY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-040` boundaries and instruction to proceed with all remaining tranches (2026-11-09), `docs/08-development/CAPABILITY-EVOLUTION-POLICY.md` is drafted and made active as Tranche 4 of `DEVELOPMENT-MAP.md` §202, formalizing §25–35 and §83–103. It adds no requirement or numeric value beyond its sources and records CEP-C1 to CEP-C5 and CEP-G1 to CEP-G4, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-040`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

Capability work must meet both the development rules and the gates of `CAPABILITY-ARCHITECTURE.md`. The lifecycle vocabulary stays unreconciled; this document writes in its Parent's vocabulary without claiming authority for it.

### Affected Areas

`docs/08-development/CAPABILITY-EVOLUTION-POLICY.md`, `docs/08-development/DEVELOPMENT-MAP.md` (§202, §203), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

No new finding. KB-008, KB-010 and `R09` §10.3–10.4 as recorded in `CAPABILITY-ARCHITECTURE.md` §10.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-003`, `DEC-009`, `DEC-012`, `DEC-029`, `DEC-030`, `DEC-035`, `DEC-040`, `DEC-041`.


---

## DEC-045 — Execute Tranche 5 of the 08-Development Roadmap: Draft DOCUMENTATION-AND-MAINTENANCE-POLICY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-040` boundaries and instruction to proceed with all remaining tranches (2026-11-09), `docs/08-development/DOCUMENTATION-AND-MAINTENANCE-POLICY.md` is drafted and made active as Tranche 5 of `DEVELOPMENT-MAP.md` §202, formalizing §36–45, §110–114, §133–158 and §174–186. It adds no requirement or numeric value beyond its sources and records DMP-C1 to DMP-C4 and DMP-G1 to DMP-G5, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-040`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

This closes the five-tranche roadmap of `DEVELOPMENT-MAP.md` §202. `08-development` is complete as a definition-phase exit; no implementation exists. Lifecycle reconciliation stays deferred under `DEC-012` until `06-security`, `07-data`, `09-operations` and `10-certification` also leave the definition phase.

### Affected Areas

`docs/08-development/DOCUMENTATION-AND-MAINTENANCE-POLICY.md`, `docs/08-development/DEVELOPMENT-MAP.md` (§202, §203), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None applicable.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-006`, `DEC-010`, `DEC-012`, `DEC-040`, `DEC-041`.


---

## DEC-046 — Propose Exit from Structural-Definition Phase for 06-Security: Four-Tranche Roadmap

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Asked directly to approve the boundaries below (`DEVELOPMENT-MAP.md` §197, `DEC-004`), the owner answered "vai con quello che ti sembra più sensato" (2026-11-09). The agent treated this as delegated approval of these boundaries and recorded it here so the basis stays visible. No tranche is executed by this entry.

1. `docs/06-security/` would exit its single-MAP phase through four sub-documents, defined in `SECURITY-MAP.md` §92 with the fields of `AGENT-WORK-MODEL.md` §11:
   - `TRUST-AND-DATA-BOUNDARIES.md` (Tranche 1): §2–14, §36–47, §54–56;
   - `AGENT-SECURITY-BOUNDARY.md` (Tranche 2): §15–24, §48–50, §73–78;
   - `SUPPLY-CHAIN-AND-ARTIFACT-SECURITY.md` (Tranche 3): §25–33, §51–53, §57–62;
   - `RESILIENCE-AND-SECURITY-ASSURANCE.md` (Tranche 4): §34–35, §63–72, §79–91;
2. Every section §2–§91 is assigned to exactly one tranche. `SECURITY-MAP.md` stays the entry point and is not rewritten.
3. Each tranche, when executed, is its own `DECISION-LOG.md` entry and is logged in §93.
4. The tranches formalize existing boundaries. They do not change any security boundary; a change would require human approval (`P00-project-governance.md` §3, §5) and is a stop condition.

### Rationale

The owner asked the agent to take the most sensible next step (2026-11-09). `06-security` is ranked next in the project roadmap of 2026-10-06 (a cost/benefit judgment, not a rule), is cross-cutting (`PROJECT-MAP.md` §16), and needs none of the owner decisions pending before implementation. The map contains zero `R-XXXX`, `FID-`, `TRN-` or `REQ-` citations (verified by direct search, 2026-11-09). The grouping is a thematic judgment by the drafting agent.

### Alternatives Considered

- Asking the owner first for the pending pre-implementation decisions (`AGENT-WORK-MODEL.md` §13): not needed yet, since they bind code, not documentation.
- One sub-document per block of the map's numbering: rejected because related topics are scattered (for example agent security in §15–24, §48–50 and §73–78).

### Consequences

If accepted, `06-security` leaves the single-MAP phase on execution of Tranche 1. Until then nothing normative changes.

### Affected Areas

`docs/06-security/SECURITY-MAP.md` (§92, §93), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection or redefinition of the boundaries; a tranche that cannot be completed within its boundary.

### Related Research

None cited yet; evidence mapping is part of each tranche.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-004`, `DEC-012`, `DEC-034`, `DEC-040`, `DEC-041`.


---

## DEC-047 — Execute Tranche 1 of the 06-Security Roadmap: Draft TRUST-AND-DATA-BOUNDARIES.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-046` boundaries and delegated instruction to proceed (2026-11-09), `docs/06-security/TRUST-AND-DATA-BOUNDARIES.md` is drafted and made active as Tranche 1 of `SECURITY-MAP.md` §92, formalizing §2–14, §36–47 and §54–56. It adds no requirement or numeric value beyond its sources and records TDB-C1 to TDB-C4 and TDB-G1 to TDB-G5, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-046`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

`06-security` leaves its single-MAP phase. The document states requirements, not guarantees, since nothing is implemented.

### Affected Areas

`docs/06-security/TRUST-AND-DATA-BOUNDARIES.md`, `docs/06-security/SECURITY-MAP.md` (§92, §93), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None specific to this tranche.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-001`, `DEC-002`, `DEC-012`, `DEC-046`.


---

## DEC-048 — Execute Tranche 2 of the 06-Security Roadmap: Draft AGENT-SECURITY-BOUNDARY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-046` boundaries and delegated instruction to proceed (2026-11-09), `docs/06-security/AGENT-SECURITY-BOUNDARY.md` is drafted and made active as Tranche 2 of `SECURITY-MAP.md` §92, formalizing §15–24, §48–50 and §73–78. It adds no requirement or numeric value beyond its sources and records ASB-C1 to ASB-C5 and ASB-G1 to ASB-G4, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-046`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

Autonomous code batches are not yet permitted, since no tests or validation commands exist. **Correction, per the project's verify-fourth discipline:** `AGENT-WORK-MODEL.md` AWM-C6 and AWM-G2 said no source settled autonomy for MEDIUM and HIGH batches; `SECURITY-MAP.md` §75 does, allowing LOW or approved MEDIUM only. Both entries are corrected.

### Affected Areas

`docs/06-security/AGENT-SECURITY-BOUNDARY.md`, `docs/06-security/SECURITY-MAP.md` (§92, §93), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None applicable.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-001`, `DEC-004`, `DEC-005`, `DEC-012`, `DEC-041`, `DEC-046`.


---

## DEC-049 — Execute Tranche 3 of the 06-Security Roadmap: Draft SUPPLY-CHAIN-AND-ARTIFACT-SECURITY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-046` boundaries and delegated instruction to proceed (2026-11-09), `docs/06-security/SUPPLY-CHAIN-AND-ARTIFACT-SECURITY.md` is drafted and made active as Tranche 3 of `SECURITY-MAP.md` §92, formalizing §25–33, §51–53 and §57–62. It adds no requirement or numeric value beyond its sources and records SCS-C1 to SCS-C4 and SCS-G1 to SCS-G5, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-046`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

No tool, format or branching model is selected. Branching model and backup location need owner decisions before implementation (SCS-G2, SCS-G3).

### Affected Areas

`docs/06-security/SUPPLY-CHAIN-AND-ARTIFACT-SECURITY.md`, `docs/06-security/SECURITY-MAP.md` (§92, §93), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None applicable.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-012`, `DEC-034`, `DEC-043`, `DEC-046`.


---

## DEC-050 — Execute Tranche 4 of the 06-Security Roadmap: Draft RESILIENCE-AND-SECURITY-ASSURANCE.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-046` boundaries and delegated instruction to proceed (2026-11-09), `docs/06-security/RESILIENCE-AND-SECURITY-ASSURANCE.md` is drafted and made active as Tranche 4 of `SECURITY-MAP.md` §92, formalizing §34–35, §63–72 and §79–91. It adds no requirement or numeric value beyond its sources and records RSA-C1 to RSA-C3 and RSA-G1 to RSA-G5, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-046`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

This closes the four-tranche roadmap of `SECURITY-MAP.md` §92 and propagates the `06-security` portions of `DCQ-006` and `DCQ-007`. Both entries stay `IN_PROGRESS` for their other deferred portions, including `10-certification`.

### Affected Areas

`docs/06-security/RESILIENCE-AND-SECURITY-ASSURANCE.md`, `docs/06-security/SECURITY-MAP.md` (§92, §93), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

`R-0015`, `R-0022`, `R-0040`, `R-0086`, `KB-011`, `R-0065`–`R-0069`.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-009`, `DEC-012`, `DEC-046`.


---

## DEC-051 — Propose Exit from Structural-Definition Phase for 07-Data: Five-Tranche Roadmap

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Asked directly whether these boundaries could be treated as approved, the owner answered "vai con quello che ti sembra più sensato" (2026-11-09). The agent treated this as delegated approval of these boundaries only, not of the `10-certification` or `09-operations` boundaries, and recorded it here. No tranche is executed by this entry.

1. `docs/07-data/` would exit its single-MAP phase through five sub-documents, defined in `DATA-MAP.md` §126 with the fields of `AGENT-WORK-MODEL.md` §11:
   - `DATA-IDENTITY-AND-METADATA.md` (Tranche 1): §2–33, §73–78, §80–82;
   - `DATA-GOVERNANCE-AND-LICENSING.md` (Tranche 2): §34–40, §100, §105–106, §110–111, §115, §118–121, §124–125;
   - `DATA-STORAGE-AND-AVAILABILITY.md` (Tranche 3): §41–49, §79, §91–93, §101–104, §114;
   - `DATA-QUALITY-AND-EXPERIMENT-INTEGRITY.md` (Tranche 4): §50–66, §83–86, §88–89, §112–113, §116–117;
   - `DATA-LIFECYCLE-AND-CHANGE.md` (Tranche 5): §67–72, §87, §90, §94–99, §107–109, §122–123;
2. Every section §2–§125 is assigned to exactly one tranche. `DATA-MAP.md` stays the entry point and is not rewritten.
3. Each tranche, when executed, is its own `DECISION-LOG.md` entry and is logged in §127.

Separately, the owner decisions identified by `DEC-041`–`DEC-050` are registered as `Q-010`–`Q-019` in `OPEN-QUESTIONS.md`, as `DEVELOPMENT-MAP.md` §40 and `NO-INVENTION-RULES.md` (Missing Information) require.

### Rationale

`07-data` is next in the project roadmap of 2026-10-06 (a judgment, not a rule) and is cross-cutting (`PROJECT-MAP.md` §16). The map contains zero `R-XXXX`, `FID-`, `TRN-` or `REQ-` citations (verified by direct search, 2026-11-09). The grouping is a thematic judgment by the drafting agent.

### Alternatives Considered

Leaving the owner decisions only in the gap tables of the sub-documents: rejected, because those are not the register §40 designates.

### Consequences

If accepted, `07-data` leaves the single-MAP phase on execution of Tranche 1. Until then nothing normative changes.

### Affected Areas

`docs/07-data/DATA-MAP.md` (§126, §127), `docs/00-project/OPEN-QUESTIONS.md`, `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection or redefinition of the boundaries.

### Related Research

None cited yet; evidence mapping is part of each tranche.

### Related Questions

`Q-007`, `Q-010`–`Q-019`.

### Related Decisions

`DEC-004`, `DEC-012`, `DEC-040`, `DEC-046`.


---

## DEC-052 — Execute Tranche 1 of the 07-Data Roadmap: Draft DATA-IDENTITY-AND-METADATA.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-051` boundaries and delegated instruction to proceed (2026-11-09), `docs/07-data/DATA-IDENTITY-AND-METADATA.md` is drafted and made active as Tranche 1 of `DATA-MAP.md` §126, formalizing §2–33, §73–78 and §80–82. It adds no requirement or numeric value beyond its sources and records DIM-C1 to DIM-C3 and DIM-G1 to DIM-G4, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-051`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

`07-data` leaves its single-MAP phase. Unicode behaviors must be specified before data ingestion (DIM-G2).

### Affected Areas

`docs/07-data/DATA-IDENTITY-AND-METADATA.md`, `docs/07-data/DATA-MAP.md` (§126, §127), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None applicable.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-009`, `DEC-012`, `DEC-051`.


---

## DEC-053 — Execute Tranche 2 of the 07-Data Roadmap: Draft DATA-GOVERNANCE-AND-LICENSING.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-051` boundaries and delegated instruction to proceed (2026-11-09), `docs/07-data/DATA-GOVERNANCE-AND-LICENSING.md` is drafted and made active as Tranche 2 of `DATA-MAP.md` §126, formalizing §34–40, §100, §105–106, §110–111, §115, §118–121 and §124–125. It adds no requirement or numeric value beyond its sources and records DGL-C1 to DGL-C3 and DGL-G1 to DGL-G4, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-051`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

No legal conclusion is drawn; `Q-007` remains open, and its evidence is reproduced with its caveats.

### Affected Areas

`docs/07-data/DATA-GOVERNANCE-AND-LICENSING.md`, `docs/07-data/DATA-MAP.md` (§126, §127), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

`R-0016`, `R-0020`, `R-0049`, `R-0088`, `R-0099` as recorded in `Q-007`.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-012`, `DEC-051`.


---

## DEC-054 — Execute Tranche 3 of the 07-Data Roadmap: Draft DATA-STORAGE-AND-AVAILABILITY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-051` boundaries and delegated instruction to proceed (2026-11-09), `docs/07-data/DATA-STORAGE-AND-AVAILABILITY.md` is drafted and made active as Tranche 3 of `DATA-MAP.md` §126, formalizing §41–49, §79, §91–93, §101–104 and §114. It adds no requirement or numeric value beyond its sources and records DSA-C1 to DSA-C3 and DSA-G1 to DSA-G4, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-051`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

Budget percentages and alert thresholds remain deferred until resources are measured.

### Affected Areas

`docs/07-data/DATA-STORAGE-AND-AVAILABILITY.md`, `docs/07-data/DATA-MAP.md` (§126, §127), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None directly; `KB-007` and `R09` are the context.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-012`, `DEC-051`.


---

## DEC-055 — Execute Tranche 4 of the 07-Data Roadmap: Draft DATA-QUALITY-AND-EXPERIMENT-INTEGRITY.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-051` boundaries and delegated instruction to proceed (2026-11-09), `docs/07-data/DATA-QUALITY-AND-EXPERIMENT-INTEGRITY.md` is drafted and made active as Tranche 4 of `DATA-MAP.md` §126, formalizing §50–66, §83–86, §88–89, §112–113 and §116–117. It adds no requirement or numeric value beyond its sources and records DQI-C1 to DQI-C3 and DQI-G1 to DQI-G4, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-051`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

Published benchmarks must not be assumed free of duplicates or contamination.

### Affected Areas

`docs/07-data/DATA-QUALITY-AND-EXPERIMENT-INTEGRITY.md`, `docs/07-data/DATA-MAP.md` (§126, §127), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

`R-0087`–`R-0089`; `R08` §69.3–69.4.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-012`, `DEC-051`.


---

## DEC-056 — Execute Tranche 5 of the 07-Data Roadmap: Draft DATA-LIFECYCLE-AND-CHANGE.md

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Following the owner's approval of the `DEC-051` boundaries and delegated instruction to proceed (2026-11-09), `docs/07-data/DATA-LIFECYCLE-AND-CHANGE.md` is drafted and made active as Tranche 5 of `DATA-MAP.md` §126, formalizing §67–72, §87, §90, §94–99, §107–109 and §122–123. It adds no requirement or numeric value beyond its sources and records DLC-C1 to DLC-C4 and DLC-G1 to DLC-G3, without resolving them.

### Rationale

`DEVELOPMENT-MAP.md` §197 and `DEC-004` place approval at the tranche boundary, given in `DEC-051`.

### Alternatives Considered

Choosing a value or a single vocabulary wherever sources are silent or diverge: rejected per `NO-INVENTION-RULES.md` and `DEC-012`.

### Consequences

This closes the five-tranche roadmap of `DATA-MAP.md` §126.

### Affected Areas

`docs/07-data/DATA-LIFECYCLE-AND-CHANGE.md`, `docs/07-data/DATA-MAP.md` (§126, §127), `docs/00-project/START-HERE.md`.

### Reversal Conditions

Owner rejection of the document, or a later reconciliation under `DEC-012` affecting its recorded items.

### Related Research

None applicable.

### Related Questions

None new. Vocabulary reconciliation remains deferred per `DEC-012`.

### Related Decisions

`DEC-012`, `DEC-051`.


---

## DEC-057 — Resolve Q-010 to Q-017 and Q-019, and Partly Q-018, on the Owner's Delegation

### Date

2026-11-09

### Status

ACCEPTED

### Decision

The owner instructed the agent: "prendi le decisioni che ti sembrano più sensate e procedi" (2026-11-09). The agent resolved `Q-010`–`Q-017` and `Q-019`, and partly `Q-018`, as recorded in each question's Resolution in `OPEN-QUESTIONS.md`. In summary: the two change scales stay separate; tranche approval covers MEDIUM batches, while CRITICAL changes need specific approval; resource budgets do not apply to documentation tranches; the session container counts as local; the language is Python; the two generator scripts are retired; the README becomes a short pointer; the agent reviews security, with owner sign-off for HIGH, CRITICAL and exceptions; `OFFLINE` is the default and user text is never sent externally without opt-in for that run.

### Rationale

Each choice is the more conservative or more reversible option among those recorded, and none widens a security boundary. `Q-014` is an engineering judgment without comparative evaluation.

### Alternatives Considered

The options listed in each question.

### Consequences

Implementation may begin within the rules of `AGENT-SECURITY-BOUNDARY.md` §8. These decisions do **not** extend to: legal or licensing judgments (`Q-007`; `P00-project-governance.md` §3), release approval, CRITICAL changes, or scientific acceptance criteria. Protection of `main` needs the owner: this session's access was refused when it tried (HTTP 403).

### Affected Areas

`docs/00-project/OPEN-QUESTIONS.md`, `README.md`, `update_project_map.py`, `update_research_map.py`, and the gap entries of the `06-security` and `08-development` protocols.

### Reversal Conditions

The owner may reverse any of these at any time. `Q-014` should be reconsidered if a required capability proves impractical in Python.

### Related Research

`R09` for context on `Q-014`.

### Related Questions

`Q-010`–`Q-019`.

### Related Decisions

`DEC-004`, `DEC-012`, `DEC-041`, `DEC-043`, `DEC-048`.

---

## DEC-058 — First Implementation Tranche: Repository Audit Tool

### Date

2026-11-09

### Status

ACCEPTED

### Decision

Under the same delegation, `tools/verify_docs.py` and `tests/test_verify_docs.py` are added: a read-only, standard-library audit implementing part of `DEVELOPMENT-MAP.md` §118, §122 and §159. It checks decision and question numbering, decision status values, section coverage tables against declared Parent sections, file references, registered `R-XXXX` and `REQ-` identifiers in protocol documents, and credential patterns. It uses the §123 levels, without resolving AWM-C7.

The command is `python3 tools/verify_docs.py .`; tests run with `python3 -m unittest discover -s tests`.

### Rationale

`AGENT-SECURITY-BOUNDARY.md` ASB-C4 records that autonomy requires defined validation commands. This is the smallest code that provides one, and it has no dependencies or network use.

### Alternatives Considered

Beginning with a scientific capability: rejected because no validation command existed.

### Consequences

Classification: MEDIUM risk, C1 impact; approved under `DEC-057`. First result: 0 blocking findings and 38 warnings, nearly all references to planned or superseded documents named outside the protocols. The tool does not check section-level citations into other documents or the truth of any statement.

### Affected Areas

`tools/`, `tests/`, `docs/08-development/AGENT-WORK-MODEL.md`, `docs/08-development/TEST-AND-VERIFICATION-POLICY.md`.

### Reversal Conditions

The tool can be removed without affecting any other artifact.

### Related Research

None applicable.

### Related Questions

`Q-014`.

### Related Decisions

`DEC-041`, `DEC-042`, `DEC-048`, `DEC-057`.


---

## DEC-059 — Unicode Handling Baseline and Data Identifier Convention

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's delegation ("prendi le decisioni che ti sembrano più sensate e procedi", 2026-11-09), resolving `DATA-IDENTITY-AND-METADATA.md` DIM-G1 and, as a baseline, DIM-G2:

1. **Unicode:** canonical text is never normalized or cleaned. Any normalization happens in a separate, named and versioned view (`DATA-MAP.md` §18, §78). Invisible characters, bidirectional controls, zero-width characters and homoglyphs are preserved and, where a detector exists, reported; they are not silently removed (§75). No normalization form is selected as a project default.
2. **Identifiers:** `DATA-[CATEGORY]-[SHORT-NAME]`, where `[CATEGORY]` is one of `SOURCE`, `DERIVED`, `BENCHMARK`, `TEST`, `EXPERIMENT`, `MODEL`, `LINGUISTIC`, `METADATA`, `RESULT`, `REFERENCE` (§3), and `[SHORT-NAME]` may contain hyphens. The example in §12 would read `DATA-SOURCE-EN-001`.

### Rationale

Preserve-and-report is the only choice that loses no information and takes no position on how normalization affects detectors or watermarks.

### Alternatives Considered

Adopting NFC as a default: rejected, since no project evidence shows it is neutral for the measurements of interest.

### Consequences

Behaviors for specific analyses remain to be specified per capability.

### Affected Areas

`docs/07-data/DATA-IDENTITY-AND-METADATA.md`.

### Reversal Conditions

Research showing a specific normalization is safe or needed; owner reversal.

### Related Research

None applicable.

### Related Questions

None.

### Related Decisions

`DEC-052`, `DEC-057`.

---

## DEC-060 — First Capability: Structural Validation of Markdown (Experimental)

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the same delegation, `CAP-VALIDATE-STRUCTURAL-MARKDOWN` is the first capability, specified in `docs/05-validation/VALIDATE-STRUCTURAL-CAPABILITY.md` and implemented in `src/text_integrity/validate_structural.py`. Its status is `EXPERIMENTAL`. `pyproject.toml` declares the package, with no dependencies.

### Rationale

Of the candidates, it is the one with an existing specification (`FID-016`; `FIDELITY-VALIDATION-PROTOCOL.md` §6) and no need for a model or dataset, so it raises no licensing or storage issue. Numerical integrity was considered and deferred because digit formats are locale-ambiguous and need more specification. Detection and watermarking need models, datasets and open scientific choices.

### Alternatives Considered

Numerical and entity integrity; a detector; a watermark implementation.

### Consequences

This sets no scientific acceptance criterion and is not wired to any pipeline. MEDIUM risk, C2 impact, approved under `DEC-057`; review per `AGENT-SECURITY-BOUNDARY.md` §7 found none of the listed behaviors. All 26 unit tests pass, and `ruff`, `mypy` and `tools/verify_docs.py` report no blocking finding. It has not been used in any experiment.

### Affected Areas

`src/`, `tests/`, `pyproject.toml`, `docs/05-validation/VALIDATE-STRUCTURAL-CAPABILITY.md`.

### Reversal Conditions

Owner reversal; a Markdown parser dependency justified under `DEVELOPMENT-MAP.md` §78.

### Related Research

None applicable; recorded as a condition not met for `VALIDATED`.

### Related Questions

`Q-001`, for what this does not address.

### Related Decisions

`DEC-015`, `DEC-057`, `DEC-058`, `DEC-059`.


---

## DEC-061 — Second Capability: Lexical Minimality Measurement (Experimental)

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's delegation ("prendi le decisioni che ti sembrano più sensate e procedi", 2026-11-09), `CAP-VALIDATE-MINIMALITY-LEXICAL` is specified in `docs/05-validation/MINIMALITY-MEASUREMENT-CAPABILITY.md` and implemented in `src/text_integrity/measure_minimality.py`, with status `EXPERIMENTAL`. It reports measurements separately, with no combined score and no `PASS` or `FAIL`. Token metrics use the declared `whitespace-v1` tokenizer and are `not measurable` for Japanese and Chinese.

### Rationale

`FIDELITY-VALIDATION-PROTOCOL.md` §8.2 requires these measurements and most are deterministic. The ratio definitions are the agent's, since no document defines them, and are stated in the specification.

### Alternatives Considered

A combined minimality score: rejected by `FIDELITY-VALIDATION-PROTOCOL.md` §8.1 and `FID-037`. A whitespace fallback for Japanese and Chinese: rejected by `LANGUAGE-ARCHITECTURE.md` (no silent fallback).

### Consequences

MEDIUM risk, C2 impact, approved under `DEC-057`. All 41 unit tests pass, and `character_edit_distance` agrees with a reference implementation on 500 random cases. Gaps are listed in the specification, including the structured diff that `FIDELITY-VALIDATION-PROTOCOL.md` §2 attributes to its §8.

### Affected Areas

`src/`, `tests/`, `docs/05-validation/MINIMALITY-MEASUREMENT-CAPABILITY.md`.

### Reversal Conditions

Owner reversal; selection of a linguistic tokenizer.

### Related Research

None applicable; recorded as a condition not met for `VALIDATED`.

### Related Questions

`Q-005`.

### Related Decisions

`DEC-057`, `DEC-059`, `DEC-060`.


---

## DEC-062 — Third Capability: Numeric Integrity of Digit-Written Numbers (Experimental)

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's delegation ("prendi le decisioni che ti sembrano più sensate e procedi", 2026-11-09), `CAP-VALIDATE-FACTUAL-STRUCTURED-NUMERIC` is specified in `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md` and implemented in `src/text_integrity/validate_numeric.py`, with status `EXPERIMENTAL`. It covers digit-written numbers, reading decimals by a per-language convention that is declared in the specification. A pairing that depends on an ambiguous form is at best `partially measured`.

### Rationale

`DEC-015` keeps this tier unblocked by `KB-013`, and `FIDELITY-VALIDATION-PROTOCOL.md` §4.1 requires it. The per-language convention is the agent's engineering simplification, because no project document specifies number formats.

### Alternatives Considered

Treating ambiguous forms as equivalent without signalling it: rejected, because a wrong reading would produce an unearned `PASS`.

### Consequences

MEDIUM risk, C2 impact, approved under `DEC-057`. All 66 unit tests pass. Unit conversion, required by `VALIDATION-MAP.md` §16, is not implemented; such cases are reported as changed. No experiment has been run.

### Affected Areas

`src/`, `tests/`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal; a locale-aware number resource justified under `DEVELOPMENT-MAP.md` §78.

### Related Research

`R-0041`, `R-0079`, for the failure mode only.

### Related Questions

None new.

### Related Decisions

`DEC-015`, `DEC-057`, `DEC-059`, `DEC-060`.


---

## DEC-063 — Trial of the Experimental Capabilities on Git History

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's delegation ("prendi le decisioni che ti sembrano più sensate e procedi", 2026-11-09), the three `EXPERIMENTAL` capabilities are exercised on the repository's own revision history, using `tools/trial_on_history.py`. The results are recorded in `docs/05-validation/TRIAL-GIT-HISTORY.md`. `validate_numeric.py` now reports `identifier_like_changes` without changing any outcome.

### Rationale

No capability had been run on real text, and the project's history is the only real revision data that raises no licensing or privacy issue. Adding further capabilities first would have extended untested work.

### Alternatives Considered

Waiting for owner-supplied texts: the owner again delegated, and this needs no external data.

### Consequences

No lifecycle status changes. The trial is not a benchmark and supports no accuracy claim. It is a test of the software, not a scientific validation.

### Affected Areas

`tools/trial_on_history.py`, `src/text_integrity/validate_numeric.py`, `tests/test_validate_numeric.py`, `docs/05-validation/TRIAL-GIT-HISTORY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-057`, `DEC-060`, `DEC-061`, `DEC-062`.


---

## DEC-064 — Capability Versions 0.2.0 and Continuous Verification

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's instruction ("vai con tutto e oltre", 2026-11-09), following the first owner-supplied text pair (`TRIAL-GIT-HISTORY.md` §6):

1. **Numeric integrity:** reads a closed list of unit symbols; different known units fail unless they are an exact metric conversion, which implements that part of `VALIDATION-MAP.md` §16; list markers are not compared.
2. **Structural validation:** adds a `plaintext` format, with a declared heuristic for title-like lines.
3. **Minimality:** adds `changed_sentence_ratio`, with the declared `punctuation-v1` splitter.
4. **Continuous verification:** `.github/workflows/verify.yml` runs the audit and unit tests on every push to `main`. It receives no project secret and reads only this public repository. It runs on GitHub's service and uses two GitHub-published actions; this is a development-only external service, with no runtime effect (`DEC-001`).

### Rationale

The owner's text showed that a kilogram-to-gram change passed, which is a serious error, and that plain text was misread. The workflow gives the owner, who works only in the browser, a visible result for every push.

### Alternatives Considered

Treating any word after a number as a unit: rejected, since rewording a noun would fail. Parsing unit words: deferred, because it needs a per-language lexicon.

### Consequences

MEDIUM risk, C2 impact; the workflow touches development infrastructure only. Status stays `EXPERIMENTAL`. All 85 unit tests pass. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/`, `tests/`, `.github/workflows/verify.yml`, `docs/05-validation/`, `docs/08-development/TEST-AND-VERIFICATION-POLICY.md`.

### Reversal Conditions

Owner reversal; removal of the workflow has no other effect.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-001`, `DEC-057`, `DEC-060`–`DEC-063`.


---

## DEC-065 — Capability Versions 0.3.0 and Acceptance-Criteria Options for the Owner

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's instruction (2026-11-09, choosing items 2 and 3 of the proposed next steps):

1. **Numeric integrity 0.3.0:** dates are read and compared as whole items in the 13 target languages, using declared patterns and month-name lists; digits after kana or CJK ideographs are now read as numbers, which fixes a defect.
2. **Minimality 0.3.0:** token alignment is banded and exact; measured values do not change.
3. **`ACCEPTANCE-CRITERIA-OPTIONS.md`:** sets out the decisions reserved to the owner. It selects nothing and fixes no threshold.

### Rationale

`FID-009` and `FIDELITY-VALIDATION-PROTOCOL.md` §4.1 require temporal preservation, and a month-name change passed unnoticed. The day-first reading is the agent's engineering simplification, flagged in each result that depends on it. The Japanese and Chinese defect produced an unearned `PASS`.

### Alternatives Considered

Reading abbreviated months and two-digit years: deferred, because they collide with ordinary words and with ratios. Dropping the exact alignment for a heuristic: rejected, because it would change measured values.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. Dates that previously passed digit by digit can now fail, as when only the month is dropped. A date in another form no longer fails. Status stays `EXPERIMENTAL`. All 97 unit tests pass; they are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `src/text_integrity/measure_minimality.py`, `tests/`, `docs/05-validation/`.

### Reversal Conditions

Owner reversal; a locale resource justified under `DEVELOPMENT-MAP.md` §78 would replace the month lists.

### Related Research

None applicable.

### Related Questions

None new. `ACCEPTANCE-CRITERIA-OPTIONS.md` lists the decisions awaiting the owner.

### Related Decisions

`DEC-004`, `DEC-012`, `DEC-015`, `DEC-057`, `DEC-062`, `DEC-064`.


---

## DEC-066 — Numeric Integrity 0.4.0: Currency Symbols After Numbers and Abbreviated Months

### Date

2026-11-09

### Status

ACCEPTED

### Decision

On the owner's instruction ("correggi", 2026-11-09), following the agent-written cases in `TRIAL-GIT-HISTORY.md` §10: a currency symbol after a number is part of the number's identity, `EUR`, `USD`, `GBP` and `JPY` count as their symbols, and abbreviated month names are read as dates when a number follows.

### Rationale

`500 €` changed to `500 $` passed, in the form usual in Italian and French. A change of month in `15 mar. 2024` also passed. Both were unearned `PASS` results (`FID-008`, `FID-009`).

### Alternatives Considered

Reading abbreviations without a following number: rejected, because they collide with ordinary words. Correcting the remaining false alarms in the same change: left open, because they do not hide changes.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `tests/test_validate_numeric.py`, `docs/05-validation/`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-057`, `DEC-062`, `DEC-064`, `DEC-065`.


---

## DEC-067 — Numeric Integrity 0.5.0: Positional Pairing and Currency Codes Before Numbers

### Date

2026-11-15

### Status

ACCEPTED

### Decision

Following the owner's test kit (`TRIAL-GIT-HISTORY.md` §12) and the standing instruction to correct defects ("correggi", 2026-11-09):

1. Numbers and dates are paired by an order-preserving alignment instead of greedy pairing. Substituted items are listed in a new `changed` field; items moved elsewhere are paired and lower the outcome to `partially measured`.
2. `EUR`, `USD`, `GBP` and `JPY` before a number are read as currencies.

### Rationale

A control with no changed data failed because of `EUR 350`, and two changed dates were reported at the wrong position. The outcome was right in the second case, but the report would mislead a reviewer.

### Alternatives Considered

Keeping greedy pairing and adding a proximity tie-break: rejected, because it does not handle runs of several similar items.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. Outcomes change only where pairing was wrong or currency codes stood before numbers. Pairing time grows with the product of the changed regions. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `tests/test_validate_numeric.py`, `docs/05-validation/`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new. Whether removing a year from a date is an error is left to the owner (`ACCEPTANCE-CRITERIA-OPTIONS.md` D2).

### Related Decisions

`DEC-057`, `DEC-062`, `DEC-065`, `DEC-066`.


---

## DEC-068 — Removing Part of a Date Is an Alteration of Data

### Date

2026-11-19

### Status

ACCEPTED

### Decision

The owner answered the question left open in `TRIAL-GIT-HISTORY.md` §12, whether removing the year from a date is an error: "sì" (2026-11-19). Removing the year, or another part, from a date counts as an alteration of data, and the `FAIL` that numeric integrity gives for it is correct.

### Rationale

The owner's ruling. Information is lost, and a reader can no longer recover the original date.

### Alternatives Considered

Treating it as a change of form: rejected by the owner.

### Consequences

No code change. In the owner's lists such changes are counted as `DATO`, including the two cases of §12 listed as `FORMA`. First owner decision on `ACCEPTANCE-CRITERIA-OPTIONS.md` D2; the rest of D2 stays open.

### Affected Areas

`docs/05-validation/ACCEPTANCE-CRITERIA-OPTIONS.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-057`, `DEC-065`, `DEC-067`.


---

## DEC-069 — Numeric Integrity 0.6.0: Number Words and Codes

### Date

2026-11-19

### Status

ACCEPTED

### Decision

On the owner's instruction ("1 ok, 2 ok", 2026-11-19), after group C of the test kit (`TRIAL-GIT-HISTORY.md` §13):

1. Codes, tokens with a letter directly before a digit (`v2.3`, `H2O`, `A4`), are compared literally as whole items.
2. Single number words are read from closed lists for 11 languages, with multiplier words joined to the number before them.
3. Reported numbers carry their unit (`500 kg` → `500 g`, where earlier only `500` → `500` was shown).

### Rationale

`v2.3` to `v3.3`, `tre` to `quattro` and `la metà` to `un terzo` passed unnoticed, and a text whose only changes were number words returned `PASS`. In group D the report hid the unit that had changed.

### Alternatives Considered

A full parser of compound number words: deferred, because it needs grammar per language. Reading words for "one": rejected, because they double as articles.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. Texts where a number word is replaced by digits, or the reverse, now give `equivalent` instead of an unread change. A word with another meaning that is added or removed now fails. The word lists are the agent's and are not checked by a native speaker for every language. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `src/text_integrity/number_words.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal; a locale resource justified under `DEVELOPMENT-MAP.md` §78 would replace the word lists.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-057`, `DEC-062`, `DEC-067`, `DEC-068`.


---

## DEC-070 — Numeric Integrity 0.7.0: Unit Words and Conversions Between Unit Systems

### Date

2026-11-19

### Status

ACCEPTED

### Decision

On the owner's instruction ("procedi", 2026-11-19), after group D of the test kit (`TRIAL-GIT-HISTORY.md` §14):

1. Unit words after a number are read in seven languages, as their symbols.
2. Miles, feet, yards, pounds, ounces, `mph` and `°F` are converted by their exact definitions.
3. A conversion that matches only after rounding to the digits shown by the rounder side is a new class, `approximate_conversion`. It does not fail and lowers the outcome to `partially measured`.

### Rationale

`3 kilometres` to `3 metres` passed unnoticed, and correct conversions such as `5 miles` to `8 km` were false alarms. Point 3 needs a tolerance. The agent chose the rule already used for rounding, which introduces no numeric threshold, and kept such pairs visible rather than passing them. **Under `DEC-004` this is a scientific choice awaiting the owner's confirmation**; until then it stands as the agent's proposal, and is reversible.

### Alternatives Considered

A fixed relative tolerance such as 1%: rejected, because it would be an invented threshold. Letting approximate conversions pass: rejected, because a changed value could hide behind a coarse rounding.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. Temperature conversions are now possible, which the specification earlier excluded. The word lists are the agent's and are not checked by a native speaker. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `src/text_integrity/unit_words.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal, in particular of point 3.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-004`, `DEC-057`, `DEC-062`, `DEC-069`.


---

## DEC-071 — Owner Confirms the Tolerance Rule for Approximate Conversions

### Date

2026-11-19

### Status

ACCEPTED

### Decision

The owner confirmed point 3 of `DEC-070` ("si", 2026-11-19): a conversion between units that matches after rounding to the digits shown by the rounder side is an `approximate_conversion`, which does not fail and gives at best `partially measured`.

### Rationale

`DEC-004` requires the owner's confirmation for new scientific choices; `DEC-070` recorded this rule as pending.

### Alternatives Considered

A full `PASS` or a `FAIL` for such pairs, both put to the owner and not chosen.

### Consequences

No code change. The rule is no longer provisional.

### Affected Areas

`docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-004`, `DEC-070`.


---

## DEC-072 — Structural Validation 0.3.0: Order of Content

### Date

2026-11-19

### Status

ACCEPTED

### Decision

After group F of the test kit (`TRIAL-GIT-HISTORY.md` §16), structural validation adds the element `content_order`. Headings, list items, paragraphs, quotes and table rows (lines and list items in plain text) are fingerprinted by SHA-256 of their exact text; if the units present in both texts appear in a different relative order, the element differs. Units changed in place are ignored.

### Rationale

Swapping two sections or two list items passed, because only shape was compared. Comparing only the order of identical units detects moves without reporting every reworded title, so word-level controls such as F04 still pass. The agent proposed this to the owner on 2026-11-19 and applied it under the standing instruction to correct defects ("correggi", `DEC-066`); the owner did not answer the specific question.

### Alternatives Considered

Comparing the text of every heading and item: rejected, because any rewording would fail structure.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. One more element is measured, which changes the denominator of `structural_change_rate` in minimality. A unit both moved and reworded is not seen as moved. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_structural.py`, `tests/test_validate_structural.py`, `docs/05-validation/VALIDATE-STRUCTURAL-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-057`, `DEC-060`, `DEC-064`, `DEC-066`.


---

## DEC-073 — Numeric Integrity 0.8.0: Percent Words

### Date

2026-11-19

### Status

ACCEPTED

### Decision

After group I of the test kit (`TRIAL-GIT-HISTORY.md` §18), under the standing instruction to correct defects (`DEC-066`): percent words after a number mark it as a percentage, in ten languages, and are not read as number words. A currency code after a number is no longer shown twice in reports.

### Rationale

`25 pour cent` to `25 %` was a false alarm, made worse by `DEC-069`, which read `cent` as 100. The doubled label (`1.490 EUR EUR`) was a reporting defect introduced by `DEC-070`.

### Alternatives Considered

Removing `cent` from the French number words: rejected, because `cent euros` is a real number.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. No outcome changes except where percent words occur. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-066`, `DEC-069`, `DEC-070`.


---

## DEC-074 — Numeric Integrity 0.9.0: Inflected Month Names in Russian and Polish

### Date

2026-11-19

### Status

ACCEPTED

### Decision

After group L of the test kit (`TRIAL-GIT-HISTORY.md` §19), under the standing instruction to correct defects (`DEC-066`): the Russian prepositional and Polish locative forms of the twelve month names (`в марте`, `w marcu`) are added to `MONTHS`.

### Rationale

`в марте` → `в апреле 2024 года` passed unnoticed. These forms are how a month is usually written after "in".

### Alternatives Considered

A morphological analyser: deferred, as for number words.

### Consequences

MEDIUM risk, C2 impact, under `DEC-057`. Other grammatical cases are still not listed. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-065`, `DEC-066`.


---

## DEC-075 — Acceptance-Criteria Procedure, Without a Threshold

### Date

2026-11-19

### Status

ACCEPTED

### Decision

On the owner's delegation ("fai la cosa che ti sembra più sensata", 2026-11-19, on the open acceptance criteria), decisions D1–D7 of `ACCEPTANCE-CRITERIA-OPTIONS.md` are fixed as recorded in its §5. In short: claims cover numeric integrity and structure as change detectors; misses, false alarms and `partially measured` are reported separately; ground truth comes from generated pairs whose lists are reconciled with an automatic comparison; texts stay outside the repository; the owner's reserve series is the held-out set, run only on a frozen version; results are descriptive, and **no threshold is set**.

### Rationale

`DEC-057` excluded scientific acceptance criteria from earlier delegation; this delegation names them. The agent did not set a threshold, because `NO-INVENTION-RULES.md` and `VALIDATION-MAP.md` §44 forbid a threshold without justification, and none exists. The ground-truth procedure follows the test kit: lists written by hand were incomplete in all four early blind trials, while generated lists checked against a comparison were complete or nearly so.

### Alternatives Considered

The other options listed for each decision in `ACCEPTANCE-CRITERIA-OPTIONS.md`.

### Consequences

No capability can reach `VALIDATED`; descriptive results can support at most `CONDITIONALLY_VALIDATED`, whose vocabulary remains deferred (`DEC-012`). A threshold can be added later by the owner with a justification and a version (`VALIDATION-MAP.md` §45).

### Affected Areas

`docs/05-validation/ACCEPTANCE-CRITERIA-OPTIONS.md`.

### Reversal Conditions

Owner reversal of any part.

### Related Research

`R07` §80 for the statistical context.

### Related Questions

None new.

### Related Decisions

`DEC-004`, `DEC-012`, `DEC-057`, `DEC-065`, `DEC-068`.


---

## DEC-076 — Numeric Integrity 0.10.0: Qualifiers of a Number

### Date

2026-11-19

### Status

ACCEPTED

### Decision

On the owner's delegation (same message as `DEC-075`, on reading words that qualify a number), phrases before a number such as `circa`, `almeno`, `fino a` are read in seven languages and grouped in three classes (about; the number or more; the number or less). A change of class fails; a qualifier on one side only lowers the outcome to `partially measured`; a change within a class is not reported.

### Rationale

Group G showed that every claim of a text could be reversed while all digits stayed the same (`TRIAL-GIT-HISTORY.md` §17). Grouping by class detects reversals without reporting synonyms, and needs no numeric threshold. This changes what "number preserved" means, which is why `DEC-004` required the owner; the owner delegated the choice.

### Alternatives Considered

Comparing qualifier words literally: rejected, because every synonym would fail. Distinguishing strict from non-strict bounds: rejected for now, because `fino a` is used for both.

### Consequences

MEDIUM risk, C2 impact. Verbs that qualify a number are not read. The phrase lists are the agent's and are not checked by native speakers. Status stays `EXPERIMENTAL`. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `src/text_integrity/number_qualifiers.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-004`, `DEC-062`, `DEC-069`, `DEC-075`.


---

## DEC-077 — Numeric Integrity 0.10.1: Number Words Before Hyphens, -fold, Decade and Dozen

### Date

2026-11-19

### Status

ACCEPTED

### Decision

After H02 (`TRIAL-GIT-HISTORY.md` §21), under the standing instruction to correct defects (`DEC-066`): a number word followed by a hyphen and a non-number word is read (`six-hour`); English `-fold` is read; `decade` and `dozen` and their equivalents in seven languages are read as 10 and 12.

### Rationale

A heavy rewrite with no changed data failed three times because of these forms, and once more after the first fix.

### Alternatives Considered

Withdrawing number words altogether: rejected, because `tre` → `quattro` would again pass unnoticed (`DEC-069`).

### Consequences

MEDIUM risk, C2 impact. Compounds such as `twenty-three` are still not read. Every number word added can collide with a rewording that the lists do not cover; blind trials remain the only check. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `src/text_integrity/number_words.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-066`, `DEC-069`, `DEC-076`.


---

## DEC-078 — Evaluation Freeze `eval-2026-11-19` (Commit 83f4646)

### Date

2026-11-19

### Status

ACCEPTED

### Decision

On the owner's instruction ("procedi", 2026-11-19, answering whether to freeze a version), the frozen version is commit `83f46469a9cafca4ccbfb7f227d305e44dea4d0d`, the commit that first recorded this decision. It fixes numeric integrity 0.10.1, structural validation 0.3.0 and minimality 0.3.0 for the held-out run of `ACCEPTANCE-CRITERIA-OPTIONS.md` D5.

### Rationale

`DEC-075` requires the reserve series to run only on a frozen, tagged version, so that the code cannot be adjusted to the held-out cases.

### Alternatives Considered

Freezing before the H02 fix: rejected, because a known false alarm on rewordings would then be measured again on the reserve series.

### Consequences

The reserve series is run on this tag exactly. Development may continue on `main`; any change after the tag is not part of the held-out result. If the held-out run reveals defects, they are recorded first and fixed afterwards, and the reserve cases become development data.

**Identification:** the session could not create a Git tag (the proxy refused both `git push` of a tag and the GitHub API, HTTP 403). The commit identifier itself is immutable and is the authoritative identity; a branch `eval-2026-11-19` points to it for convenience, and the owner may create a tag of the same name on that commit from the GitHub web interface. A held-out run must check out `83f46469a9cafca4ccbfb7f227d305e44dea4d0d`, not the branch, since a branch can move.

### Affected Areas

Commit `83f46469a9cafca4ccbfb7f227d305e44dea4d0d`, branch `eval-2026-11-19`; `docs/05-validation/ACCEPTANCE-CRITERIA-OPTIONS.md` D5.

### Reversal Conditions

Owner reversal; a new freeze with a new tag replaces this one for a later held-out run.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-075`, `DEC-077`.


---

## DEC-079 — Numeric Integrity 0.10.2: Comparative Qualifiers

### Date

2026-11-22

### Status

ACCEPTED

### Decision

After H04 (`TRIAL-GIT-HISTORY.md` §23), under the standing instruction to correct defects (`DEC-066`), the qualifier lists of `DEC-076` gain comparative forms in all seven languages: `superiore a`/`inferiore a` with their articulated forms in Italian; `superior(es) a`/`inferior(es) a` in Spanish and Portuguese; `supérieur(e)(s) à`/`inférieur(e)(s) à`, `au-dessus de`, `en dessous de` in French; `oberhalb von`, `höher als`, `unterhalb von`, `niedriger als` in German; `greater than`, `higher than`, `lower than` in English; `boven`, `hoger dan`, `onder`, `lager dan` in Dutch.

### Rationale

`superiores a 1.500` → `inferiores a 1.500` passed unnoticed only because the Spanish list was incomplete; Italian had the same forms.

### Alternatives Considered

None; this completes lists already decided.

### Consequences

The change is on `main` only. The frozen commit of `DEC-078` keeps 0.10.1, so a held-out run measures it with the gap. Words such as Dutch `onder` and `boven` also occur in other senses before a number; as for other qualifiers, a false signal only fails if the class differs between the two texts. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/number_qualifiers.py`, `src/text_integrity/validate_numeric.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-066`, `DEC-076`, `DEC-078`.


---

## DEC-080 — Fourth Capability: Negation, Modality and Listed Opposites (Experimental)

### Date

2026-11-22

### Status

ACCEPTED

### Decision

On the owner's instruction ("occupiamoci anche del senso", 2026-11-22), `CAP-VALIDATE-SEMANTIC-POLARITY` is specified in `docs/05-validation/POLARITY-MODALITY-CAPABILITY.md` and implemented in `src/text_integrity/validate_polarity.py`, status `EXPERIMENTAL`. It aligns sentences and compares negation markers, modal classes and a closed list of opposites; a change fails with severity `MAJOR`.

### Rationale

In every trial since group G, negations and modal verbs were the meaning changes that passed every capability (`FID-006`, `FID-007`). The runtime must work offline with no external service (`DEC-001`), and this session cannot install packages, so a language model or an entailment model is not an option here; a rule-based check is the available step. It is deliberately narrow: it does not claim to assess meaning.

**Pending the owner's confirmation (`DEC-004`):** that a change of a listed marker fails rather than only being reported, and that its severity is `MAJOR`. The alignment parameter (similarity above 0.5) is an engineering choice, not a fidelity threshold.

### Alternatives Considered

An entailment model such as MiniCheck (`R-0109`, English only) or mDeBERTa-v3-xnli (`R-0111`, `EXPERIMENTAL` only): deferred, because it needs a model download that this session cannot make and evidence that `DEC-015` found missing for 12 languages. Reporting markers without an outcome, as minimality does: rejected, because the owner's lists classify these changes as alterations of meaning.

### Consequences

MEDIUM risk, C2 impact. The marker lists were written after the agent saw the meaning changes of the test kit and of reserve cases R01–R14; those cases are development data for this capability, and a new reserve is needed for any held-out measure of it. The capability is not part of the evaluation freeze (`DEC-078`). Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_polarity.py`, `tests/test_validate_polarity.py`, `docs/05-validation/POLARITY-MODALITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal; a validated entailment capability for a language would supersede this check there.

### Related Research

`R-0109`, `R-0111` for the alternatives only.

### Related Questions

None new.

### Related Decisions

`DEC-001`, `DEC-004`, `DEC-015`, `DEC-075`, `DEC-076`, `DEC-078`.


---

## DEC-081 — Numeric Integrity 0.11.0: Fixes After the Reserve Series

### Date

2026-11-23

### Status

ACCEPTED

### Decision

After the reserve series was scored (`TRIAL-GIT-HISTORY.md` §25), under the standing instruction to correct defects (`DEC-066`) and the rule of `DEC-078` (record first, fix afterwards): times are read and compared; two-part number words from 21 to 99 are read in five languages; a percent word after a number word makes it a percentage; qualifier lists are added for Polish and Russian, and `ten hoogste` and `op zijn minst` for Dutch.

### Rationale

These were the four false alarms of control R02 and the three missed qualifier reversals of R12–R14.

### Alternatives Considered

Leaving times as numbers: rejected, because owners' lists treat `08:30` → `8.30` as a change of form.

### Consequences

On `main` only; the frozen commit is unchanged, and its score stands. The reserve series is now development data for numeric integrity too, so a new reserve is needed for the next held-out measure. On the same texts, 0.11.0 passes or partially measures every control and fails every document with an in-scope alteration; this is not evidence, because these cases were used for the fixes. Unit tests are written by the same agent, and no accuracy is claimed.

### Affected Areas

`src/text_integrity/validate_numeric.py`, `src/text_integrity/number_words.py`, `src/text_integrity/number_qualifiers.py`, `tests/test_validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-066`, `DEC-075`, `DEC-076`, `DEC-078`, `DEC-079`.


---

## DEC-082 — Second Evaluation Freeze `eval-2026-11-23` (Commit f63593a)

### Date

2026-11-23

### Status

ACCEPTED

### Decision

Before the owner generates a second reserve series (S01–S40) from a prompt the agent wrote on 2026-11-23, the frozen version is commit `f63593a0ebf546cd8a88ecd98f386ff38f4c6262`: numeric integrity 0.11.0, structure 0.3.0, minimality 0.3.0 and, for the first time, the negation and modality check 0.1.0 (`DEC-080`). A branch `eval-2026-11-23` points to it; the commit identifier is authoritative, as in `DEC-078`.

### Rationale

The first reserve series is now development data for every capability (`DEC-080`, `DEC-081`). A new held-out measure needs new texts, run on code fixed before the agent sees them.

### Alternatives Considered

Freezing when the series arrives: rejected, because the agent could then not prove that the code predates the texts.

### Consequences

The second series is run on this commit exactly, scored as in `TRIAL-GIT-HISTORY.md` §24–§25: outcomes recorded before the owner's list, then scored, then defects fixed on `main`. The outcome rule of the negation and modality check is frozen as proposed; if the owner changes it, the score is reported under both rules.

### Affected Areas

Commit `f63593a0ebf546cd8a88ecd98f386ff38f4c6262`, branch `eval-2026-11-23`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-075`, `DEC-078`, `DEC-080`, `DEC-081`.


---

## DEC-083 — Outcome Rule of the Negation and Modality Check, on Delegation

### Date

2026-11-26 (recorded 2026-12-17)

### Status

ACCEPTED

### Decision

Asked whether a change of a listed negation, modal or opposite should fail with severity `MAJOR` or only be reported (`DEC-080`), the owner answered "non saprei facciamo la cosa che ti sembra più sensata" (2026-11-26). The agent keeps the proposed rule: such a change fails, with severity `MAJOR`.

### Rationale

The owner's lists classify these changes as alterations of meaning (`SENSO`), and the check raised no false signal on the eight reserve cases without such changes (`TRIAL-GIT-HISTORY.md` §24). `MAJOR` keeps them below the `CRITICAL` given to altered figures and dates (`FID-046`). Failing is also what the frozen commit of `DEC-082` already does, so the second reserve series measures the rule as decided.

### Alternatives Considered

Reporting without failing: rejected, because a reversed obligation or a removed negation would then leave the outcome at `PASS`.

### Consequences

No code change. If the second reserve series shows false alarms of this check on its controls, the rule should be reconsidered and the score reported under both rules.

### Affected Areas

`docs/05-validation/POLARITY-MODALITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal; false alarms on held-out controls.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-004`, `DEC-080`, `DEC-082`.


---

## DEC-084 — Handoff Without the Conversations; Trial Runner; Numeric Integrity 0.11.1

### Date

2026-12-17

### Status

ACCEPTED

### Decision

On the owner's question whether the project could be resumed by another AI account with no knowledge of it, and his instruction to align everything ("in caso allinea il tutto", 2026-12-17):

1. `docs/00-project/HANDOFF.md` records the current state, the owner's way of working, the rules of work and the procedure for blind and held-out trials; `START-HERE.md` and `README.md` point to it.
2. `tools/run_trial.py` runs every available capability on text pairs in the owner's format, against any checkout (a frozen commit for held-out runs), printing outcomes, hashes and differences; until now this was done with temporary scripts that were lost when the agent's environment was replaced.
3. The prompt of the second reserve series is preserved verbatim in `docs/05-validation/prompts/SECOND-RESERVE-SERIES-PROMPT.md`.
4. Numeric integrity 0.11.1: a time followed by a full stop is read (found while testing the runner).

### Rationale

The conversations with the agent are not stored in the repository, and the agent's working environment is replaced from time to time. Anything needed to continue must therefore be in the repository.

### Alternatives Considered

Exporting the conversations: not possible from the agent's environment, and they would contain the owner's texts, which must not be stored (`ACCEPTANCE-CRITERIA-OPTIONS.md` D4).

### Consequences

The prompts of the 2026-11-12 test kit and of the 2026-11-18 group prompts are not recoverable and are summarised only through the trial records. The time fix is on `main` only; the frozen commit of `DEC-082` is unchanged.

### Affected Areas

`docs/00-project/HANDOFF.md`, `docs/00-project/START-HERE.md`, `README.md`, `tools/run_trial.py`, `tests/test_run_trial.py`, `docs/05-validation/prompts/SECOND-RESERVE-SERIES-PROMPT.md`, `src/text_integrity/validate_numeric.py`, `docs/05-validation/NUMERIC-INTEGRITY-CAPABILITY.md`.

### Reversal Conditions

Owner reversal.

### Related Research

None applicable.

### Related Questions

None new.

### Related Decisions

`DEC-066`, `DEC-075`, `DEC-078`, `DEC-082`, `DEC-083`.
