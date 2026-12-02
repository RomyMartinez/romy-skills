---
name: specdd-linear
description: Publique ou sincronize features, tarefas e progresso SpecDD no Linear, com dependências e prevenção de duplicatas. Use para publicação ou atualização solicitada pelo usuário ou autorizada pelas regras do projeto.
---

# SpecDD Linear

Conecte os documentos do repositório ao acompanhamento no Linear. O planejamento descreve escopo e aceitação; o Linear acompanha a execução. Não implemente código, reescreva requisitos nem interprete uma atualização de status como autorização de execução.

## 1. Identifique ação, autorização e destino

Leia `AGENTS.md`, instruções locais e a convenção de integração. Identifique se o pedido é **publicar**, **atualizar progresso** ou **consultar/reconciliar** e quais documentos/itens estão no escopo. Uma solicitação explícita autoriza essa ação; uma regra permanente aplicável pode autorizar publicação/atualização recorrente. Não peça a mesma confirmação novamente quando ação e destino já estiverem autorizados.

Uma discussão de ideia, um pedido de planejamento ou seleção implícita desta skill não autorizam por si só escrita externa. Sem autorização de publicação/atualização, faça a análise e proponha o conteúdo sem escrever no Linear. Planejamentos com decisões bloqueantes permanecem locais por padrão; publicar rascunhos é possível quando solicitado, com pendências explícitas e sem indicar prontidão.

Verifique a conexão e as capacidades disponíveis do Linear usando ferramentas do ambiente, sem presumir nomes de APIs ou métodos. Se não houver conexão, use descoberta de plugins quando disponível e explique a ação necessária; continue a preparação local. Não peça tokens no chat, altere permissões ou instale um servidor MCP por conta própria.

Resolva workspace, time e Project pelo pedido, regras e mapas existentes. Consulte os objetos remotos reais e seus identificadores. Se houver ambiguidade, pergunte antes de escrever; não escolha o primeiro resultado silenciosamente. Não crie um Project novo apenas porque o destino não foi encontrado. Criação de Project precisa fazer parte do pedido ou regra aplicável e ter nome/time suficientemente definidos.

## 2. Reconcilie documentos e itens existentes

Leia SPEC/proposta arquitetural, plano, tarefas e registros de execução/revisão pertinentes. Valide IDs e dependências antes de publicá-los. Consulte `linear.md` na pasta do planejamento ou o mapa equivalente adotado pelo projeto.

A identidade de uma tarefa é **repositório + caminho da feature/proposta + ID local**, não apenas `T-001`. Use identificação estável do repositório quando conhecida; não invente URL pública ou UUID. Busque primeiro os IDs mapeados e confirme time/projeto e correspondência de escopo. Mapas antigos e títulos iguais não são prova de identidade.

Se não houver mapa, consulte os itens candidatos no destino, seguindo paginação quando necessário, e compare referências/escopo antes de criar. Se houver mais de um candidato plausível, esclareça. Não conclua que o item inexiste a partir de uma busca parcial. Se a ferramenta não permitir uma busca adequada, exponha o limite e obtenha a identificação necessária.

Reconcilie mudanças nos documentos e no Linear. Preserve decisões humanas sobre prioridade, prazo, responsável, status e escopo. Não sobrescreva divergências substantivas silenciosamente. Atualize somente os campos cobertos pela ação autorizada; evite reescrever descrições inteiras quando uma edição localizada basta.

## 3. Mapeie e publique o escopo autorizado

Use as convenções do projeto; na ausência delas:

- **Project:** entrega ou objetivo maior.
- **Feature comum:** issue principal com problema, objetivo, escopo, ACs e referência à SPEC.
- **Tarefa:** sub-issue com ID contextualizado, descrição, área, dependências, saída, critério de conclusão e ACs relacionados.
- **Etapas relevantes:** milestones somente quando úteis e suportados.
- **Reestruturação extensa:** pode ser Project próprio quando isso estiver autorizado e justificado.

Crie ou atualize primeiro os itens pais, depois as tarefas, depois relações que dependem dos IDs remotos. Consultas podem ser paralelas quando independentes; mutações com dependência precisam ser sequenciais. Reutilize itens correspondentes e compare o conteúdo antes de atualizar. Não crie labels, responsáveis, prazos ou milestones extras sem necessidade e autorização aplicável.

Descubra as capacidades da integração para sub-issues e bloqueios. Se uma relação não for suportada, registre IDs/referências na descrição e a relação pendente, sem afirmar que ela foi criada nativamente. Uma dependência A → B no plano significa que B aguarda A; confira a direção da relação na ferramenta antes de escrever.

Referencie documentos por URLs reais quando houver fonte acessível. Caso contrário, identifique caminhos como locais e inclua conteúdo suficiente na issue; não publique links fictícios. Não envie segredos, prompts com credenciais ou conteúdo do repositório fora do escopo autorizado.

## 4. Atualize progresso com evidências

Consulte os status reais do time e faça o mapeamento sem inventar nomes. Preserve estado humano e mudanças concorrentes; releia o item antes de uma atualização quando houver risco de estado obsoleto. Não reabra automaticamente tarefas concluídas se os documentos divergirem: investigue a discrepância.

- Planejada não significa em execução.
- Código implementado não significa validado.
- Tarefa concluída exige seu critério de conclusão e verificações obrigatórias.
- Feature concluída exige seus ACs, integração e revisão quando exigida pelo projeto; sub-issues fechadas não bastam.

Use `implementation.md`, `review.md`, código e resultados como evidência, com data/revisão e limitações. Não faça uma auditoria completa para cada atualização pontual, mas confirme o suporte ao estado que está publicando. Falha ou ausência de teste relevante deve permanecer explícita.

Atualizações de progresso podem ser feitas durante uma execução autorizada pelas regras do projeto. Esta skill não cria monitor ou sincronização contínua em segundo plano; acompanhamentos recorrentes exigem um mecanismo explicitamente solicitado e configurado à parte.

## 5. Registre identidade e operações parciais

Crie ou atualize `linear.md` na pasta do planejamento, usando [o modelo](assets/linear.md), ou o equivalente do projeto. Registre destino, IDs reais, URLs, identidade local, operação verificada, evidência/limitações e pendências. Atualize o mapa após cada criação confirmada para facilitar retomada; não espere todas as operações terminarem.

Para falha, timeout ou resultado incerto de uma criação, consulte o destino antes de tentar novamente. Se não for possível determinar se a criação ocorreu, registre a incerteza e pare novas tentativas daquele item; continue operações independentes seguras. Não apague itens criados para simular atomicidade. Falhas externas não anulam documentos locais.

Verifique o retorno das mutações e releia os campos/relações relevantes quando a resposta não comprovar seu estado. Registre separadamente tarefas publicadas, relações pendentes e updates malsucedidos. Em uma execução repetida com os mesmos documentos, reutilize o mapa e os itens existentes; não gere duplicatas nem repita comentários sem conteúdo novo.

## 6. Entregue o estado confirmado

Apresente links reais dos itens criados/atualizados, o mapa local e pendências. Não declare conexão, criação ou sincronização concluída sem confirmação. Informe claramente quando o resultado foi apenas preparado localmente.

Limite as alterações locais ao mapa e aos registros de sincronização adotados pelo projeto. Não mude AGENTS, configuração ou planejamento para resolver um problema de publicação sem pedido correspondente. Encerre sem iniciar implementação ou outro workflow automaticamente.
