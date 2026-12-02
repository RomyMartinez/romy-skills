---
name: "criar-app-mobile-sem-js"
description: "Cria ou adapta protótipos mobile navegáveis em HTML e CSS sem JavaScript, com troca real de telas por radio buttons e labels. Use quando pedirem um app mobile interativo num HTML único e proibirem scripts."
---

# App mobile navegável sem JavaScript

Construa um protótipo que permita visitar as telas por clique, mantendo a navegação e os estados em HTML e CSS. Respeite o conteúdo, o design system, a quantidade de telas e as restrições dadas pelo usuário; nenhum exemplo anterior (como um app de corrida) é modelo obrigatório.

Entrega: um arquivo `.html` único na pasta do projeto do usuário (ou onde ele indicar). Se não houver projeto e o usuário só quiser ver/compartilhar, pode publicar como artifact.

## Preparação

- Inspecione o HTML, CSS e demais assets fornecidos. Reutilize tokens, tipografia e componentes existentes quando o usuário pedir fidelidade visual.
- Examine seletores globais antes de inserir a interface mobile. Regras para tags como `nav`, `section` ou `button` podem afetar elementos dentro do celular. Escopo local ou um elemento neutro com nome de classe podem resolver o conflito sem alterar o CSS da referência.
- Defina quais telas têm aba própria, qual aparece inicialmente e quais são abertas por cards ou outras ações.

## Navegação por CSS

- Coloque os radios de navegação como filhos diretos do contêiner do app, antes do contêiner de telas e da barra inferior. Todos compartilham o mesmo `name`; apenas o inicial recebe `checked`.
- Associe cada destino a um `label for="id-do-radio"`. Um card pode abrir uma tela de detalhe, e outro label pode voltar a uma aba. IDs e atributos `for` devem ser únicos e consistentes.
- Oculte as telas por padrão e use seletores de irmãos como `#nav-inicio:checked ~ .screens #s-inicio` para exibir a tela correspondente. Use o mesmo estado para destacar a aba ativa.
- Mantenha a barra inferior no fluxo do layout quando ela deve permanecer na base do contêiner. Confira se seletores globais não a posicionam no topo da página.
- Se houver exigência de uso por teclado, preserve radios focáveis com uma técnica de ocultação visual apropriada e ofereça indicação visível de foco nos controles.

## Composição e verificação

- Dimensione o contêiner, a área de telas e a barra inferior como um conjunto. Ajuste conteúdo e rolagem de cada tela para que nada fique cortado em tamanhos relevantes; não dependa apenas de `overflow: hidden` para esconder excesso.
- Preserve a hierarquia visual das imagens com recorte e contraste suficientes para qualquer texto sobreposto. Siga as fontes de imagens autorizadas pelo usuário.
- Se usar anéis ou barras SVG, calcule comprimentos e offsets a partir dos valores exibidos. Animações decorativas não devem mover marcadores para coordenadas diferentes dos dados.
- Inspecione o HTML final para confirmar ausência de `<script>` e handlers JavaScript (`onclick` etc.). Abra o protótipo quando houver navegador disponível (Playwright/Chromium ou o navegador integrado) e percorra todas as abas, os caminhos para detalhe e o retorno, incluindo a largura mobile prevista.