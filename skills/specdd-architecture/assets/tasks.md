# Tarefas futuras — {{nome}}

> Modelo de saída: as tarefas não foram executadas. Ausência de bloqueios não autoriza implementação.

## Referências

- [Proposta arquitetural](architecture.md).
- [Plano de transição/fundação](plan.md).
- Política: sequential-by-default; parallel-by-evidence.

## Fichas de tarefas

Repita para cada resultado revisável:

### {{T-001}} — {{resultado}}

- **Descrição/área responsável:** {{trabalho e componente real}}.
- **Estado de planejamento:** {{proposta sem bloqueio identificado/bloqueada}}.
- **Depende de:** {{T-... ou []}}.
- **Bloqueada por:** {{Q/D/CON/EXT ou nenhuma; condição de liberação}}.
- **Condições de entrada:** {{artefatos e decisões necessários}}.
- **Leituras e contexto:** {{instruções, proposta, plano e fontes relevantes}}.
- **Arquivos/componentes esperados:** {{existentes/novos propostos}}.
- **Limites de edição e contratos:** {{propriedade e fronteiras}}.
- **Saída esperada:** {{resultado revisável}}.
- **Critério de conclusão:** {{verificação objetiva}}.
- **Validação futura:** {{cenários/comandos existentes ou propostos}}.
- **Objetivos/ACs:** {{IDs; habilitadoras apontam também tarefas habilitadas}}.
- **Delegação futura:** {{candidata e justificativa; não delegar agora}}.
- **Retorno do executor:** {{alterações, evidências de validação e bloqueios}}.

## Grafo de dependências

| Tarefa | Depende de | Bloqueios e condição de liberação | Justificativa |
| --- | --- | --- | --- |
| {{T}} | {{IDs ou []}} | {{IDs ou nenhum}} | {{resultado predecessor necessário}} |

{{A → B significa que A precisa terminar antes de B. Todas as referências devem existir e o grafo deve ser acíclico.}}

## Ordem padrão sequencial

{{Ordem topológica válida, com pontos bloqueados. Indicar separadamente a serialização por recurso compartilhado.}}

## Grupos paralelos, somente com evidência

{{Se não houver evidências, declarar sequência. Para cada grupo proposto, registrar:}}

- **Tarefas e pré-condições:** {{IDs e predecessores concluídos}}.
- **Independência:** {{ausência de dependência direta/transitiva}}.
- **Contratos definidos:** {{fontes e decisões}}.
- **Propriedade de escrita:** {{arquivos por tarefa, sem concorrência}}.
- **Recursos compartilhados:** {{migrations, lockfiles, configuração, estado, ambientes; independência ou coordenação}}.
- **Validação independente:** {{por tarefa}}.
- **Integração posterior:** {{tarefa que depende dos membros e verifica o conjunto}}.

## Rastreabilidade e encerramento

| Objetivo/AC | Tarefas e validações | Pendência |
| --- | --- | --- |
| {{OBJ/AC}} | {{T-...}} | {{ID ou nenhuma}} |

{{Estado do planejamento e decisões restantes.}}

{{Encerrar com: “Planejamento arquitetural concluído. Implementação e migração não iniciadas.” ou “Rascunho de planejamento arquitetural concluído com pendências. Implementação e migração não iniciadas.”}}
