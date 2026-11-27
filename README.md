# OAEM · Open Adaptive Engineering Method

![OAEM Banner](assets/oaem-banner.svg)

**pt-BR disponível:** [README.pt-BR.md](README.pt-BR.md)

---

## O que é OAEM?

OAEM é um método aberto, adaptativo e humano-centrado para engenharia de software com suporte inteligente. Ele permite adoção proporcional, artefatos mínimos e validação contínua — protegendo autoridade humana e promovendo evolução evidenciada.

---

## Componentes Canônicos

### OAEM Method

- **Sem runtime obrigatório.**
- Pode ser adotado por qualquer projeto apenas com contrato mínimo (.oaem.yaml).
- Independente de linguagem e stack.

### OAEM Toolkit

- **Implementação de referência prática.**
- Principal runtime: **Python**
- Pode ser integrado como toolkit externo por qualquer projeto.
- Fornece:
  - Bootstrap Plug-and-Play (adoption)
  - Experience Layer (persistência, canonicidade)
  - Adaptive Intent Normalization (AIN)
  - Loop Guard (proteção de workflow)

---

## Como adotar OAEM?

1. **Inclua um manifesto mínimo** no projeto:
   ```yaml
   oaem: "0.1"
   mode: "toolkit"   # ou "method-only"
   ```
   Nome do arquivo: `.oaem.yaml`

2. **OAEM permanece externo** — não é necessário copiar código, skills, templates ou docs para o repositório consumidor.

3. **Escolha o modo:**
   - `method-only`: aplica apenas o método, sem dependências de runtime.
   - `toolkit`: integra OAEM Toolkit Python para recursos completos.

4. **OAEM pode ser adotado em qualquer stack:**
   - Node.js, Python, Java, .NET, Go, outros.

---

## Estrutura Atual do Repositório

```plaintext
toolkit/                 # Toolkit Python canônico
  ├── __init__.py
  ├── adoption.py
  ├── experience.py
  ├── intent.py
  └── loop_guard.py

tests/                   # Testes canônicos e reprodutíveis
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

- Adoção simples via manifesto.
- Nenhuma dependência onerosa para o consumidor.
- Bootstrap/Adoption sem side-effects destrutivos.

---

## Adaptive Intent Normalization (AIN)

- Interpreta comandos naturais automaticamente (ex: “continue”, “corrija e valide”).
- Aplica a estrutura mínima suficiente para cada intenção.
- Nível 0: direto · Nível 1: normalização leve · Nível 2: contrato estruturado.
- Nunca altera a intenção do usuário.

---

## Experience Layer

- Persistência de decisões e validação entre sessões.
- Lida com contradições, autoridade e isolamento de projetos.

---

## Loop Guard

- Idêntifica loops de falhas equivalentes.
- Permite retry produtivo/limite, redirect advisory, stuck detection.
- Não impõe barreira humana sem justificativa.

---

## Proveniência

Inspirado em:
- Ralph (apenas inspiração, sem código incorporado)
- Microsoft TokenEconomizer (referência, sem dependência real)
- Skills for Real Engineers
- GitHub Spec Kit

---

## Governança, Segurança, Roadmap

Consulte:
- [GOVERNANCE](docs/en/governance.md)
- [SECURITY.md](SECURITY.md)
- [CHANGELOG.md](CHANGELOG.md)
- [ROADMAP.md](ROADMAP.md)

---

## Contribuindo

Veja [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Licença

MIT — veja [LICENSE](LICENSE).
