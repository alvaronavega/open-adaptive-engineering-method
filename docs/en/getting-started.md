# Getting Started

## Scope

This is the canonical onboarding authority for OAEM Foundation v0.1.

It provides two concise routes:
- **For Humans**
- **For AI Agents**

## For Humans

### 1) Understand OAEM Scope
OAEM is a method for governing AI-assisted engineering work with adaptive depth and evidence-oriented completion.

### 2) Classify the Change
Assess risk, complexity, uncertainty, and impact.

### 3) Choose Minimum Sufficient Depth
Pick the smallest depth level (0–3) that safely fits the work.

### 4) Adopt Incrementally
Do not wait for full-method rollout. Start with bounded slices and increase rigor only when risk requires it.

### 5) Define Deterministic Evidence
The consumer project defines concrete completion evidence (tests/build/static/security checks as applicable).

### 6) Preserve Human Authority
Consequential decisions remain human-authorized (dependencies, credentials, external access, security weakening, destructive operations, release/publish/deploy, business/legal decisions).

### 7) Use Checkpoints to Reduce Risk
Prefer:
`vertical slice → focused validation → local checkpoint → continue`

### 8) Configure OAEM Manifest
Create a `.oaem.yaml` file with minimal configuration:
```yaml
oaem: "0.1"
mode: "toolkit"   # or "method-only"
```

### 9) Understand Method-Only Mode
This mode uses OAEM Method without the toolkit:
- No Python runtime requirement
- Methodology only, no infrastructure

### 10) Understand Toolkit Mode
Integrates OAEM Toolkit for full capabilities:
- Requires Python
- Provides adoption, AIN, Experience Layer, Loop Guard

### 11) Stack Agnosticism
OAEM can be adopted by projects using:
- Node.js, Python, Java, .NET, Go, others.

## For AI Agents (foundation bootstrap)

Follow this high-level sequence:

1. Discover project authorities;
2. Detect OAEM adoption configuration (if present);
3. Identify requested outcome;
4. Classify risk/complexity/uncertainty;
5. Choose minimum sufficient depth;
6. Identify available Skills;
7. Identify active harness and constraints;
8. Identify required deterministic evidence;
9. Identify legitimate human boundaries;
10. Execute vertically until completion contract is satisfied or a real human boundary occurs;
11. Fix bounded defects and continue;
12. Checkpoint coherent validated progress;
13. Never replace deterministic evidence with model confidence.

## Progressive Requirement Discovery (future skill concept)

OAEM roadmap retains a future `grill-requirement` concept based on progressive requirement discovery:

`question → answer → update understanding → choose next question`

Canonical rule:
**Ask only while an answer can materially change an engineering decision.**

It must not be a fixed questionnaire.

## Related canonical authorities

- [Methodology](methodology.md)
- [Governance](governance.md)
- [Inspirations and Author](inspirations-and-author.md)
