# OAEM · Open Adaptive Engineering Method

![OAEM Banner](assets/oaem-banner.svg)

**Available in Portuguese:** [README.pt-BR.md](README.pt-BR.md)

---

## What is OAEM?

OAEM is an open, adaptive, human-centered method for intelligent software engineering. It enables proportional adoption, minimal artifacts, and continuous validation — safeguarding human authority and promoting evidenced evolution.

---

## Canonical Components

### OAEM Method

- **No mandatory runtime.**
- Can be adopted by any project with a minimal contract (.oaem.yaml).
- Language and stack independent.

### OAEM Toolkit

- **Practical reference implementation.**
- Primary runtime: **Python**
- Can be integrated as an external toolkit by any project.
- Provides:
  - Plug-and-Play Bootstrap (adoption)
  - Experience Layer (persistence, canonicity)
  - Adaptive Intent Normalization (AIN)
  - Loop Guard (workflow protection)

---

## How to adopt OAEM?

1. **Include a minimal manifest** in the project:
   ```yaml
   oaem: "0.1"
   mode: "toolkit"   # or "method-only"
   ```
   File name: `.oaem.yaml`

2. **OAEM remains external** — there's no need to copy code, skills, templates, or docs to the consumer repository.

3. **Choose the mode:**
   - `method-only`: applies only the method, with no runtime dependencies.
   - `toolkit`: integrates the Python OAEM Toolkit for full capabilities.

4. **OAEM can be adopted in any stack:**
   - Node.js, Python, Java, .NET, Go, others.

---

## Current Repository Structure

```plaintext
toolkit/                 # Canonical Python Toolkit
  ├── __init__.py
  ├── adoption.py
  ├── experience.py
  ├── intent.py
  └── loop_guard.py

tests/                   # Canonical and reproducible tests
  ├── test_adoption.py
  ├── test_experience.py
  ├── test_extended_loop_guard.py
  ├── test_intent.py
  ├── test_loop_guard.py
  ├── test_method_only.py
  └── test_project_isolation.py

docs/
skills/
conformance/
assets/
CHANGELOG.md
CONTRIBUTING.md
LICENSE
README.md, README.pt-BR.md
ROADMAP.md
SECURITY.md
THIRD_PARTY_NOTICES.md
.gitignore
.editorconfig
.graphifyignore
```

---

## OAEM Plug-and-Play

- Simple adoption via manifest.
- No burdensome dependencies for the consumer.
- Bootstrap/Adoption without destructive side-effects.

---

## Adaptive Intent Normalization (AIN)

- Automatically interprets natural commands (e.g., “continue”, “fix and validate”).
- Applies the minimal structure necessary for each intent.
- Level 0: direct · Level 1: light normalization · Level 2: structured contract.
- Never alters the user's intention.

---

## Experience Layer

- Persistence of decisions and validation across sessions.
- Handles contradictions, authority, and project isolation.

---

## Loop Guard

- Identifies equivalent failure loops.
- Allows productive retry/limitation, advisory redirect, stuck detection.
- Does not impose a human barrier without justification.

---

## Provenance

Inspired by:
- Ralph (inspiration only, no embedded code)
- Microsoft TokenEconomizer (reference only, no real dependency)
- Skills for Real Engineers
- GitHub Spec Kit

---

## Governance, Security, Roadmap

Consult:
- [GOVERNANCE](docs/en/governance.md)
- [SECURITY.md](SECURITY.md)
- [CHANGELOG.md](CHANGELOG.md)
- [ROADMAP.md](ROADMAP.md)

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## License

MIT — see [LICENSE](LICENSE).
