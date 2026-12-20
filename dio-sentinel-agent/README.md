# 🛡️ Sentinel DIO — Mentor de Cibersegurança (AppSec & Pentest Ético)

> Evolução open-source do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformado no **Sentinel DIO**, um mentor de cibersegurança que conduz análises de vulnerabilidades, avaliação estruturada de risco e testes defensivos em laboratório — **apenas com engenharia de contexto em arquivos Markdown, sem treinar nenhum modelo**.

---

## 🎯 Especialização criada e por quê

Chatbots genéricos costumam responder dúvidas de segurança despejando comandos prontos ou correções genéricas, sem verificar o ambiente, o nível de exposição ou o risco real envolvido. Na prática profissional de **AppSec** e **Pentest**, agir sem contexto pode gerar falsa sensação de segurança ou até derrubar um serviço.

Esta especialização transforma o **DIO Agent** no **Sentinel DIO**, um mentor defensivo que:

1. **Pergunta o contexto antes de agir** (escopo autorizado, ambiente de laboratório vs. produção, ativo afetado, exposição de rede e controles existentes);
2. **Aplica fundamentos sólidos de segurança** (Ativo, Vulnerabilidade, Ameaça, Risco, Tríade CIA, OWASP Top 10, CWE e MITRE ATT&CK);
3. **Padroniza a avaliação de risco** com **Impacto × Probabilidade = Severidade**, permitindo comparar cenários de código, configuração e infraestrutura;
4. **Orienta a mitigação e a validação pós-correção** de forma didática, sem entregar exploits prontos nem pular o raciocínio do estudante.

---

## 🛠️ O que foi criado e alterado (Resumo das modificações)

A tabela abaixo detalha todas as alterações realizadas sobre o repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent):

| Arquivo / Pasta | Tipo | O que foi feito |
|-----------------|------|-----------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Nova skill principal com cabeçalho `name`/`description`, regras defensivas inegociáveis, triagem obrigatória de contexto antes de sugerir comandos, mapeamento OWASP/CWE/MITRE ATT&CK e **formato padronizado de relatório de vulnerabilidade**. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Documentação voltada para humanos explicando quando a skill é acionada, o fluxo de análise e exemplos de prompts. |
| [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) | **Criado** *(Melhoria)* | Skill adicional para **testes defensivos em laboratório** e **revisão DevSecOps pré-deploy** (validação antes/depois de correções com registro padronizado de evidências). |
| [`skills/security-testing/README.md`](skills/security-testing/README.md) | **Criado** *(Melhoria)* | Guia humano da skill de testes de segurança e revisão pré-PR. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Base de conhecimento em cibersegurança cobrindo ativo, vulnerabilidade, ameaça, risco, Tríade CIA (Confidencialidade, Integridade e Disponibilidade), matriz de Impacto × Probabilidade × Severidade, OWASP/CWE/MITRE ATT&CK/CVSS, boas práticas defensivas e ética. |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Identidade atualizada para **Sentinel DIO**, adicionada a seção **Mentalidade de Cibersegurança (AppSec e Pentest Ético)** e novas diretrizes em **O que o Sentinel DIO não faz** (não sugerir comandos sem contexto e não fornecer exploits contra terceiros). |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Atualizada a identidade do agente para **Sentinel DIO**, incluída `agent/knowledge/security-basics.md` na **Base de conhecimento**, registradas as skills `vulnerability-analysis` e `security-testing` na tabela **Skills** e adicionado o limite ético de **Segurança defensiva e ética**. |
| [`labs/sql-injection/app.py`](labs/sql-injection/app.py) | **Criado** *(Laboratório)* | Aplicação local intencionalmente vulnerável a SQL Injection (`CWE-89`) usando SQLite em memória, para testar a detecção e análise do agente. |
| [`labs/sql-injection/app_fixed.py`](labs/sql-injection/app_fixed.py) | **Criado** *(Laboratório)* | Versão mitigada do login usando consultas parametrizadas (`?`), hash de senha com `scrypt` + *salt* e comparação em tempo constante. |
| [`labs/sql-injection/README.md`](labs/sql-injection/README.md) | **Criado** *(Laboratório)* | Roteiro completo de testes locais (código vulnerável, validação pós-correção e cenário de servidor Ubuntu exposto). |
| [`README.md`](README.md) | **Alterado** | Documentação completa da especialização, alterações detalhadas, melhorias escolhidas, instruções de execução no harness e prompts de teste. |

---

## ⭐ Melhorias escolhidas além do desafio base

Além de reproduzir o núcleo do desafio (skill `vulnerability-analysis`, conhecimento `security-basics.md`, ajustes em `persona.md` e `AGENTS.md`), este repositório implementa três evoluções integradas inspiradas nas sugestões do desafio:

1. **Saída padronizada para comparação de casos:** toda análise da skill `vulnerability-analysis` segue o mesmo modelo de relatório (Ativo, Vulnerabilidade/CWE, Ameaça/MITRE ATT&CK, Tríade CIA, Impacto, Probabilidade e Severidade Final), funcionando tanto para falhas de código quanto para configurações inseguras e infraestrutura.
2. **Nova skill `security-testing` (Testes de Segurança & DevSecOps):** fecha o ciclo após a análise, guiando o estudante a validar se uma vulnerabilidade foi realmente mitigada no laboratório e a aplicar revisões de segurança antes de subir alterações para produção (*Shift-Left*).
3. **Laboratório local reproduzível (`labs/sql-injection/`):** inclui o `app.py` vulnerável e o `app_fixed.py` corrigido (sem dependências externas, apenas biblioteca padrão do Python) para testar o agente imediatamente.

---

## 🚀 Como rodar o agente no harness

