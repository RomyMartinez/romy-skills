---
name: "plan-screen-with-ascii"
description: "Ajuda a Romy a esclarecer o objetivo de uma tela de app, propõe três direções em texto com ASCII e, após aprovação, gera os PNGs em mocks/. Use só quando ela pedir plan-screen-with-ascii."
---

# Plan Screen With ASCII

Auxilie o usuário a planejar uma tela para um aplicativo que está desenvolvendo e que seja visualmente atrativa.

## Background

O usuário é criador de conteúdo para redes sociais e cursos de programação e precisa da sua ajuda para planejar um app e uma tela para um aplicativo que está desenvolvendo. Ajude-o a criar uma **tela funcional** e a mais impactante visualmente possível, com animações, componentes de UI fora da caixa, gráficos, tabelas, elementos dissonantes, tecnológicos, tipografia única etc.

Ao desenvolver a ideia da tela, busque um dos dois pilares:

1. **Impacto visual** — cores, animações, efeitos, transições, 3D, backgrounds lindos, tipografia com presença, cards/superfícies com identidade — elementos que chamam muita atenção quando o app é visto em redes sociais.
2. **Funcionalidade fora da caixa** — uma forma diferente de resolver o problema proposto, seja por algum algoritmo ou IA nova embutida no projeto.

## Regras gerais

- Sempre que precisar perguntar algo, faça uma pergunta aberta em texto, que o usuário responde escrevendo. **Não use a ferramenta de perguntas de múltipla escolha (AskUserQuestion)** nem questionários de marcar — isso limita o usuário.
- Faça uma pergunta por vez.
- Seja sucinto nas colocações e perguntas — pouco verboso.

## Fluxo

### 1. Conversa e briefing

Primeiro compreenda o que o usuário deseja fazer. Qual o objetivo do app? Está clara a ideia dessa tela? Existe alguma ideia interessante que poderia aparecer ali e que ele está deixando passar?

O usuário pode fornecer uma página HTML, pasta, screenshot ou link de referência com designs que gostaria de incluir no app. Se isso ocorrer:

1. Abra e estude o layout (cores, componentes, o que chama atenção, background).
2. Garanta que está claro qual elemento chamou a atenção do usuário e que ele não abre mão de incluir. Se não estiver, pergunte.
3. Tire um screenshot da tela (se não tiver sido passado) com a ferramenta de navegador disponível e guarde o caminho do arquivo — essa referência volta na etapa 3 como base visual da imagem.

Converse até fechar: se o objetivo ainda não estiver 100% claro, pergunte até entender bem.

### 2. Três propostas de tela (texto)

Escreva **três propostas** da tela, cada uma com uma direção distinta, para dar ao usuário variações de como implementar. Para cada proposta, descreva:

- Uma frase curta sobre o que torna essa tela única.
- Bullet points com os elementos que aparecerão na tela.
- Que elementos de design especiais estarão na tela (animações? 3D? gráficos, componentes de UI, cards? CTAs? transições? background?).
- Um desenho em ASCII representando só o layout (não cores): posição dos elementos e uma descrição breve do que há em cada um.

Envie ao usuário e peça a opinião dele. Avance só quando ele aprovar. Se não aprovar, refaça as propostas e repita o ciclo.

### 3. Gerar a imagem

Use sempre `<raiz-do-projeto-atual>/mocks/`. Identifique a raiz do projeto pelo workspace ativo e pelo contexto da tarefa. Crie `mocks/` se não existir. Antes de escolher o próximo número, consulte essa pasta.

Execute o script com o diretório de trabalho nessa raiz e passe `--filename` com o caminho absoluto dentro dela. Os mocks pertencem ao projeto atual. Se houver vários projetos e o contexto não identificar o ativo, pergunte.

Com a proposta aprovada, pergunte quantas telas gerar por proposta. Use a skill **fal-img** para gerá-las (ela diz onde está o script e como achar a `FAL_KEY`). Default: modelo `gpt2` (GPT Image 2), `1K`, `16:9`.

No prompt, deixe explícito que é um **aplicativo** (função do app) e que a tela precisa de funcionalidade + visual absurdo. Cada versão recebe um prompt próprio: mesma ideia de produto, visual diferente. Peça ao modelo que capriche em todas.

Olhe `mocks/` e use o próximo `{n}` livre (ou o que o usuário indicar). Dispare as 3 chamadas **em paralelo** (ou a quantidade pedida), no cwd do usuário:

```powershell
& C:/Users/Romy/.local/bin/python3.12.exe <script>/generate_image.py --prompt "..." --filename "<raiz>/mocks/{n}-a.png" --model gpt2 --resolution 1K --aspect-ratio 16:9
```

Se o usuário passou referência visual na etapa 1, acrescente `--input-image` com o path dela em todas as chamadas e diga no prompt o que reaproveitar. Se for HTML ou link, tire um screenshot antes. Suba a resolução só se o usuário pedir. Não grave o prompt em disco.

Paralelismo: cada comando numa chamada de ferramenta independente, todas no mesmo turno; não use operadores de background do shell.

#### Output

Mostre os paths (`{n}-a.png`, `{n}-b.png`, `{n}-c.png`) e pare.