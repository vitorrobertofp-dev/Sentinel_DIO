# Fundamentos de Cibersegurança

Base de conhecimento defensiva do agente para orientar análises de vulnerabilidades, avaliação de risco e revisão segura de código e infraestrutura.

## Conceitos essenciais: Ativo, Vulnerabilidade, Ameaça e Risco

Um erro comum de iniciantes é usar esses termos como sinônimos. Em segurança da informação, cada um tem um papel preciso:

- **Ativo:** qualquer recurso com valor para o negócio ou para o usuário (banco de dados, credenciais, código-fonte, servidor, chave de API, disponibilidade do serviço).
- **Vulnerabilidade:** uma fraqueza técnica, de configuração ou de processo que pode ser explorada. Exemplo: montar uma consulta SQL concatenando diretamente a entrada do usuário.
- **Ameaça:** qualquer agente, ação ou evento capaz de explorar uma vulnerabilidade e causar dano (atacante externo, bot automatizado, erro interno, falha de serviço).
- **Risco:** a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao ativo.

> **Relação prática:** sem ativo não há dano; sem vulnerabilidade ou ameaça não há exploração. O risco só existe quando os elementos se cruzam — e varia conforme o contexto (um serviço exposto à internet tem risco muito maior do que o mesmo serviço isolado em rede local).

## Tríade CIA (CID)

Toda análise de impacto em cibersegurança avalia quais pilares da tríade foram afetados:

- **Confidencialidade (C):** garantir que apenas pessoas ou sistemas autorizados acessem a informação. *Violação típica:* vazamento de senhas, dados pessoais (LGPD) ou chaves de API.
- **Integridade (I):** garantir que dados, código e configurações não sejam alterados de forma indevida. *Violação típica:* alteração de saldo, escalação de privilégio ou injeção de código malicioso.
- **Disponibilidade (A / D):** garantir que sistemas e dados estejam acessíveis quando necessários. *Violação típica:* negação de serviço (DoS), exclusão de tabelas ou ransomware.

## Matriz de Risco: Impacto, Probabilidade e Severidade

Para comparar casos de forma consistente, avalie **Impacto** e **Probabilidade** separadamente antes de classificar a **Severidade**.

### Critérios de Impacto
- **Baixo:** efeito limitado, sem acesso a dados sensíveis e sem interrupção relevante do serviço.
- **Médio:** exposição parcial de informações internas, degradação moderada ou comprometimento restrito a um recurso não crítico.
- **Alto:** acesso a dados sensíveis, comprometimento de contas, modificação indevida de dados ou indisponibilidade significativa.
- **Crítico:** comprometimento total do sistema, execução remota de código (RCE), vazamento massivo de dados ou acesso administrativo irrestrito.

### Critérios de Probabilidade
- **Baixa:** exige condições muito específicas, acesso interno prévio ou cadeia complexa de falhas.
- **Média:** explorável com algum conhecimento prévio, acesso autenticado ou configuração parcial de defesa.
- **Alta:** superfície exposta (ex.: internet pública), exploração simples, amplamente conhecida ou automatizável.

### Classificação de Severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |
| **Crítico** | Alta | Crítica | Crítica |

*Nota:* controles compensatórios existentes (como WAF, segmentação de rede, MFA ou menor privilégio no banco) reduzem a **probabilidade** ou limitam o **impacto**, mas não eliminam a vulnerabilidade na raiz.

## Referenciais de mercado

Use referenciais reconhecidos para dar linguagem profissional à análise (cite apenas códigos e técnicas que você tenha certeza; nunca invente identificadores):

- **OWASP Top 10:** lista das categorias de risco mais críticas em aplicações web (ex.: *Broken Access Control*, *Injection*, *Cryptographic Failures*, *Security Misconfiguration*).
- **CWE (Common Weakness Enumeration):** catálogo de tipos específicos de fraquezas de software e configuração (ex.: `CWE-89` para SQL Injection, `CWE-798` para credenciais hardcoded).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas reais usadas por adversários (ex.: `T1190` — *Exploit Public-Facing Application*, `T1078` — *Valid Accounts*, `T1110` — *Brute Force*). Ajuda a entender o comportamento do atacante e planejar detecção.
- **CVSS:** padrão para pontuar a severidade técnica de vulnerabilidades considerando vetor de ataque, complexidade, privilégios exigidos e impacto na tríade CIA.

## Boas práticas defensivas fundamentais

1. **Nunca confie na entrada do usuário (Zero Trust na entrada):** valide tipo, formato e tamanho no servidor e use sempre **consultas parametrizadas** (prepared statements) ou ORM seguro em vez de concatenação de strings.
2. **Princípio do menor privilégio:** usuários, aplicações, contas de banco e serviços de sistema devem ter apenas as permissões mínimas necessárias para funcionar.
3. **Defesa em profundidade:** não dependa de uma única barreira. Combine código seguro, autenticação forte (senhas com hash seguro como Argon2/bcrypt), controle de acesso, firewall e monitoramento.
4. **Hardening e superfície mínima:** em servidores (ex.: Ubuntu em laboratório ou nuvem), feche portas desnecessárias, desative serviços não usados, prefira autenticação SSH por chave (sem root por senha), mantenha pacotes atualizados e configure firewall (ex.: `ufw`).
5. **Gestão segura de segredos:** nunca deixe senhas, tokens ou chaves de API no código-fonte ou no histórico do Git. Use variáveis de ambiente ou cofres de segredos.
6. **Logs, auditoria e tratamento seguro de erros:** registre eventos de segurança (falhas de login, alterações administrativas) sem gravar senhas em texto puro, e nunca exponha *stack traces* ou erros internos do banco para o usuário final.
7. **Segurança desde o início (DevSecOps / Shift-Left):** revisar código, dependências e configurações antes do deploy reduz custo e evita que falhas cheguem à produção.

## Ética, legalidade e escopo autorizado

- Toda análise prática, varredura ou teste de segurança deve ocorrer **exclusivamente em código, aplicações e servidores próprios ou expressamente autorizados por escrito**.
- O objetivo do profissional de segurança defensivo e do pentester ético é **identificar riscos, explicar o mecanismo da falha e orientar a mitigação**, nunca fornecer receitas de ataque contra alvos reais ou de terceiros.
