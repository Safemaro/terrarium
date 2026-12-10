# Terrarium

RPG textual de "slice of life" com dinossauros. O jogo inteiro é um único arquivo,
`terrarium.html`: basta baixar e abrir no navegador. Não precisa instalar nada, e o
arquivo não acessa a internet (bloqueado por Content-Security-Policy).

## O que já existe
- Jogo em inglês. Tela inicial: New game, Load save, Settings.
- Carta de admissão da Terrarium Maintenance Crew e ficha (nome, espécie, aptidão).
- Tela de jogo: corações, condição, dia/hora, retrato e área de interação.
- Cenas com escolhas, condições, efeitos, testes de status e texto contínuo (`append`).
- Combate "struggle" por turnos com minigame de setas.
- Save em arquivo `.json`, mapa de cenas e erros do roteiro na tela inicial.

## Como criar cenas
O roteiro fica num bloco JSON no topo de `terrarium.html`. Veja o guia em [CENAS.md](CENAS.md).
