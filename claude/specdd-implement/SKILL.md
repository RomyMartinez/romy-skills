---
name: "specdd-implement"
description: "Execute um planejamento SpecDD de feature ou arquitetura, respeitando dependências e validando critérios de aceitação. Use quando a implementação for solicitada."
---

# SpecDD Implementation

Execute o escopo de implementação solicitado pelo usuário com base no repositório e no planejamento existente. Não presuma stack nem transforme um pedido de planejamento, revisão ou publicação em autorização de implementação.

## 1. Confirme o objetivo e reconcilie o estado

- Identifique o repositório, a feature/proposta e as tarefas solicitadas. A invocação explícita desta skill para implementar o plano autoriza a execução desse escopo; não peça novamente essa autorização sem um motivo concreto.
- Leia `AGENTS.md`, instruções dos ancestrais e áreas afetadas, constitution, arquitetura e decisões aplicáveis. Leia `spec.md` ou a proposta `architecture.md`, `plan.md` e `tasks.md`. Use os documentos indicados pelo usuário ou pelas convenções do projeto.
- Leia `handoff.md`, `implementation.md`, `review.md` e `linear.md` quando relacionados ao escopo. Verifique o código e as alterações locais: esses registros podem estar desatualizados. Preserve mudanças do usuário e não repita tarefas já verificadas como concluídas.
- Se o objetivo ou o destino forem ambíguos, esclareça a parte necessária e continue a investigação independente. Se não houver planejamento suficiente, indique os documentos ou decisões faltantes; não invente uma SPEC nem redesenhe o produto para preencher a lacuna.

Separe tarefas concluídas, executáveis e bloqueadas. Questões, contratos ou conflitos bloqueantes impedem somente as tarefas dependentes; avance nas partes independentes autorizadas. Divergências entre solicitação, SPEC e plano devem ser expostas e resolvidas antes das mudanças que dependem delas. Não trate a seleção automática da skill como autorização adicional.

## 2. Estabeleça a base e a ordem

Inspecione os componentes diretamente envolvidos. Identifique ferramentas e comandos existentes no repositório, sem inventar scripts. Faça as verificações de base pertinentes e proporcionais à mudança. Registre falhas preexistentes, dependências ausentes e verificações não executadas, para distinguir regressões de limitações do ambiente.

Siga o grafo de tarefas, as condições de entrada e os bloqueios do plano. Use ordem sequencial por padrão. Se o grafo tiver ciclo, referência inexistente ou contrato indefinido, corrija a inconsistência documental sustentada por evidência ou registre a decisão pendente; não execute uma ordem arbitrária.

Instalações e geração de artefatos necessárias seguem as permissões e instruções do ambiente. Não desative verificações ou amplie acesso para fazer a base parecer válida. Uma validação indisponível não prova falha do produto, mas também não prova sucesso.

## 3. Coordene delegação quando autorizada

Delegue somente quando o usuário ou instruções aplicáveis autorizarem subagentes e houver ferramentas disponíveis. Caso contrário, execute com um único agente. Use papéis, modelos, esforço e limites configurados no projeto. Se uma escolha explícita não estiver disponível, informe a limitação e esclareça a alternativa antes de substituí-la; não configure agentes novos ou altere a política nesta etapa.

Para cada delegação, forneça tarefa, resultado, instruções locais, leituras, contratos, dependências, arquivos permitidos, limites de edição, critérios de conclusão e evidências esperadas. O principal acompanha estado, resolve conflitos de propriedade e integra resultados. Relatos do subagente precisam de verificação; não equivalem automaticamente a aceitação da entrega.

Paralelismo exige evidência de ausência de dependência direta/transitiva, contratos definidos, propriedade de escrita sem conflito e recursos independentes ou coordenação explícita. Considere migrations, lockfiles, configuração, estado e ambientes compartilhados. Preserve limites menores do ambiente e reserve uma etapa de integração após os resultados. Escolha isolamento de edição conforme as regras do projeto e as necessidades reais de integração, sem alterar o contexto de trabalho do usuário inadvertidamente.

O agente principal concentra atualizações do Linear quando esse acompanhamento estiver autorizado. Subagentes não devem publicar estados concorrentes ou criar issues duplicadas.

## 4. Implemente unidades verificáveis

Para cada tarefa executável:

