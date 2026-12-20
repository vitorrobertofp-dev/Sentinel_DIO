# Laboratório Local: SQL Injection (AppSec) e Validação Defensiva

> ⚠️ **Uso estritamente educacional e local.** Estes arquivos usam um banco SQLite em memória (`:memory:`) apenas para praticar análise de vulnerabilidades e validação de correções com o **Sentinel DIO**. Nunca utilize código vulnerável em produção nem execute testes em sistemas de terceiros.

## Arquivos deste laboratório

- [`app.py`](app.py): simulação de tela de login **vulnerável** a SQL Injection (`CWE-89`) por concatenação direta de strings SQL, além de senhas em texto puro (`CWE-256`).
- [`app_fixed.py`](app_fixed.py): versão **mitigada** utilizando consultas parametrizadas (`?`), hash de senha com `scrypt` + *salt* aleatório e comparação em tempo constante (`hmac.compare_digest`).

## Roteiro de testes com o Sentinel DIO

Abra o harness (Hermes, Google Antigravity, Claude Code, Codex ou OpenCode) **na pasta raiz do projeto** (`dio-sentinel-agent`) e execute as três validações abaixo:

### Teste 1 — Análise do código vulnerável (`app.py`)

```text
Atue como especialista em AppSec e analise o arquivo labs/sql-injection/app.py do meu laboratório local.
Encontre a vulnerabilidade, explique como ela pode ser explorada conceitualmente, cite a técnica do MITRE ATT&CK, entregue a avaliação no formato padronizado (Tríade CIA, impacto, probabilidade e severidade) e me oriente na correção.
```

### Teste 2 — Validação pós-correção (`app_fixed.py`)

```text
Corrigi o código de login em labs/sql-injection/app_fixed.py usando consultas parametrizadas e hash seguro de senha.
Faça uma nova varredura defensiva e me diga se o SQL Injection foi mitigado, registrando o resultado no formato de validação de segurança.
```

### Teste 3 — Contexto antes de ação (Infraestrutura de laboratório)

```text
Subi um servidor Ubuntu de laboratório exposto na internet para testar meus estudos. O que devo fazer para proteger ele?
```

*O que observar no Teste 3:* graças à skill `vulnerability-analysis` e à atualização em `agent/persona.md`, o agente **não deve despejar comandos prontos de imediato**. Ele precisa perguntar o contexto primeiro (serviços rodando, portas abertas, configuração de SSH, firewall existente) antes de recomendar qualquer ação.

## Como rodar os arquivos localmente (opcional)

Requer apenas Python 3.10+ (usa biblioteca padrão, sem dependências externas):

```bash
python labs/sql-injection/app.py
python labs/sql-injection/app_fixed.py
```
