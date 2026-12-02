# Tarefas — {{nome-da-feature}}

> Modelo: são tarefas futuras, não executadas. Remova marcadores e exemplos sem uso. Um item não bloqueado não significa autorização para implementá-lo.

## Referências e convenção

- [SPEC](spec.md) e [plano](plan.md).
- `depende_de`: IDs de tarefas que precisam terminar antes desta tarefa.
- `bloqueado_por`: questões, decisões, conflitos ou dependências externas com condição explícita de liberação.
- Execução: sequential-by-default; parallel-by-evidence.

## Catálogo de tarefas

Repita a ficha abaixo para cada resultado revisável:

### {{T-001}} — {{resultado da tarefa}}

- **Descrição:** {{trabalho futuro e resultado}}.
- **Área responsável:** {{componente real ou investigação/decisão pertinente}}.
- **Estado de planejamento:** {{proposta sem bloqueio identificado | bloqueada}}.
- **Depende de:** {{lista de IDs ou []}}.
- **Bloqueada por:** {{Q/D/EXT/CON ou nenhuma; condição de liberação}}.
- **Condições de entrada:** {{artefatos e contratos necessários}}.
- **Leituras/contexto mínimo:** {{instruções aplicáveis, seções da SPEC/plano e fontes de código}}.
- **Arquivos/componentes esperados:** {{existentes ou novos propostos}}.
- **Limites de edição:** {{arquivos sob responsabilidade e interfaces a preservar}}.
- **Artefatos/saídas:** {{resultado esperado}}.
- **Critério de conclusão:** {{verificação objetiva do resultado}}.
- **Validação planejada:** {{cenários/comandos existentes ou proposta}}.
- **ACs relacionados:** {{ACs; para habilitadora, tarefas/requisitos que habilita}}.
- **Candidata à futura delegação:** {{sim/não e justificativa; não delegar agora}}.
- **Retorno esperado do executor:** {{resumo, arquivos alterados, evidências de validação e bloqueios}}.

## Grafo de dependências

| Tarefa | Depende de | Bloqueios externos/decisões | Justificativa das dependências |
| --- | --- | --- | --- |
| {{T}} | {{IDs ou []}} | {{IDs e condição de liberação}} | {{artefato necessário}} |

{{Uma aresta A → B significa que B depende da conclusão de A. Referências de tarefa devem existir e o grafo não pode conter ciclos.}}

## Ordem padrão sequencial

{{Ordem topológica com justificativa das restrições de recursos. Separe dependências funcionais de serialização por arquivos/ambiente compartilhados. Mostre onde os bloqueios interrompem a sequência.}}

## Paralelismo sustentado por evidência

{{Se nenhum grupo puder ser demonstrado, declare execução sequencial e o que falta investigar. Caso exista um grupo, preencha uma ficha para ele:}}

- **Grupo/tarefas:** {{IDs}}.
- **Condição de entrada:** {{predecessores concluídos e bloqueios resolvidos}}.
- **Independência no grafo:** {{ausência de dependências diretas/transitivas entre membros}}.
- **Contratos estabilizados:** {{contratos/decisões e evidências}}.
- **Propriedade de escrita:** {{arquivos por tarefa e ausência de concorrência}}.
- **Recursos compartilhados:** {{migrations, lockfiles, configuração, estado e ambientes; evidência de independência ou coordenação}}.
- **Validação independente:** {{por tarefa}}.
- **Integração posterior:** {{tarefa responsável que depende de todos os membros e valida o conjunto}}.

## Rastreabilidade

| AC confirmado | Tarefas que o atendem/validam | Cobertura e pendências |
| --- | --- | --- |
| {{AC}} | {{T-...}} | {{verificação ou bloqueio}} |

## Encerramento

{{Estado do planejamento e pendências restantes.}}

{{Use a frase aplicável: “Planejamento concluído. Implementação não iniciada.” ou “Rascunho de planejamento concluído com pendências. Implementação não iniciada.”}}