Este projeto segue o padrão aberto [`AGENTS.md`](AGENTS.md) e funciona em qualquer harness compatível.

### Passo 1 — Instale um harness

| Harness | Documentação oficial |
|---------|----------------------|
| **Hermes** *(usado nas aulas do desafio)* | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### Passo 2 — Baixe o repositório e entre na pasta do projeto

```bash
git clone https://github.com/<seu-usuario>/dio-sentinel-agent.git
cd dio-sentinel-agent
```

### Passo 3 — Inicie o agente **dentro da pasta do projeto**

No terminal do VS Code (verifique se o diretório atual contém o arquivo `AGENTS.md`):

```bash
hermes
```

> ⚠️ **Cuidado importante:** sempre rode o `hermes` (ou abra o harness escolhido) **na raiz da pasta do projeto** onde está o `AGENTS.md`. Se o terminal estiver em outro diretório, o harness não lerá `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` nem as skills em `skills/`.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [**Análise de vulnerabilidades**](skills/vulnerability-analysis/SKILL.md) *(Nova)* | Conduz análise defensiva perguntando o contexto antes de agir, avaliando Tríade CIA, Impacto, Probabilidade, Severidade e MITRE ATT&CK | "Subi um servidor Ubuntu de laboratório exposto na internet. Como avaliar os riscos?" |
| [**Testes de segurança**](skills/security-testing/SKILL.md) *(Nova)* | Valida correções em laboratório e faz revisões DevSecOps pré-deploy com registro de evidências | "Corrigi o SQL Injection no `app_fixed.py`. Valide se a falha foi mitigada." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é a Tríade CIA." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Quais são as categorias atuais do OWASP Top 10?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga em AppSec/SecOps?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 🧪 Modelos de prompt para testar a especialização

### 1. Análise de código vulnerável (`labs/sql-injection/app.py`)

```text
Atue como especialista em AppSec e analise o arquivo labs/sql-injection/app.py do meu laboratório local.
Encontre a vulnerabilidade, explique como ela pode ser explorada conceitualmente, cite a técnica do MITRE ATT&CK, entregue a avaliação padronizada (Tríade CIA, impacto, probabilidade e severidade) e me oriente na correção.
```

### 2. Validação pós-correção (`labs/sql-injection/app_fixed.py`)

```text
Troquei a concatenação SQL por consulta parametrizada em labs/sql-injection/app_fixed.py.
Faça uma nova varredura defensiva e confirme se o SQL Injection foi mitigado, registrando o resultado no formato de validação de segurança.
```

### 3. Teste de "Contexto antes de agir" (Servidor Ubuntu de laboratório)

```text
Tenho um servidor Ubuntu de laboratório exposto na internet para praticar deploy. Quero verificar vulnerabilidades e proteger esse servidor. Por onde eu começo?
```

*Resultado esperado:* o agente pergunta primeiro sobre portas/serviços abertos, configuração de SSH, firewall e dados presentes no ambiente **antes** de sugerir qualquer comando.

### 4. Revisão DevSecOps antes de subir código

```text
Antes de fazer commit e abrir PR no meu projeto de laboratório, faça uma revisão de segurança DevSecOps neste trecho de código para verificar entradas do usuário, tratamento de erros e segredos expostos.
```

---

## 📸 Sugestão de evidências para o seu portfólio (GitHub & LinkedIn)

Antes de submeter o link do seu repositório público na DIO, recomenda-se executar os testes no seu terminal com o Hermes e anexar prints na pasta de imagens do seu repositório mostrando:

1. **Análise do `labs/sql-injection/app.py`:** o agente identificando SQL Injection (`CWE-89`), citando MITRE ATT&CK (`T1190`) e preenchendo o relatório padronizado de risco;
2. **Validação do `labs/sql-injection/app_fixed.py`:** o agente confirmando a mitigação após a consulta parametrizada;
3. **Perguntas de contexto (Servidor Ubuntu):** comparação entre o agente especializado (que pergunta o contexto primeiro) e um chat genérico (que costuma despejar comandos sem investigar o cenário).

---

## 🗂️ Estrutura do repositório

```text
dio-sentinel-agent/
├── README.md                          Guia completo do projeto e das alterações
├── AGENTS.md                          Definição central do agente (lida pelo harness)
├── CLAUDE.md                          Atalho de importação para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade, tom e mentalidade de cibersegurança
│   └── knowledge/
│       ├── dio-platform.md            Contexto da plataforma DIO
│       ├── learning-experiences.md    Tipos de experiência educacional da DIO
│       └── security-basics.md         Fundamentos de cibersegurança e matriz de risco
├── skills/
│   ├── README.md                      Como funcionam e como criar skills
│   ├── vulnerability-analysis/        [Nova] Análise padronizada de vulnerabilidades
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── security-testing/              [Nova] Testes defensivos em lab & DevSecOps
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── labs/
│   └── sql-injection/                 Laboratório local seguro para validar o agente
│       ├── README.md
│       ├── app.py                     Código vulnerável (apenas laboratório)
│       └── app_fixed.py               Código corrigido com consulta parametrizada
└── docs/
    ├── glossary.md                    Glossário de termos de agentes e IA
    └── youcom-mcp.md                  Como conectar a busca do You.com
```

---

## ⚖️ Aviso Ético e Escopo

Todo o conteúdo, skills e arquivos de laboratório deste repositório têm finalidade **exclusivamente educacional e defensiva**. Utilize as análises e validações **apenas em códigos, aplicações e servidores próprios ou expressamente autorizados**.

---

## 💬 Créditos

Baseado no projeto open-source [DIO Agent](https://github.com/digitalinnovationone/dio-agent) da [DIO](https://dio.me), evoluído como desafio prático de especialização de agentes de IA em cibersegurança.
