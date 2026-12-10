# Como criar cenas no Terrarium

Todo o roteiro do jogo fica num bloco JSON no topo do `terrarium.html`, entre
`<script type="application/json" id="roteiro">` e `</script>`. Você só precisa mexer ali.
O resto do arquivo é o motor do jogo.

Depois de editar, abra o `terrarium.html` no navegador. Se algo estiver errado, a tela
inicial mostra uma caixa vermelha com a lista de erros, por exemplo:
`Cena "recepcao", opção 1: "vai_para" aponta para "campainhaX", que não existe.`

Para ver o fluxograma do jogo, vá em **Configurações → Mapa de cenas**.

## Estrutura geral

```json
{
  "cena_inicial": "chegada",
  "cena_sem_vida": "desmaio",
  "dia_inicial": 1,
  "hora_inicial": "07:30",
  "status_iniciais": { "vida": 5, "estamina": 100, "forca": 5, "agilidade": 5 },
  "especies": [ ... ],
  "aptidoes": [ ... ],
  "estados": [ ... ],
  "personagens": { ... },
  "cenas": { ... }
}
```

| Campo | O que é |
|---|---|
| `cena_inicial` | Cena que abre depois da ficha de admissão. |
| `cena_sem_vida` | Cena para onde o jogador vai se a vida chegar a 0. Opcional. |
| `dia_inicial`, `hora_inicial` | Dia e hora em que o jogo começa (hora no formato `"HH:MM"`). |
| `status_iniciais` | Status de todo personagem novo. **Vida é em corações** (5 = cinco corações). Vida e estamina iniciais também são o máximo. |
| `especies` | Lista de `{ "id", "nome" }`. |
| `aptidoes` | Lista de `{ "id", "nome", "dica", "bonus" }`. O `bonus` soma aos status iniciais, ex.: `{ "forca": 3 }`. |
| `estados` | Lista de `{ "id", "nome" }`: condições como Cansado ou Machucado, mostradas no campo "Condição" da barra. Sem estados, aparece "Normal". |
| `personagens` | Quem aparece no quadro de retrato. Veja abaixo. |

## Personagens

```json
"personagens": {
  "ana": { "nome": "Dona Ana", "descricao": "Recepcionista, anquilossaura", "cor": "#b08968" }
}
```

Enquanto não houver desenho, aparece uma silhueta de dinossauro na `cor` escolhida.
Para usar um desenho, adicione `"imagem": "data:image/png;base64,..."`. Sites como
"image to base64" convertem um PNG nesse texto, e assim o jogo continua sendo um arquivo só.

## Uma cena

```json
"corredores": {
  "titulo": "Corredores",
  "texto": "Os corredores são longos e úmidos, {nome}.",
  "opcoes": [
    { "texto": "Forçar a porta", "vai_para": "deposito",
      "condicao": { "status": { "forca": 7 } },
      "efeitos": { "estamina": -20 } },
    { "texto": "Voltar para a recepção", "vai_para": "recepcao" }
  ]
}
```

- O nome antes dos dois-pontos (`"corredores"`) é o **id** da cena. Use letras minúsculas,
  sem espaço e sem acento, e use esse id no `vai_para` de outras cenas.
- `personagem` (opcional) é o id de quem aparece no quadro de retrato nessa cena.
- `texto` aceita `{nome}`, `{especie}` e `{aptidao}`, e `\n` para quebrar linha.
  Aspas dentro do texto são escritas como `\"`.
- `opcoes` é a lista de escolhas. Uma cena com `"opcoes": []` é um **fim**: aparece só
  "Voltar ao menu".

## Opções

| Campo | Obrigatório | O que faz |
|---|---|---|
| `texto` | sim | O que o jogador lê no botão. |
| `vai_para` | sim | Id da próxima cena. |
| `condicao` | não | A opção só aparece se **todas** as regras forem verdadeiras. Sem condição, sempre aparece. |
| `efeitos` | não | O que muda quando o jogador escolhe a opção. |

### Condições

| Regra | Exemplo | Significa |
|---|---|---|
| `visitou` | `["corredores"]` | Já passou por todas essas cenas. |
| `nao_visitou` | `["corredores"]` | Ainda não passou por nenhuma dessas cenas. |
| `marcas` | `["tem_chave"]` | Tem todas essas marcas. |
| `sem_marcas` | `["tem_chave"]` | Não tem nenhuma dessas marcas. |
| `estado` | `["machucado"]` | Está com todos esses estados. |
| `sem_estado` | `["cansado"]` | Não está com nenhum desses estados. |
| `aptidao` | `["agilidade", "flexibilidade"]` | A aptidão é uma dessas. |
| `especie` | `["velociraptor"]` | A espécie é uma dessas. |
| `status` | `{ "forca": 7 }` | O status é **pelo menos** esse valor. |

Pode combinar várias: `"condicao": { "visitou": ["deposito"], "status": { "estamina": 20 } }`.

### Efeitos

| Efeito | Exemplo | Significa |
|---|---|---|
| `vida` | `{ "vida": -0.5 }` | Tira ou dá corações. Use `0.5` para meio coração. |
| `estamina`, `forca`, `agilidade` | `{ "estamina": -10, "forca": 1 }` | Soma (ou subtrai) do status. Vida e estamina não passam do máximo nem ficam abaixo de 0. |
| `aplicar_estado` | `["cansado"]` | Coloca estados (aparecem em "Condição"). |
| `remover_estado` | `["cansado"]` | Tira estados. |
| `tempo` | `{ "tempo": 30 }` | Avança o relógio em minutos. Passando da meia-noite, muda o dia. |
| `proximo_dia` | `{ "proximo_dia": "06:30" }` | Pula para o dia seguinte, nesse horário (ex.: dormir). |
| `marcar` | `["tem_chave"]` | Dá marcas ao jogador. Marcas são livres: invente o nome que quiser. |
| `desmarcar` | `["tem_chave"]` | Remove marcas. |

**Marcas** servem para lembrar coisas que não são cenas: itens, decisões, amizades.
**Visitou** serve para lembrar por onde o jogador passou.

## Cuidados com o JSON

- Toda lista e todo objeto separa itens com vírgula, mas **não** pode ter vírgula depois do último.
- Textos sempre entre aspas duplas `"..."`.
- Não escreva `</script>` dentro de um texto.
- Se a tela inicial mostrar "erro de sintaxe", cole o bloco em https://jsonlint.com para achar a linha.
