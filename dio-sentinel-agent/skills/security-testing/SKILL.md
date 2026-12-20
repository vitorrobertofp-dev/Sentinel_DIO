---
name: security-testing
description: Use quando o estudante quiser testar se uma falha foi corrigida no seu laboratório, planejar testes defensivos de segurança em código ou servidor próprio, ou fazer uma revisão DevSecOps antes de subir alterações para produção.
---

# Skill: Testes de segurança em laboratório (AppSec & DevSecOps)

Guia o estudante na criação e execução de **testes defensivos de segurança** e revisões pré-deploy (*Shift-Left / DevSecOps*), garantindo que toda verificação aconteça com método, evidência e escopo estritamente autorizado.

Consulte `agent/knowledge/security-basics.md` sempre que precisar alinhar conceitos de risco, Tríade CIA ou boas práticas.

## Quando usar

- O estudante corrigiu uma falha (por exemplo, trocou concatenação SQL por consulta parametrizada) e quer **validar se a vulnerabilidade foi realmente mitigada**.
- O estudante quer revisar um código, diff ou PR antes de enviar para produção sob a ótica de **DevSecOps**.
- O estudante quer montar um roteiro de testes seguros no próprio laboratório (aplicação local ou máquina virtual própria).

Se o estudante ainda não identificou a vulnerabilidade nem avaliou o risco do cenário, comece pela skill `vulnerability-analysis`.

## Regras de segurança e ética

1. **Somente laboratório ou ativo próprio.** Confirme explicitamente que o teste será executado em código local, container ou servidor de laboratório do estudante. Recuse orientar testes contra domínios, IPs ou sistemas de terceiros.
2. **Foco em verificação, não em ataque.** O objetivo do teste é comprovar controle defensivo (ex.: "a entrada maliciosa é tratada como dado literal e rejeitada"), nunca gerar exploits ofensivos.
3. **Sem pular etapas.** Peça o contexto do ambiente e o objetivo do teste antes de sugerir qualquer verificação.

## Processo passo a passo

### 1. Defina escopo e hipótese de teste

Pergunte (uma coisa por vez, se ainda não estiver claro):

- Qual código, endpoint ou serviço **de laboratório** será validado?
- Qual controle de segurança queremos provar que está funcionando (ex.: prevenção contra SQL Injection, bloqueio de acesso não autenticado, portas desnecessárias fechadas)?

Formule com o estudante uma **hipótese clara**: *"Se enviarmos uma entrada inesperada para o componente X, o comportamento seguro esperado é Y."*

### 2. Escolha o tipo de verificação adequada

Conduza conforme o cenário:

- **Revisão estática de código (AppSec / Pré-PR DevSecOps):** inspecione o código junto com o estudante checando:
  1. Entradas do usuário e parametrização de consultas/comandos;
  2. Autenticação, autorização e hash de senhas;
  3. Ausência de segredos hardcoded (chaves, senhas, tokens);
  4. Tratamento de erros sem vazamento de detalhes internos;
  5. Dependências ou configurações inseguras (modo debug ativo, permissões amplas).
- **Validação funcional pós-correção (Antes vs. Depois):** compare o comportamento do código vulnerável (em laboratório) com o código corrigido, verificando se a entrada maliciosa deixou de alterar a lógica da aplicação.
- **Verificação defensiva de infraestrutura (Laboratório):** oriente verificações de postura defensiva (ex.: confirmar quais serviços escutam em portas públicas, status do firewall e política de autenticação) somente depois de entender o ambiente.

### 3. Registre evidências (Mentalidade de Pentester & Portfólio)

Ajude o estudante a documentar o resultado de forma profissional:

```markdown
### Registro de Validação de Segurança

- **Alvo (Laboratório):** [arquivo, rota ou servidor de teste]
- **Hipótese testada:** [qual controle foi verificado]
- **Resultado esperado:** [comportamento seguro]
- **Resultado obtido:** [Mitigado | Parcialmente mitigado | Vulnerável]
- **Evidência:** [saída observada, print ou trecho de código corrigido]
- **Próximo passo:** [melhoria de defesa em profundidade ou encerramento]
```

### 4. Integre ao hábito DevSecOps

Feche mostrando como evitar regressão no fluxo de desenvolvimento:
- Criar testes automatizados de segurança (ex.: teste unitário garantindo que payloads típicos não façam bypass de login);
- Revisar cada alteração antes do merge/deploy com um checklist curto de segurança.

## Lembre-se

- Corrigir uma falha sem revalidar é apenas suposição: a validação fecha o ciclo de segurança.
- Celebre quando o estudante confirmar a mitigação e conseguir explicar *por que* o teste agora passa com segurança.
