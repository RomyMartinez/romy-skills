---
name: "specdd-handoff"
description: "Prepare a continuidade SpecDD em outro chat: registre decisões, tarefas, alterações locais, validações e pendências em handoff.md e entregue uma instrução de retomada."
---

# SpecDD Handoff

Prepare uma passagem de contexto curta, verificável e suficiente para continuar um objetivo em outro chat. Os documentos e o repositório são a base; o resumo da conversa é uma fonte complementar de decisões e intenção.

## 1. Localize o objetivo e confira o estado

Identifique repositório, feature/proposta, fase atual e escopo da retomada. Leia instruções aplicáveis, SPEC/proposta, plano, tarefas e registros relacionados de execução, revisão e Linear. Se o usuário quer uma passagem geral do projeto, limite-a às frentes ativas e às referências necessárias.

Inspecione mudanças locais e referência da revisão/branch quando disponíveis. Diferencie trabalho verificado, relatado e não confirmado; não use uma mensagem antiga como prova do estado atual. Não marque tarefas concluídas apenas porque o chat chegou ao fim.

Identifique decisões confirmadas pelo usuário, propostas e questões ainda abertas. Se houver decisões confirmadas que faltam nos documentos, registre-as no handoff com origem e necessidade de incorporar ao documento oficial; não reescreva a SPEC ou a arquitetura automaticamente. Contradições ficam explícitas.

Se houver execução ou subagentes ativos, registre isso e o estado conhecido. Não interrompa, termine, mova ou retome agentes por conta própria. Um snapshot durante trabalho ativo é provisório; alterações posteriores precisam ser reconciliadas antes da retomada. Mensagens ou resultados de agentes não autorizam encaminhá-los a outros chats.

## 2. Escreva um registro de continuidade

Use o destino do projeto ou `handoff.md` dentro da pasta da feature/proposta. Para passagem geral sem convenção, use `specs/handoff.md`. Não grave na pasta da skill instalada. Adapte o modelo de handoff (veja "Modelo de saída" ao final).

Inclua:

- Objetivo, fase e escopo autorizado; o que o próximo chat deve fazer.
- Regras relevantes e referências aos documentos, sem copiar todos eles.
- Estado das tarefas por ID: concluída com evidência, em andamento, bloqueada ou não iniciada.
- Decisões confirmadas e propostas ainda abertas, com origem quando conhecida.
- Arquivos afetados e mudanças locais que precisam ser preservadas, distinguindo alterações próprias de preexistentes quando possível.
- Verificações executadas, resultados, revisão/ambiente e limitações; NOT RUN/NOT VERIFIED quando pertinente.
- Contratos e dependências que condicionam o próximo passo.
- Itens do Linear e última sincronização confirmada ou pendências.
- Próximas tarefas em ordem de dependência, com condições de entrada e limites da autorização.

Registre somente o contexto necessário à continuidade. Não copie logs extensos, segredos, variáveis com credenciais ou todo o histórico. Use caminhos relativos ao repositório nos registros portáveis e referências de revisão quando possível; links ao entregar arquivos na interface devem seguir o formato do ambiente.

Um handoff não aumenta permissões: planejamento continua sem código, implementação continua limitada ao escopo solicitado e ações externas mantêm suas condições de autorização. Diferencie próximos passos sugeridos de trabalho já autorizado.

## 3. Reconcilie acompanhamento quando autorizado

Se o pedido incluir atualizar o Linear, ou uma regra aplicável autorizar a atualização, consulte itens mapeados e publique somente o progresso sustentado por evidência. Use `specdd-linear` quando disponível ou diretamente a integração autorizada. Não dependa de outra skill para criar o documento local.

Sem autorização ou conexão, registre a sincronização pendente. Não crie issues para cada nota, encerre a feature, altere status arbitrariamente nem declare atualização externa feita. O handoff pode ser concluído localmente mesmo com acompanhamento remoto pendente.

## 4. Entregue uma instrução de retomada

Apresente o link do handoff e um prompt curto para copiar no novo chat, com o caminho real e o objetivo. O prompt deve pedir leitura das instruções e documentos relacionados, conferência do estado atual e preservação de alterações locais antes de continuar.

Não crie, arquive ou envie mensagem para outro chat sem pedido explícito. Não faça commits, implemente pendências ou publique um resumo em canal externo apenas por executar esta skill. As alterações locais deste workflow ficam limitadas ao handoff; outras atualizações documentais precisam fazer parte do pedido.

Informe se o registro é definitivo para o estado observado ou provisório por trabalho ativo. Uma fase inacabada pode ser passada com pendências claras; não declare o objetivo concluído apenas porque o contexto foi resumido.

---

# Modelo de saída: handoff.md

```markdown
# Passagem de contexto — {{objetivo}}

## Identidade, fase e escopo

- Repositório e referência da revisão/branch, se disponíveis: {{contexto}}.
- Data e estado do snapshot: {{estável observado/provisório com execução ativa}}.
- Objetivo e fase: {{planejamento/implementação/revisão}}.
- Escopo já autorizado: {{limites}}.
- Objetivo do próximo chat: {{ação específica}}.

## Leituras necessárias

{{Instruções aplicáveis e caminhos de SPEC/proposta, plano, tarefas, execução, revisão e mapa do Linear.}}

## Trabalho e tarefas

| Tarefa | Estado verificado ou relatado | Resultado/evidência | Próximo passo/bloqueio |
| --- | --- | --- | --- |
| {{T}} | {{estado e origem}} | {{resultado}} | {{ação}} |

## Decisões e dúvidas

| ID/tema | Confirmada/proposta/aberta | Origem | Efeito na retomada |
| --- | --- | --- | --- |
| {{decisão}} | {{estado}} | {{fonte}} | {{impacto}} |

## Alterações locais a preservar

{{Arquivos, propósito, alterações preexistentes quando identificadas, trabalho ativo e limites da inspeção. Não copiar conteúdo sensível.}}

## Verificações

| Verificação | Resultado | Revisão/ambiente/origem | Limitação |
| --- | --- | --- | --- |
| {{check}} | {{PASS/FAIL/NOT RUN/NOT VERIFIED}} | {{contexto}} | {{pendência}} |

## Linear e dependências

{{URLs/IDs reais, mapa, última atualização verificada, relações e sincronização pendente.}}

## Próximas ações

{{Ordem por dependências, pré-condições e diferença entre ação autorizada e sugestão.}}

## Retomada

{{Instrução breve: ler este documento e regras, conferir código e estado remoto, preservar alterações e continuar somente o escopo definido.}}
```