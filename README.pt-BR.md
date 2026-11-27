# OAEM · Open Adaptive Engineering Method

![Banner OAEM](assets/oaem-banner.svg)

**English available:** [README.md](README.md)

---

## O que é a OAEM?

OAEM é um método aberto, adaptativo e humano-centrado para engenharia de software com suporte inteligente. Seu objetivo é permitir execução proporcional, artefatos mínimos, validação contínua e autoridade humana preservada.

A OAEM hoje possui duas camadas claramente distintas:

- **OAEM Method**: o método em si, sem runtime obrigatório.
- **OAEM Toolkit**: a implementação prática de referência, com runtime principal em Python.

---

## OAEM Method

O **OAEM Method** pode ser usado sem instalar toolkit algum.

Ele serve como contrato operacional e metodológico para trabalho assistido por IA, com foco em:

- profundidade proporcional ao risco real;
- evidência acima de alegações;
- autoridade humana em decisões consequenciais;
- artefato mínimo suficiente;
- continuidade segura do trabalho;
- reprodutibilidade.

### O Method exige runtime?

**Não.**

Um projeto pode adotar OAEM Method sem Python, sem Node.js e sem qualquer runtime específico da OAEM.

---

## OAEM Toolkit

O **OAEM Toolkit** é a implementação prática canônica da OAEM.

### Runtime do Toolkit

- **Runtime principal:** Python
- **Node.js é requisito do OAEM Toolkit?** Não

### O projeto consumidor precisa ser Python?

**Não.**

O projeto consumidor pode ser:

- Node.js
- Python
- Java
- .NET
- Go
- outra stack

A stack do projeto consumidor **não determina** a runtime interna da OAEM.

### Capacidades canônicas do Toolkit

O diretório canônico é:

```text
toolkit/
├── __init__.py
├── adoption.py
├── experience.py
├── intent.py
└── loop_guard.py
```

Capacidades:

- **adoption.py** → adoção/bootstrap Plug-and-Play
- **experience.py** → Experience Layer
- **intent.py** → Adaptive Intent Normalization (AIN)
- **loop_guard.py** → Loop Guard

---

## Como adotar OAEM em um projeto

O modelo atual de adoção é:

**OAEM externa ao projeto consumidor**
+
**manifesto mínimo no projeto consumidor**
+
**bootstrap não destrutivo**

O footprint mínimo no projeto consumidor é:

```yaml
oaem: "0.1"
mode: "toolkit"   # ou "method-only"
```

Arquivo:

```text
.oaem.yaml
```

### Modos de adoção

#### mode: method-only

Usa apenas o método.

- não exige Toolkit em execução;
- não exige Python runtime para aplicar o método;
- não exige Experience Layer;
- não exige Loop Guard.

#### mode: toolkit

Usa a implementação prática canônica da OAEM.

Inclui:

- adoption/bootstrap
- AIN automático
- Experience Layer
- Loop Guard

---

## Plug-and-Play

A adoção Plug-and-Play atual é intencionalmente mínima.

O projeto consumidor **não precisa copiar**:

- source da OAEM
- catálogo completo de Skills
- adapters
- documentação OAEM
- testes OAEM

A OAEM permanece como componente externo, com footprint mínimo no repositório consumidor.

---

## Adaptive Intent Normalization (AIN)

A **Adaptive Intent Normalization** funciona automaticamente.

O usuário não precisa pedir explicitamente para “normalizar” a entrada.

Exemplos de entrada natural:

- `continue`
- `pegue o próximo item`
- `corrija isso e valide`
- `analise se isso vale a pena`

A OAEM aplica **estrutura proporcional**, seguindo o princípio de:

**estrutura mínima suficiente**

### Níveis de operação

- **Nível 0** → direto
- **Nível 1** → normalização leve
- **Nível 2** → contrato estruturado

### Limite da AIN

AIN **não pode alterar a intenção humana**.

Ela não deve:

- inventar autorização;
- ampliar escopo sem necessidade;
- transformar análise em implementação;
- transformar teste em refatoração;
- alterar autoridade canônica.

---

## Experience Layer

A **Experience Layer** documenta e reaproveita experiência validada.

Ela cobre, de forma canônica:

- persistência entre sessões;
- recuperação de experiência relevante;
- contradição/invalidação;
- autoridade canônica superior;
- isolamento por projeto.

---

## Loop Guard

O **Loop Guard** protege a execução contra repetição improdutiva.

Comportamento canônico:

- identifica falhas equivalentes repetidas;
- distingue retry produtivo;
- detecta stuck loop;
- fornece redirect advisory limitado;
- não cria Human Boundary automaticamente;
- não modifica estado canônico;
- pode ser desativado.

---

## Testes canônicos

A suíte canônica vive em:

```text
tests/
├── test_adoption.py
├── test_experience.py
├── test_extended_loop_guard.py
├── test_intent.py
├── test_loop_guard.py
├── test_method_only.py
└── test_project_isolation.py
```

Comando canônico de validação:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

---

## Estrutura atual relevante do repositório

```text
toolkit/
tests/
docs/
skills/
conformance/
assets/
README.md
README.pt-BR.md
CHANGELOG.md
ROADMAP.md
SECURITY.md
CONTRIBUTING.md
CODE_OF_CONDUCT.md
LICENSE
THIRD_PARTY_NOTICES.md
```

---

## Maturidade atual

A OAEM não deve ser descrita como “apenas fundação experimental”.

O estado atual é:

- pronta para uso real;
- ainda anterior a uma declaração formal de 1.0/GA;
- com arquitetura canônica estabilizada para adoção prática.

---

## Onde estão as instruções completas?

Autoridades documentais atuais:

- **Entrada / visão geral:** `README.pt-BR.md` e `README.md`
- **Primeiros passos:** `docs/pt-BR/getting-started.md`
- **Method:** `docs/pt-BR/methodology.md`
- **Governança:** `docs/pt-BR/governance.md`
- **Proveniência / autor:** `docs/pt-BR/inspirations-and-author.md`
- **Conformidade e cenários:** `conformance/README.md`

---

## Proveniência

A OAEM mantém proveniência clara e centralizada.

### Ralph

- inspiração
- sem runtime
- sem código incorporado
- sem dependência

### Microsoft TokenEconomizer

- referência/inspiração
- sem código incorporado
- sem dependência
- Experience Layer e Loop Guard são implementações OAEM-native

A OAEM também reconhece influências legítimas como:

- GitHub Spec Kit
- Skills for Real Engineers

---

## Governança, segurança e contribuição

- Governança: `docs/pt-BR/governance.md`
- Segurança: `SECURITY.md`
- Contribuição: `CONTRIBUTING.md`
- Histórico de mudanças: `CHANGELOG.md`
- Roadmap: `ROADMAP.md`

---

## Licença

Licença MIT — veja `LICENSE`.
