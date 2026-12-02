# Proposta arquitetural — {{nome}}

> Modelo de saída: substitua marcadores por conteúdo sustentado ou por não aplicação/pendência justificada. Esta proposta não substitui automaticamente a arquitetura vigente.

## Contexto e estado

- Modo: {{reestruturação/fundação inicial/misto}}.
- Estado: {{rascunho com pendências/pronto para revisão}}.
- Solicitação, escolhas e restrições confirmadas: {{síntese}}.
- Repositório/áreas e referência da revisão quando disponível: {{contexto}}.
- Instruções, constitution, arquitetura e ADRs aplicáveis: {{fontes ou ausências}}.

## Problema, objetivos e critérios de sucesso

| Objetivo | Origem | Resultado pretendido | AC verificável |
| --- | --- | --- | --- |
| {{OBJ-001}} | {{usuário/regra e fonte}} | {{resultado}} | {{AC-001 e condição observável}} |

## Arquitetura atual e evidências

| Componente/fluxo | Responsabilidade e dependências atuais | Evidência | Limitação da descoberta |
| --- | --- | --- | --- |
| {{componente}} | {{comportamento}} | {{caminho/símbolo/seção}} | {{limite}} |

{{Distinguir documentação e implementação. Para projeto vazio, descrever o inventário real sem preencher uma arquitetura fictícia.}}

## Restrições, invariantes e fora de escopo

{{Comportamentos e contratos a preservar, restrições confirmadas, escolhas obrigatórias e capacidades fora desta proposta. Identificar mudanças de comportamento solicitadas separadamente.}}

## Alternativas e recomendação

| Alternativa | Adequação aos objetivos | Custos/complexidade | Riscos | Evidências e incertezas |
| --- | --- | --- | --- | --- |
| {{alternativa plausível}} | {{benefícios e limites}} | {{trade-offs fundamentados}} | {{riscos}} | {{fontes ou pendências}} |

{{Recomendação com justificativa. Considerar mudança menor/manutenção do estado atual na reestruturação ou fundação mais simples, respeitando escolhas explícitas.}}

## Arquitetura alvo proposta

| Componente | Existente/modificado/novo/remoção candidata | Responsabilidade | Dependências permitidas | Objetivos relacionados |
| --- | --- | --- | --- | --- |
| {{componente}} | {{estado}} | {{fronteira}} | {{direção de chamadas}} | {{OBJ}} |

{{Fluxo representativo de ponta a ponta; diagrama somente quando ajudar.}}

## Contratos e fronteiras de confiança

| Contrato | Produtor/consumidor | Entradas/saídas e erros | Identidade/autorização, se pertinente | Compatibilidade/falhas | Estado |
| --- | --- | --- | --- | --- | --- |
| {{existente ou proposto}} | {{componentes}} | {{definido ou pendente}} | {{responsabilidades}} | {{efeito}} | {{D/Q}} |

## Propriedade e evolução dos dados

{{Leitores, escritores, invariantes, consistência e responsável por migrations quando houver dados afetados. Incertezas ficam explícitas.}}

## Entrega e operação afetadas

{{Infraestrutura, implantação e observabilidade necessárias à mudança, ou justificativa de não aplicação.}}

## Decisões, ambiguidades, conflitos e dependências externas

| ID/tipo | Item e origem | Estado | Impacto/itens afetados | Bloqueante? Por quê? | Responsável e condição de resolução |
| --- | --- | --- | --- | --- | --- |
| {{D/Q/CON/EXT}} | {{descrição e evidência}} | {{aberto/proposto/confirmado}} | {{IDs}} | {{justificativa}} | {{conhecido ou não definido}} |

## Riscos

| ID | Risco e evidência | Impacto | Mitigação proposta | Pendência relacionada |
| --- | --- | --- | --- | --- |
| {{RISK-001}} | {{risco}} | {{consequência}} | {{ação proporcional}} | {{IDs ou nenhuma}} |

## Próxima etapa planejada

{{Síntese da transição/fundação. Referenciar plan.md e tasks.md. Implementação não iniciada.}}