1. Confira entradas e releia o trecho de código antes de editar, especialmente após alterações de outro agente.
2. Faça as mudanças necessárias ao resultado planejado, usando as convenções reais. Evite refactors, ferramentas e dependências sem relação com o escopo.
3. Preserve contratos e comportamento fora do escopo. Se a descoberta exigir mudança relevante de requisito, contrato ou arquitetura, registre o impacto e esclareça a decisão; continue somente as partes independentes.
4. Adicione ou adapte testes quando necessários para demonstrar comportamento, regressões ou invariantes; evite testes que apenas reproduzem a implementação.
5. Execute as verificações pertinentes e registre comando, resultado, cenário, ambiente e limitações. Resolva falhas causadas pelas suas alterações.
6. Atualize o estado da tarefa somente após verificar seu critério de conclusão. Não substitua o conteúdo substantivo do planejamento para acomodar uma implementação divergente.

Para planos arquiteturais, respeite etapas de coexistência, evolução de dados, critérios de avanço e recuperação. Implementar código de migration não equivale a aplicar a migration em um serviço externo. Deploy, merge, operações destrutivas, alterações de dados externos e publicação exigem autorização que cubra essas ações; um pedido genérico para implementar não as inclui automaticamente. Não faça commits ou abra PRs sem instrução que cubra essas ações.

## 5. Valide a integração e registre o progresso

Verifique contratos entre componentes, regressões relevantes e os ACs aplicáveis. Resultados isolados não provam o fluxo integrado. Execute os checks exigidos pelas instruções do projeto e dimensione os adicionais conforme o impacto. Não repita ou amplie verificações que já passaram sem mudanças ou preocupações novas.

Registre o resultado em `implementation.md` na pasta do planejamento, ou no destino equivalente do projeto. Adapte o modelo de execução (veja "Modelo de saída" ao final). Preserve histórico útil e registros do usuário. Mantenha os IDs originais; datas e referência da revisão ajudam a limitar a validade das evidências.

Se o Linear estiver configurado e a atualização autorizada pelo usuário ou pelas regras aplicáveis, use a integração disponível ou o workflow `specdd-linear` quando instalado. Não dependa de outra skill para concluir o trabalho local. Consulte os itens mapeados antes de atualizar. Mapeie status aos estados reais do time, preserve responsáveis/prioridades e não conclua a feature sem seus ACs e checks obrigatórios. Uma falha na integração deixa sincronização pendente, não apaga a evidência local nem autoriza repetir criações sem consulta.

## 6. Encerre com evidências

Apresente o que foi implementado, tarefas/ACs atendidos, verificações realizadas, limitações e pendências. Distinga **implementado**, **validado**, **revisado** e **publicado/deployado**. Não declare DONE se faltarem critérios exigidos pelo projeto. Se revisão independente for obrigatória e não ocorreu, marque-a pendente.

Informe quais arquivos foram alterados e o estado confirmado do Linear quando pertinente. Não inicie outra feature ou etapa fora do pedido. Se o trabalho precisar continuar em outro chat, deixe registros suficientes para retomada; não crie um chat novo sem pedido explícito.

---

# Modelo de saída: implementation.md

```markdown
# Execução — {{feature ou etapa}}

> Substitua marcadores por evidências. Não confunda código presente com comportamento validado.

## Escopo e referência

- Solicitação autorizada: {{escopo}}.
- Planejamento: {{caminhos}}.
- Revisão/branch e data da verificação quando disponíveis: {{referências}}.
- Limitações da base: {{falhas preexistentes ou ambiente}}.

## Tarefas

| Tarefa | Estado | Arquivos/resultado | Critério de conclusão e evidência | Pendência |
| --- | --- | --- | --- | --- |
| {{T}} | {{não iniciada/em andamento/bloqueada/validada}} | {{resultado}} | {{verificação}} | {{ID ou nenhuma}} |

## Matriz de aceitação

| AC | Cenário | Evidência | Resultado | Limitação |
| --- | --- | --- | --- | --- |
| {{AC}} | {{cenário}} | {{teste/observação}} | {{PASS/FAIL/NOT RUN}} | {{motivo}} |

## Verificações

| Comando ou procedimento | Escopo/ambiente | Resultado | Observação |
| --- | --- | --- | --- |
| {{verificação}} | {{contexto}} | {{PASS/FAIL/NOT RUN}} | {{evidência ou impedimento}} |

## Integração, revisão e Linear

{{Resultado integrado, revisão realizada ou pendente, itens e estados remotos verificados ou sincronização pendente.}}

## Pendências e próximos passos autorizados

{{Bloqueios, decisões e tarefas restantes; indicar separadamente ações fora do escopo atual.}}
```