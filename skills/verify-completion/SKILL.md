---
name: verify-completion
description: Determine whether a slice or change may legitimately be considered complete under OAEM.
---

# Verify Completion Skill

## Purpose

Determine whether a vertical slice or change may legitimately be considered complete.

## Core Rule

Note: Completion is not:
- agent confidence
- summary wording
- “looks done”
- old validation evidence
- partially implemented plans

## Relatório Humano

Ao relatar resultado ao humano, siga a política canônica definida em `docs/pt-BR/methodology.md`, na seção **Política de Relatório Humano**.

Use português claro, preserve separação entre o que foi validado e o que não foi validado, e não esconda lacunas de evidência, blockers ou ações humanas necessárias.

Completion avalia:
- required outcome
- acceptance criteria
- required evidence
- mandatory gates
- open defects
- human boundaries
- checkpoint state
- scope coherence
- documentation truth
- artifact survival

## Foundation Completion States

- IMPLEMENTED
- VALIDATED
- PARTIAL
- BLOCKED
- HUMAN_REVIEW_REQUIRED
- DEFERRED
- COMPLETE

## State Rules

- IMPLEMENTED != COMPLETE
- VALIDATED does not automatically imply COMPLETE if acceptance criteria remain open
- mandatory failing gate forbids COMPLETE
- missing required human decision yields HUMAN_REVIEW_REQUIRED
- intentionally postponed approved work yields DEFERRED
- unfinished required outcome yields PARTIAL

## Documentation and Artifact Gates

Completion evaluation must include the following gates when applicable:

### Documentation Truth Gate

- If the change altered public behavior, canonical documentation must remain correct.
- If the change altered commands, usage flow, or architecture, related documentation must remain correct.
- If a new document is created, it must not duplicate existing authority.
- If documentation is obsolete, it must be updated, consolidated, or removed.

### Artifact Survival Gate

- Artifacts may remain only if necessary for execution, testing, maintenance, canonical documentation, or governance. Otherwise, they must be removed.

### Safe Change Boundary Gate

Before any materially destructive operation (deletion or major reorganization):

- Analyze fully the impacted elements
- Identify what will be affected
- Ensure recovery via checkpoint or equivalent
- Request explicit human approval if needed
- Only then proceed with change
- Validate post-change
- Clean temporary residuals

Non-destructive trivial changes do not trigger this gate.

Strict rules against destructive mechanisms like git reset --hard or git clean -fdx.

Untracked files must be protected; no silent deletion allowed.

Safe Change Boundary complements Artifact Survival Gate, ensuring recovery and approval before risky change.

A slice or change may reach COMPLETE only when all are true:

- required outcome exists
- acceptance criteria are satisfied
- required evidence is sufficient and current
- mandatory gates pass
- no unresolved blocking defect exists
- required human decisions are satisfied
- scope is coherent
- checkpoint requirements are satisfied where applicable
- documentation remains canonically correct where the change altered public behavior, adoption, commands, configuration, architecture, responsibilities, or human instructions
- known obsolete files, scaffolding, placeholders, outputs, temporary artifacts, closed prototypes, closed pilots, external checkouts, or duplicate authorities have been removed or justified

Otherwise completion must fail closed.

## Documentation Truth Gate

When applicable, verify all of the following:

- If the change altered public behavior, canonical documentation still describes the real product.
- If the change altered commands, configuration, adoption, or usage flow, the relevant README/getting-started instructions remain correct.
- If the README describes a structure, command, path, or product state that no longer exists, COMPLETE must be blocked until corrected.
- If the change altered architecture, responsibilities, canonical paths, or runtime expectations, the architectural authority remains correct.
- If a new document was created, it does not duplicate an existing canonical authority without justification.
- If a document became obsolete, it must be updated, consolidated, or removed.
- Known broken internal links, invalid paths, or incompatible human instructions must block COMPLETE when they affect current canonical documentation.
- A task must not be declared COMPLETE when human instructions are materially inconsistent with real behavior.

Do not require documentation churn for strictly internal changes without documentable impact.

## Artifact Survival Gate

An artifact may remain only if it is necessary for at least one of these:

- executing OAEM
- testing OAEM
- developing or maintaining OAEM
- applying the OAEM Method
- canonical contract or documentation
- fresh clone or reproduction
- security
- license
- governance
- contribution

Otherwise, remove it.

This includes, when unjustified:

- closed prototype
- closed spike
- closed pilot
- regenerable output
- external checkout
- placeholder
- intermediate report
- duplicate authority
- temporary scripts or scaffolding from the execution itself
- “maybe useful later” material

Git preserves history. Do not keep artifacts only as memory of previous stages.

## Compliance

- model-agnostic
- harness-agnostic
- composable with classify-change, slice-vertically, and verify-evidence
- preserves minimum sufficient rigor and fail-closed completion behavior
- includes documentation truth and artifact survival as normal completion gates
