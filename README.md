# Terrarium

RPG textual de "slice of life" com garotas dinossauro. O jogo inteiro é um único arquivo,
`terrarium.html`: basta abrir no navegador. Não precisa instalar nada, e o arquivo não acessa a
internet (bloqueado por Content-Security-Policy).

## O que tem aqui

| Arquivo | Para quê |
|---|---|
| `index.html` | Página inicial: escolha entre **Jogar** e **Editor de cenas**. |
| `terrarium.html` | O jogo. É este arquivo que você publica. |
| `editor/editor-cenas.html` | Editor visual (estilo Twine) para escrever e ligar as cenas sem programar. |
| `editor/template.html`, `editor/build.py` | Código do editor. `python3 editor/build.py terrarium.html editor/editor-cenas.html` atualiza a cópia do jogo que vem dentro do editor. |
| `CENAS.md` | Guia do formato do roteiro (o JSON dentro do `terrarium.html`). |

## Como usar o editor

1. Abra `editor/editor-cenas.html` (duplo clique, ou pelo `index.html`).
   - Aberto por um servidor (VS Code com a extensão **Live Server**, ou GitHub Pages), o editor lê
     sozinho o `terrarium.html` da pasta de cima, sempre a versão mais nova.
   - Aberto direto do disco, ele usa a cópia embutida; use **Abrir arquivo** para carregar outro `terrarium.html`.
2. Escolha uma cena na lista ou no mapa e edite pelo painel da direita.
3. **▶ Testar desta cena** roda o jogo a partir dela, com as mudanças.
4. **Exportar terrarium.html** baixa o jogo atualizado. Substitua o `terrarium.html` do repositório por ele.

Mudanças que você não exportou ficam guardadas no navegador e voltam quando você reabre o editor.

## Publicar

O `terrarium.html` exportado é o jogo pronto. Dá para publicar em qualquer lugar que aceite um
arquivo HTML (itch.io como "HTML game", GitHub Pages, Neocities). No GitHub Pages, ative em
Settings → Pages; o `index.html` vira a página inicial com os dois links.
