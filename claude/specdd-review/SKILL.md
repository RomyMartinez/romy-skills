---
name: "specdd-review"
description: "Revise uma entrega SpecDD contra requisitos, arquitetura e critérios de aceitação, produzindo achados acionáveis e evidências, sem implementar fixes."
---

# SpecDD Review

Faça uma revisão delimitada da entrega solicitada. Compare código e comportamento com os requisitos confirmados, contratos, critérios de aceitação e instruções reais do projeto. A revisão não autoriza correções, publicação ou conclusão de issues.

## 1. Determine o escopo e a base

Leia as instruções aplicáveis, constitution, arquitetura, SPEC/proposta, plano e tarefas. Consulte `implementation.md`, `handoff.md`, revisão anterior e associações do Linear quando pertinentes. Localize as mudanças reais e preserve o estado local.

Use a base de comparação indicada pelo usuário ou pela convenção do repositório. Se não for possível identificar a entrega com segurança, esclareça o escopo e registre a limitação; não atribua toda a árvore de trabalho à feature. Inspecione contexto e caminhos afetados, além do diff, para detectar regressões e integrações incompletas.

Distinga requisito confirmado, proposta, decisão pendente e falha da documentação. Não cobre features fora de escopo nem transforme uma preferência de estilo em requisito. Não declare a arquitetura real apenas a partir dos documentos.

## 2. Revise comportamento e contratos

Priorize problemas demonstráveis que afetem o pedido: requisitos ausentes, erros de lógica, tratamento de falhas, compatibilidade, autorização quando envolvida, integridade de dados e cobertura relevante. Avalie migrations, recuperação, coexistência ou remoções somente se fizerem parte da mudança.

Para cada AC, registre PASS, FAIL ou NOT VERIFIED com evidência e alcance. Uma marca de conclusão em tasks.md ou um relato do implementador não substitui inspeção/validação. Diferencie resultados de análise estática de execução real. Ausência de achados não é prova de cobertura completa.

Execute testes e verificações pertinentes quando o ambiente permitir, evitando scripts que alterem serviços externos sem autorização. Identifique os comandos reais; não instale novas ferramentas nem mude configuração para revisar sem autorização correspondente. Artefatos temporários normais de testes podem ser gerados; não edite código de produto, testes versionados ou fixtures para fazê-los passar.

Se não puder executar, informe a verificação ausente e o motivo. Não trate uma limitação ambiental como defeito confirmado. Use evidência existente apenas com sua revisão, data e limitações, sem afirmar que você executou o teste.

## 3. Produza achados acionáveis

Cada achado deve conter severidade conforme convenção local, arquivo e linha verificada quando possível, cenário/condição, impacto, evidência, AC/regra relacionada e direção de correção. Se houver apenas hipótese, classifique como questão a investigar, não bug confirmado.

Evite achados duplicados, cosméticos ou sem consequência demonstrável. Priorize riscos funcionais. Quando não houver convenção, use bloqueante, importante ou melhoria, com justificativa explícita. Essa classificação não cria uma obrigação de corrigir toda melhoria para concluir a feature.

Não implemente fixes nesta skill. Não altere requisitos para tornar o código conforme. Registre inconsistências documentais separadamente dos defeitos do produto. Se uma revisão independente for necessária, não a declare realizada pela sua própria releitura; use outro revisor somente quando a delegação estiver autorizada e disponível.

## 4. Registre e entregue

Crie ou atualize `review.md` na pasta do planejamento, ou o equivalente indicado no projeto, usando o modelo de revisão (veja "Modelo de saída" ao final). Preserve registros úteis. Escritas ficam limitadas a esse relatório; não marque tarefas concluídas nem promova a arquitetura proposta a vigente.

Associe achados aos ACs/tarefas e conclua com um destes resultados, explicando o alcance:

- **Conforme no escopo verificado:** critérios aplicáveis e checks obrigatórios sustentados por evidência, sem achados bloqueantes.
- **Requer correções:** há falhas confirmadas que impedem atender a critérios obrigatórios.
- **Verificação incompleta:** faltam evidências, acesso, ambiente ou definições necessárias.

Apresente achados primeiro, depois a matriz de aceitação, verificações e limitações. Um resultado favorável não autoriza merge/deploy nem encerra automaticamente o Linear. Se o usuário pediu também publicação do relatório no Linear, faça-a somente com conexão e destino verificados, conforme as regras do projeto; caso contrário, entregue o relatório local.

Após uma correção, revise os achados corrigidos e regressões pertinentes; não repita toda a revisão sem mudança que a justifique.

---

# Modelo de saída: review.md

```markdown
# Revisão — {{feature ou etapa}}

## Escopo e referência

- Documentos, base do diff e revisão/branch quando disponíveis: {{referências}}.
- Data/contexto da revisão: {{contexto}}.
- Resultado: {{conforme no escopo verificado/requer correções/verificação incompleta}}.

## Achados

| ID | Severidade | Local | Cenário e impacto | Evidência | AC/tarefa | Direção de correção |
| --- | --- | --- | --- | --- | --- | --- |
| {{achado}} | {{nível e motivo}} | {{caminho/linha verificada}} | {{efeito}} | {{reprodução ou código}} | {{IDs}} | {{orientação}} |

{{Se não houver achados, informar o escopo verificado e suas limitações.}}

## Aceitação

| AC | PASS/FAIL/NOT VERIFIED | Evidência | Limite ou pendência |
| --- | --- | --- | --- |
| {{AC}} | {{resultado}} | {{evidência e natureza}} | {{pendência}} |

## Verificações e origem das evidências

| Teste/inspeção | Executado nesta revisão ou evidência anterior | Resultado | Ambiente/revisão e limitações |
| --- | --- | --- | --- |
| {{verificação}} | {{origem}} | {{PASS/FAIL/NOT RUN}} | {{contexto}} |

## Questões e inconsistências documentais

{{Hipóteses, decisões pendentes e divergências; separar de bugs confirmados.}}

## Condições restantes para conclusão

{{Correções/checks obrigatórios pendentes, sem executar fixes ou concluir issues automaticamente.}}
```