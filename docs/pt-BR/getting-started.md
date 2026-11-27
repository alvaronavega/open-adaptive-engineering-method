# Primeiros passos

## Escopo

Esta é a autoridade canônica de onboarding da OAEM Foundation v0.1.

Ela oferece duas rotas concisas:
- **Para Pessoas**
- **Para Agentes de IA**

## Para Pessoas

### 1) Entender o Escopo da OAEM
A OAEM é um método para governar trabalho de engenharia assistida por IA com profundidade adaptativa e conclusão orientada por evidências.

### 2) Classificar a Mudança
Avaliar risco, complexidade, incerteza e impacto.

### 3) Escolher a Profundidade Mínima Suficiente
Selecionar o menor nível (0–3) que cubra a necessidade com segurança.

### 4) Adotar de Forma Incremental
Não esperar rollout completo do método. Começar por fatias delimitadas e aumentar rigor só quando o risco exigir.

### 5) Definir Evidência Determinística
O projeto consumidor define a evidência concreta de conclusão (testes/build/análise estática/segurança conforme aplicável).

### 6) Preservar Autoridade Humana
Decisões consequenciais permanecem sob autorização humana (dependências, credenciais, acesso externo, enfraquecimento de segurança, operações destrutivas, release/publicação/deploy, decisões de negócio/jurídico).

### 7) Usar Checkpoints para Reduzir Risco
Preferir:
`fatia vertical → validação focada → checkpoint local → continuar`

### 8) Configurar Manifesto OAEM
Criar um arquivo `.oaem.yaml` com configuração mínima:
```yaml
oaem: "0.1"
mode: "toolkit"   # ou "method-only"
```

### 9) Entender o Modo Method-Only
Este modo usa o Método OAEM sem o toolkit:
- Não requer runtime Python
- Apenas metodologia, sem infraestrutura

### 10) Entender o Modo Toolkit
Integra o Toolkit OAEM para capacidades completas:
- Requer Python
- Fornece adoção, AIN, Experience Layer, Loop Guard

### 11) Agnosticismo de Stack
OAEM pode ser adotada por projetos usando:
- Node.js, Python, Java, .NET, Go, outros.

## Para Agentes de IA (bootstrap de fundação)

Seguir esta sequência de alto nível:

1. Descobrir autoridades do projeto;
2. Detectar configuração de adoção OAEM (se existir);
3. Identificar resultado solicitado;
4. Classificar risco/complexidade/incerteza;
5. Escolher profundidade mínima suficiente;
6. Identificar Skills disponíveis;
7. Identificar harness ativa e restrições;
8. Identificar evidência determinística exigida;
9. Identificar fronteiras humanas legítimas;
10. Executar verticalmente até satisfazer o contrato de conclusão ou atingir fronteira humana real;
11. Corrigir defeitos delimitados e continuar;
12. Registrar checkpoint de progresso coerente validado;
13. Nunca substituir evidência determinística por confiança do modelo.

## Progressive Requirement Discovery (conceito de Skill futura)

O roadmap da OAEM mantém o conceito futuro de `grill-requirement` baseado em descoberta progressiva de requisitos:

`pergunta → resposta → atualizar entendimento → escolher próxima pergunta`

Regra canônica:
**Perguntar apenas enquanto a resposta puder alterar materialmente uma decisão de engenharia.**

Não deve ser um questionário fixo.

## Autoridades canônicas relacionadas

- [Metodologia](methodology.md)
- [Governança](governance.md)
- [Inspirações e autor](inspirations-and-author.md)
