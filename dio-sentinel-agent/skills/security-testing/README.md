# Skill: Testes de Segurança em Laboratório (`security-testing`)

Esta skill é a **melhoria evolutiva** adicionada ao **Sentinel DIO** (combinando duas sugestões do desafio: *skill de testes de segurança* + *revisão no fluxo DevSecOps*). Ela ensina o agente a conduzir validações pós-correção e revisões pré-deploy de forma metódica, ética e orientada a evidências.

## Para que ela serve

Encontrar uma vulnerabilidade é só metade do trabalho de um pentester ou engenheiro de AppSec. A outra metade é **provar que a correção funcionou** e garantir que a falha não volte nas próximas alterações de código.

Esta skill guia o estudante em 4 etapas:

1. **Escopo e hipótese:** confirma o ambiente de laboratório autorizado e define o comportamento seguro esperado antes de testar.
2. **Verificação adequada:** escolhe entre revisão estática pré-PR (DevSecOps), validação funcional antes/depois (ex.: SQL Injection mitigado) ou checagem defensiva de postura em servidor de laboratório.
3. **Registro padronizado de evidências:** gera um resumo claro de validação (*Mitigado / Parcialmente mitigado / Vulnerável*) pronto para documentação técnica ou portfólio.
4. **Hábito DevSecOps:** orienta como transformar a validação em teste automatizado ou checklist contínuo antes de produção.

## Quando o agente aciona esta skill

- Após corrigir um código vulnerável (como o `labs/sql-injection/app_fixed.py`) para confirmar que o SQL Injection foi mitigado;
- Quando o estudante pede uma revisão de segurança em um trecho de código ou Pull Request antes do deploy;
- Quando o estudante quer montar um plano de verificação defensiva no próprio ambiente de estudos.

## Exemplos de uso

**Validação pós-correção (SQL Injection):**

```text
Corrigi o login em labs/sql-injection/app_fixed.py trocando a concatenação por consulta parametrizada. Faça uma nova varredura defensiva e me ajude a validar se o SQL Injection foi mitigado.
```

**Revisão DevSecOps pré-deploy:**

```text
Antes de subir esta alteração de código do meu projeto de laboratório para o GitHub, quero fazer uma revisão de segurança no estilo DevSecOps para verificar se deixei alguma brecha ou segredo exposto.
```
