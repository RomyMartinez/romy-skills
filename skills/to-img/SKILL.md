---
name: "to-img"
description: "Gera n imagens em paralelo via fal.ai (default gpt2 @ 1K) a partir de qualquer pedido e salva em mocks/. Use só quando a Romy pedir to-img explicitamente."
---

# To Img

Recebe qualquer pedido de imagem do usuário e gera **n** versões em paralelo via fal.ai. Default: `gpt2` (GPT Image 2), `1K`, `16:9`. Salva em `mocks/`.

A execução usa a skill **fal-img**: carregue-a para localizar o script `generate_image.py`, o Python e a `FAL_KEY`.

## Pasta de saída do projeto

Use sempre `<raiz-do-projeto-atual>/mocks/`. Identifique a raiz do projeto em que o usuário está trabalhando pelo workspace ativo e pelo contexto da tarefa. Crie `mocks/` nessa raiz se a pasta ainda não existir. Antes de escolher o próximo número, consulte essa pasta.

Execute o script com o diretório de trabalho definido para essa raiz e passe `--filename` com o caminho absoluto dentro dela. A localização da skill serve apenas para localizar o script; os mocks pertencem ao projeto atual. Se houver vários projetos e o contexto não identificar qual está ativo, pergunte qual deles usar.

## Fluxo

1. Pegue o pedido do usuário. Se ele não disser **n**, pergunte (default **3**). Se passar uma imagem de referência, use como `--input-image`.
2. Monte o `--prompt` a partir do pedido. Se for tela de app, deixe explícito que é um aplicativo usável.
3. Olhe `mocks/` e use o próximo `{n}` livre (ou o que o usuário indicar): `{n}-a.png`, `{n}-b.png`, `{n}-c.png`…
4. Dispare as **n** chamadas em paralelo no cwd do usuário, com `FAL_KEY` (`.env` do projeto ou `~/.env`):

```powershell
& C:/Users/Romy/.local/bin/python3.12.exe <script>/generate_image.py --prompt "..." --filename "<raiz>/mocks/{n}-a.png" --model gpt2 --resolution 1K --aspect-ratio 16:9

& C:/Users/Romy/.local/bin/python3.12.exe <script>/generate_image.py --prompt "..." --filename "<raiz>/mocks/{n}-b.png" --model gpt2 --resolution 1K --aspect-ratio 16:9
```

Cada versão pode ter um prompt ligeiramente diferente (mesma ideia, outro ângulo), se fizer sentido. Suba resolução / mude modelo só se o usuário pedir. Com referência: acrescente `--input-image` em todas.

5. Mostre os paths e pare.

Paralelismo: execute cada comando numa chamada de ferramenta independente, todas no mesmo turno; não use operadores de background do shell.
Não grave o prompt em disco.