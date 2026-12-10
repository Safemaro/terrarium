# Terrarium

RPG textual de "slice of life" com dinossauros. O jogo inteiro é um único arquivo,
`terrarium.html`: basta baixar e abrir no navegador. Não precisa instalar nada, e o
arquivo não acessa a internet (bloqueado por Content-Security-Policy).

## O que já existe
- Tela inicial: Novo jogo, Importar save, Configurações.
- Configurações básicas: tema, tamanho e velocidade do texto (guardadas no navegador).
- Novo jogo abre com a carta de admissão da Terrarium e depois a ficha: nome, espécie (lista provisória) e aptidão (força física, agilidade, flexibilidade ou nenhuma).
- Tela de jogo: barra com logo, vida em corações, condição, dia/hora, Opções e Salvar; texto à esquerda, retrato e área de interação à direita.
- Status do personagem: vida (corações), estamina, força e agilidade (a aptidão dá bônus), estados e relógio.
- Motor de cenas com escolhas, condições e efeitos, e save exportado/importado como arquivo `.json`.
- Mapa de cenas em Configurações, e erros do roteiro mostrados na tela inicial.

## Como criar cenas
O roteiro fica num bloco JSON no topo de `terrarium.html`. Veja o guia em [CENAS.md](CENAS.md).
