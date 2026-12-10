# Terrarium

RPG textual de "slice of life" com dinossauros. O jogo inteiro é um único arquivo,
`terrarium.html`: basta baixar e abrir no navegador. Não precisa instalar nada, e o
arquivo não acessa a internet (bloqueado por Content-Security-Policy).

## O que já existe
- Tela inicial: Novo jogo, Importar save, Configurações.
- Configurações básicas: tema, tamanho e velocidade do texto (guardadas no navegador).
- Novo jogo abre com a carta de admissão da Terrarium e depois a ficha: nome, espécie (lista provisória) e aptidão (força física, agilidade, flexibilidade ou nenhuma).
- Motor de cenas com escolhas, e save exportado/importado como arquivo `.json`.

## Onde editar
Os dados ficam no topo do `<script>` em `terrarium.html`: `SPECIES`, `APTITUDES` e `SCENES`.
