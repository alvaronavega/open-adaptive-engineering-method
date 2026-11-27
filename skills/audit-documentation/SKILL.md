---
name: audit-documentation
description: Audit project documentation to detect authority overlap, duplication, contradiction, staleness, and discoverability issues while preserving unique information and minimizing documentation footprint.
---

# Audit Documentation Skill

## Purpose

Identify documentation complexity, duplication, contradiction, staleness, and authority overlap in an existing project.

## Canonical Principle

DOCUMENTATION IS NOT VALUABLE MERELY BECAUSE IT EXISTS.

Target state:

- minimum sufficient documentation
- clear authority
- current information
- easy discovery

## Audit Process

### A) Discovery and Proposal

1. Scan the entire project;
2. Inventory documentation;
3. Detect architecture and conventions;
4. Detect agent documentation;
5. Detect duplication;
6. Detect contradictions;
7. Detect gaps;
8. Detect excess;
9. Detect obsolete files;
10. Detect runtime outputs incorrectly documented/versioned;
11. Propose minimal target structure;
12. Present impact;
13. Request human approval when necessary: 
    - material deletion;
    - broad movement;
    - choosing between conflicting authorities;
    - changing canonical language;
    - potential information loss.

### B) Approved Execution

After approval:

1. Create what is necessary;
2. Update what is necessary;
3. Separate mixed responsibilities;
4. Consolidate duplications;
5. Move documents;
6. Rename;
7. Delete obsolete;
8. Update links;
9. Update indexes;
10. Validate commands and examples;
11. Ensure bilingual parity/consistency;
12. Remove temporary scripts;
13. Remove temporary reports;
14. Remove intermediate files;
15. Execute Artifact Survival Gate;
16. Produce final human report in pt-BR.

## Classification Contract

Classify each relevant document as one or more of:

- CANONICAL
- REFERENCE
- OPERATIONAL
- DECISION
- ROADMAP
- STATUS
- HANDOFF
- HISTORICAL
- GENERATED
- DUPLICATE
- STALE
- OBSOLETE
- UNKNOWN

For each item recommend exactly one action:

- KEEP
- MERGE
- MOVE
- ARCHIVE
- GENERATE
- DELETE
- REVIEW

UNKNOWN must never automatically become DELETE.

## Authority Graph

Map which document owns each durable responsibility, such as:

- project overview
- current status
- current handoff
- architecture
- decisions
- roadmap
- security policy
- development policy
- agent instructions
- operational guidance

Detect and report:

- multiple current status authorities
- multiple current handoff authorities
- contradictory roadmaps
- README duplicating full methodology
- historical docs presented as current
- generated reports treated as canonical authority
- agent instructions contradicting project policy

## Consolidation Rule

A new document requires a responsibility that does not already have an authority.

If existing authority can hold information clearly, update that authority instead of creating another document.

## Preservation and Safety

Before merge/delete/archive decisions:

- identify unique information
- preserve required historical evidence
- update incoming links/references
- distinguish stale assertions from historically meaningful evidence

Do not rewrite history only for cosmetic consistency.

## Complexity Signals (No Universal Score)

Where practical, report:

- total document count
- canonical authority count
- duplicate authorities
- stale documents
- historical documents
- unknown documents
- broken references
- merge proposals
- removal proposals

Do not invent a universal documentation quality score.

## Composition

- assess-project → audit-documentation
- reorganize-existing-project may use audit findings for safe structural work
- oaem-help may route “too many docs / contradictory docs” requests here

## Compliance

- model-agnostic
- harness-agnostic
- project-agnostic
- language-agnostic
