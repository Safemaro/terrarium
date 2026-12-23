# Como escrever o roteiro do Terrarium

O roteiro inteiro fica num bloco JSON no topo do `terrarium.html`, entre
`<script type="application/json" id="script">` e `</script>`. Você só precisa mexer ali.
O jogo é em inglês, então os textos e as chaves do JSON são em inglês. Este guia está em português.

Depois de editar, abra o `terrarium.html` no navegador. Se algo estiver errado, a tela
inicial mostra uma caixa vermelha com a lista de erros, por exemplo:
`Scene "lodge", option 1: "goto" points to "lodgeX", which does not exist.`

Para ver o fluxograma, vá em **Settings → Scene map**.

## Estrutura geral

```json
{
  "start_scene": "arrival",
  "knockout_scene": "infirmary",
  "start_day": 1,
  "start_time": "07:30",
  "starting_stats": { "health": 100, "stamina": 100, "strength": 6, "agility": 6 },
  "species": [ ... ],
  "difficulty": [ ... ],
  "conditions": [ ... ],
  "characters": { ... },
  "enemies": { ... },
  "scenes": { ... }
}
```

| Campo | O que é |
|---|---|
| `start_scene` | Cena que abre depois da ficha. |
| `knockout_scene` | Para onde o jogador vai se a vida chegar a 0 (opcional). |
| `start_day`, `start_time` | Dia e hora iniciais (`"HH:MM"`). |
| `starting_stats` | Status iniciais. `health` = vida (100). Os 5 corações da barra são só um desenho da vida (cada meio coração = 10%). Vida e estamina iniciais também são o máximo. |
| `species` | Lista de `{ "id", "name" }`. |
| `difficulty` | As barrinhas da tela de criação (Size, Conviction, The city's appetite). Cada uma: `{ "id", "name", "levels": [...] }`, do nível mais fácil ao mais difícil. Cada nível: `{ "id", "name", "blurb", "bonus", "mods", "height" }`. `bonus` soma aos status (`health`, `stamina`...); `mods` multiplica (`damage_taken`, `acid`, `escape`, `hold`, `reflex`, `enemy_damage`, `grip`); `height` soma cm à altura (só Size). **Todas as barras no último nível** = aviso de Hardcore (sem save; digerida = fim de jogo). A aptidão foi removida. |
| `conditions` | Lista de `{ "id", "name" }`: debuffs mostrados no campo "Condition". |
| `characters` | Quem aparece no quadro de retrato. |
| `enemies` | Quem pode engolir o jogador (combate). |

## Personagens

```json
"characters": {
  "anna": { "name": "Anna", "description": "Receptionist, ankylosaurus", "color": "#b08968" }
}
```

`description` é só anotação sua: não aparece no jogo (nem no retrato, nem nas relações).

### Ficha de disputa: `stats`

Cada personagem tem uma ficha de 1 a 10 (5 = mediano) que controla como ela se sai nas disputas.
Os números das brigas (`enemies` e `prey`) saem daqui sozinhos:

```json
"mara": { "name": "Mara", "height": 190,
  "stats": { "strength": 8, "agility": 8, "hold": 8, "escape": 10, "stamina": 9, "digestion": 7 } }
```

| Status | Quando ela te engole | Quando você engole ela |
|---|---|---|
| `strength` (força) | dano dos golpes (`power` = 2 + 1,5 × força) | força do empurrão para sair (`strength` = 1 + força) |
| `agility` (agilidade) | setas no minigame (`arrows` = 2,5 + 0,45 × agilidade) | idem |
| `hold` (segurar a presa) | difícil de escapar (`grip` = 30 + 9 × segurar) e quanto te puxa no Gulp (`rest_heal` = 4 + segurar) | — |
| `escape` (escapar) | — | quanto tempo ela resiste dentro de você (`resistance` = 30 + 7 × escapar) |
| `stamina` (fôlego) | quantos turnos ela brinca antes de cansar (`bored_after` = 3 + fôlego) | quanto ela se recupera ao descansar |
| `digestion` (digestão) | força do ácido (`acid` = 0,3 × digestão) | — |

Um número escrito no inimigo/presa (ou na própria cena da briga) **ganha da ficha**: use isso para
versões especiais, como `vera_play` (a Vera "só brincando" bate fraco de propósito). Uma briga também
pode usar o personagem direto, sem entrada em `enemies`/`prey`: `"struggle": { "enemy": "lia", ... }`
usa a ficha da Lia com falas genéricas.

A ficha também serve de alvo nos testes: `"check": { "stat": "strength", "vs": "mara", ... }`
(ver "Teste de status").

Sem desenho, aparece uma silhueta na `color`. Para usar um desenho, adicione
`"image": "data:image/png;base64,..."` (um site "image to base64" converte o PNG), e o jogo
continua sendo um arquivo só.

## Uma cena

```json
"lodge": {
  "title": "The Lodge – reception",
  "character": "anna",
  "text": "An elderly ankylosaurus looks up, {name}.",
  "options": [
    { "text": "\"Where's my room?\"", "goto": "lodge_keys", "effects": { "time": 5 } }
  ]
}
```

- O nome antes dos dois-pontos (`"lodge"`) é o **id** da cena: minúsculas, sem espaço, sem acento.
- `title`: o nome do ambiente, mostrado acima do texto.
- `character` (opcional): id do personagem no quadro de retrato.
- `text`: aceita `{name}`, `{species}`, `{conviction}` e `\n` para quebrar linha. Aspas: `\"`.
- `options`: as escolhas. Com `"options": []` a cena é um **fim** ("Back to title").

### Continuar o texto no mesmo ambiente: `append`

```json
"lodge_job": {
  "append": true,
  "text": "\"Three things,\" Anna says...",
  "options": [ ... ]
}
```

Com `"append": true`, o texto **não é apagado**: a escolha do jogador aparece em itálico e o
novo texto entra no final. O título e o retrato continuam os mesmos, a não ser que a cena
defina outro `title` ou `character`. Sem `append`, a tela é limpa (mudou de ambiente).

## Opções

| Campo | Obrigatório | O que faz |
|---|---|---|
| `text` | sim | O texto do botão. |
| `goto` | sim* | Id da próxima cena. |
| `check` | não* | Teste de sorte com um status, no lugar do `goto`. |
| `if` | não | A opção só aparece se **todas** as regras forem verdadeiras. |
| `effects` | não | O que muda quando o jogador escolhe. |

### Teste de status: `check`

```json
{ "text": "Back away slowly",
  "check": { "stat": "agility", "target": 7, "pass": "garden_escape", "fail": "garden_caught" } }
```

A chance de passar é 50%, mais 10% para cada ponto do status acima do `target` (ou menos 10% para
cada ponto abaixo), entre 5% e 95%. É assim que você controla a **facilidade de o personagem cair
num embate**: quem é ágil escapa mais.

Disputa contra alguém: troque `target` por `vs` (e, se quiser, `her`):

```json
{ "text": "Wrestle the crate away from her",
  "check": { "stat": "strength", "vs": "nell", "pass": "crate_won", "fail": "crate_lost" } }
{ "text": "Duck under her arm before she gets a grip",
  "check": { "stat": "agility", "vs": "mara", "her": "hold", "pass": "slipped", "fail": "grabbed" } }
```

O alvo vira 2,5 + metade do status dela, arredondado (status 10 = alvo 8, 8 = 7, 6 = 6, 4 = 5, 2 = 4).
Sem `her`, compara força com força e agilidade com agilidade. `"adjust": -1` deixa um ponto mais fácil
(o jogador tem ajuda ou pega ela de surpresa) e `"adjust": 2` dois pontos mais difícil.

Todas as disputas do jogo contra uma personagem já usam `vs` (59 testes). Ficaram com `target` fixo só
os testes contra o ambiente (fechadura, trilho, cartas, rolagens do RPG).

### Regras do `if`

| Regra | Exemplo | Significa |
|---|---|---|
| `visited` | `["garden_caught"]` | Já passou por todas essas cenas. |
| `not_visited` | `["garden"]` | Não passou por nenhuma. |
| `flags` | `["has_key"]` | Tem todas essas marcas. |
| `no_flags` | `["has_key"]` | Não tem nenhuma. |
| `any_flags` | `["clue_letter", "clue_key"]` | Tem **pelo menos uma** dessas marcas. |
| `any_visited` | `["d6_plaza", "d6_find_lia"]` | Passou por **pelo menos uma** dessas cenas. |
| `condition` | `["bruised"]` | Está com todos esses debuffs. |
| `no_condition` | `["tired"]` | Não está com nenhum. |
| `size` | `["small", "pocket"]` | O tamanho escolhido é um desses. |
| `conviction` | `["unyielding"]` | A convicção é uma dessas. |
| `appetite` | `["ravenous", "apex"]` | O apetite da cidade é um desses. |
| `hardcore` | `true` | Está (ou não, com `false`) no modo Hardcore. |
| `species` | `["velociraptor"]` | A espécie é uma dessas. |
| `stats` | `{ "strength": 7 }` | O status é **pelo menos** esse valor. |
| `relationship` | `{ "lia": 6 }` | O relacionamento com ela é **pelo menos** esse valor. |
| `relationship_below` | `{ "lia": 6 }` | O relacionamento com ela é **menor** que esse valor. |

### Efeitos

| Efeito | Exemplo | Significa |
|---|---|---|
| `health` | `-10` | Tira ou dá vida (máximo 100). |
| `stamina`, `strength`, `agility` | `-10` | Soma ou subtrai. |
| `set_flag` / `clear_flag` | `["has_key"]` | Dá ou tira marcas (nomes livres). |
| `add_condition` / `remove_condition` | `["tired"]` | Dá ou tira debuffs. |
| `time` | `30` | Avança o relógio em minutos. |
| `next_day` | `"06:30"` | Pula para o dia seguinte nesse horário. |
| `relationship` | `{ "lia": 2, "vera": -1 }` | Afinidade: aproxima (+) ou afasta (−) personagens (−10 a +10, escondida). Aparece "Lia liked that." na tela. |

## Afinidade (corações escondidos), relacionamentos e romance

Cada personagem tem uma **afinidade escondida** de −10 a +10 (dez corações para cada lado).
O jogador nunca vê o número nem uma barra: em **Options → Relationships** aparece só uma
palavra vaga (Can't stand you, Doesn't like you, Wary of you, Neutral, Likes you, Close, Devoted),
e na história aparece "Mara liked that." / "Mara didn't like that." quando muda.

**Dar ou tirar corações:** nos efeitos de uma escolha (ou da cena),
`"relationship": { "mara": 1, "vera": -2 }`. No editor: em "O que muda ao escolher", caixa
**Afinidade**: escolha a personagem e clique **+ gostou** / **− não gostou**; use − e + para ajustar.
Regra prática: +1 gostou, +2 gostou muito, +3 marcante; −1 a −3 do mesmo jeito.

**Checar:** `"if": { "relationship": { "mara": 3 } }` (pelo menos 3) e
`"if": { "relationship_below": { "mara": -2 } }` (menor que −2, ou seja −3 ou menos).
No editor, em "Quando aparece", caixa **Afinidade**: personagem + "gosta de você", "adora você",
"não gosta", "odeia"...

**Tom do texto sem criar cena nova:** `{aff:mara|texto se ela gosta|texto neutro|texto se ela não gosta}`
(gosta = 3 ou mais; não gosta = −3 ou menos). Ou um parágrafo `extra` com `if` de afinidade.

**O que a afinidade muda sozinha (sem você fazer nada):**
- Brigas: quem gosta de você segura mais frouxo, bate mais fraco, massageia e se distrai mais,
  e aceita conversa (`talk`) com mais facilidade. Quem não gosta aperta mais, bate mais forte,
  usa Blame e Crush mais, e tem **muito mais chance de não soltar** numa briga "só brincando"
  (vira digestão). Aparece uma linha no começo da briga dizendo o humor dela; dá para escrever
  a sua por inimigo: `"mood": { "hates": [...], "dislikes": [...], "likes": [...], "loves": [...] }`.
- Presas que gostam de você resistem menos quando você as come.
- Dentro da briga: xingar (insult) tira 1 coração (uma vez por briga); provocar e acertar
  (tease) pode dar 1.

### Encontros: `encounters`

Lista no topo do roteiro (editor: **Dados do jogo → Encontros (afinidade)**). Um encontro
interrompe o caminho do jogador entre duas cenas:

```json
{ "id": "mara_grudge", "after": ["d5_wake", "w2_wake_lia"],
  "if": { "relationship_below": { "mara": -5 } }, "chance": 60, "goto": "enc_mara_grudge" }
```

Quando o jogador escolhe uma opção numa cena de `after` e o `if` é verdade, há `chance`% de ir
para `goto` em vez do destino normal. Cada encontro acontece uma vez só (`"repeat": true` para
repetir) e no máximo um por dia. Dentro do encontro, uma opção com `"goto": "$back"` volta para
onde o jogador ia. Já existem: rancor (Mara, Nala, Nell, Vera, Tess caçam você; Lia e Anna ficam
frias) e carinho (Mara provocante, Lia, Vera, Nala, Anna, Dot, Ms. Rex), todos com cenas `enc_*`.

### Equilíbrio: quem aparece nas encruzilhadas

Nas escolhas de "com quem passar o tempo", as opções opcionais da Mara (e da Nala no baile)
só aparecem quando a afinidade com ela já é boa (`"if": { "relationship": { "mara": 3 } }`).
Assim ela não tem um galho em toda encruzilhada: aparece para quem está investindo nela,
e cenas de enredo continuam abertas para todos. Use o mesmo truque com qualquer personagem.

### Romance

Use uma cena que só aparece com afinidade alta
(`"if": { "relationship": { "lia": 6 } }`) e, na escolha de aceitar, marque
`"set_flag": ["dating_lia"]`. A marca `dating_<id>` mostra "♥ dating" na tela de relações
e pode ser usada como condição em cenas futuras (`"if": { "flags": ["dating_lia"] }`).

## Combate (struggle)

Uma cena com `struggle` não tem opções: ela mostra o texto e começa o combate.

```json
"garden_caught": {
  "append": true,
  "text": "One gulp later... You've been swallowed.",
  "struggle": { "enemy": "mara", "win": "garden_spat", "lose": "infirmary" }
}
```

`win` é para onde vai quem escapa. `lose` é para onde vai quem perde (se faltar, usa `knockout_scene`).

### Inimigos

```json
"enemies": {
  "mara": {
    "name": "Mara",
    "character": "mara",
    "grip": 90,
    "power": 1,
    "rest_heal": 12,
    "arrows": 4,
    "moves": { "crush": 3, "squeeze": 3, "shake": 2, "rest": 2, "massage": 2, "blame": 1, "distracted": 2 },
    "lines": { "crush": "Mara squeezes down hard around you." }
  }
}
```

| Campo | O que é |
|---|---|
| `grip` | Quanto falta para escapar. A barra "Escape" mostra o progresso em 3 estágios: Deep inside, Pushing up, Almost out. |
| `power` | Dano do Crush, em pontos de vida. |
| `acid` | Dano do ácido no 1º turno (padrão 2). |
| `acid_growth` | Quanto o ácido aumenta por turno (padrão 1). |
| `rest_heal` | Quanto de progresso o jogador perde quando ela engole de novo (Gulp). |
| `arrows` | Quantas setas acendem no minigame contra ela (dificuldade). |
| `moves` | Peso de cada golpe: quanto maior, mais ela usa. 0 = nunca. |
| `lines` | Frase de cada golpe (opcional). Pode ser um texto ou uma **lista** de textos (sorteia um). |
| `reactions` | Falas dela depois da sua ação (opcional): `hurt` (você avançou), `slip` (falhou), `stage` (mudou de estágio). Listas. |
| `narration` | (Opcional) troca a narração das suas ações contra ela: `{ "struggle": { "great": [...], "good": [...], "weak": [...], "miss": [...], "slip": [...], "crit": [...] } }`. |

### Estratégia (não dá para repetir a mesma ação)

- **Vigilância** da inimiga (Calm, Wary, Alert, On guard): Struggle +25, Rage +40, Take Care −10,
  Rest −20, Wait −25. Golpes dela também mudam (Distracted −35, Blame −15, Gulp/Massage −10).
- **Chance de falhar (slip):** mesmo acertando o minigame, o Struggle pode não ter efeito.
  A chance é 8% + até 45% conforme a vigilância (+10% no Rage, −50% com brecha, −15% com Focus).
- **Ponto fraco:** com ela Calm, o Struggle tem 30% de chance de crítico (×1.6).
- **Repetição:** repetir a mesma ação seguida rende ×0.7, depois ×0.4 e ×0.2.
- **Contra-ataques:** Take Care bem feito contra Crush ou Squeeze abre uma brecha. Fazer Struggle
  enquanto ela engole (Gulp) resiste a 60% do puxão. Descansar enquanto ela ataca dobra o dano.

### Ácido

Quanto mais tempo dentro, pior. No fim de cada turno o ácido causa `acid + acid_growth × (turno − 1)`
de dano (com os padrões: 2, 3, 4, 5...), e os golpes dela ficam 6% mais fortes por turno.
Estágios mostrados ao jogador: Mild (turnos 1–3), Stinging (4–6), Burning (7–9), Searing (10+).

### Vulnerabilidade

Cada golpe que acerta deixa o jogador mais vulnerável (+20% de dano recebido por nível, até 5).
Take Care bem-sucedido zera a vulnerabilidade.

### Como um turno funciona

1. O jogador escolhe uma ação. **Toda ação gasta estamina** (Struggle 20, Take Care 10, Rest 5, Wait 5).
   Struggle, Rage e Take Care abrem o **minigame**: quatro setas em cruz; uma acende por vez e o jogador
   precisa apertá-la antes de apagar (teclado, WASD ou toque). Errar ou demorar conta como falha.
   Resultado: **Perfect** (todas e rápido, ×1.5), **Good** (80%+, ×1), **Weak** (50%+, ×0.5), **Miss** (×0).
2. A inimiga faz o golpe dela. 3. Repete até alguém vencer.

A estamina aparece como estado: **Rested, Fine, Tired, Exhausted, Spent**. Tired dá +1 seta;
Exhausted dá +2 setas e deixa a janela 20% mais curta.

| Ação | Efeito |
|---|---|
| **Struggle** | Avança a fuga: (6 + força × 1.5) × resultado. |
| **Rage** | Custa 35. Avança 80% a mais, mas o minigame tem +2 setas. |
| **Take Care** | Bloqueia parte do próximo golpe e zera a vulnerabilidade. Perfect bloqueia tudo e cura 10 de vida. |
| **Rest** | Sem minigame. Recupera 30 de estamina. |
| **Wait** | Sem minigame. Mostra o próximo golpe dela e dá Focus (+25% na próxima ação). |

| Golpe | Efeito |
|---|---|
| **Crush** | Tira `power` corações. |
| **Shake** | Tira metade do `power` e 15 de estamina. |
| **Squeeze** | Tira metade do `power` e deixa o jogador mais vulnerável. |
| **Rest** (Gulp) | Puxa o jogador de volta: perde `rest_heal` de progresso. |
| **Distracted** | Sem ataque: abre uma brecha (+50% na próxima ação). |
| **Massage** | Deixa o jogador Drowsy: +2 setas no próximo minigame. |
| **Blame** | Angry por 2 turnos: o dano dela sobe 50%, e o Struggle do jogador também. |

**Para criar uma nova briga:** adicione um inimigo em `enemies` e uma cena com
`"struggle": { "enemy": "...", "win": "...", "lose": "..." }`. Só isso.

## Espécies (bônus e modificadores)

Cada espécie em `species` pode ter `bonus` (somado aos status iniciais), `mods` (multiplicadores, 1 = normal) e `hint` (texto curto na ficha):

```json
{ "id": "triceratops", "name": "Triceratops", "hint": "tough frill",
  "bonus": { "strength": 2 }, "mods": { "damage_taken": 0.85 } }
```

Mods: `damage_taken` (dano dos ataques), `acid` (dano do ácido), `escape` (progresso ao lutar), `reflex` (tempo do minigame), `hold` (força quando VOCÊ é a predadora). No `if`, use `"species": ["triceratops"]` para cenas exclusivas.

## Encontro aleatório: `random`

Em vez de `goto`, a opção sorteia o destino. `weight` é o peso (3 contra 1 = 75%). Pode ter `if` em cada item.

```json
{ "text": "Search the stalls", "random": [
  { "goto": "d4_market_gwen", "weight": 1 },
  { "goto": "d4_market_kiki", "weight": 3 } ] }
```

## Você come alguém: `devour` e `prey`

Uma cena com `devour` faz a protagonista engolir uma presa. A presa tenta sair; você vence quando a resistência dela acaba.

```json
"devour": { "prey": "kiki", "win": "d4_kiki_eaten", "lose": "d4_kiki_escaped" }
```

As presas ficam na seção `prey`:

```json
"kiki": { "name": "Kiki", "character": "kiki", "resistance": 45, "strength": 5, "arrows": 5,
  "moves": { "struggle": 2, "thrash": 1, "rest": 1, "plead": 3, "tickle": 3 },
  "lines": { "plead": ["\"I'll give it all back!\""] } }
```

Suas ações: Hold tight (minigame, segura ela), Squeeze (minigame, cansa ela), Soothe (acalma), Rest (recupera estamina). Ações dela: struggle e thrash (sobe para fora), rest, plead (implora), tickle (te deixa com cócegas: mais setas no próximo minigame). `lines` é opcional; sem ela usa frases padrão.

Dica para surpresas: na cena `win`, revele algo inesperado (alguém que ela já tinha comido, um objeto roubado, uma pista) e use `set_flag` para lembrar depois.

## Relógio: `clock` e `time`

- Na cena, `"clock": "19:00"` adianta o relógio até essa hora ao entrar (nunca volta no tempo). Use para marcar momentos fixos: café da manhã, tour às 9h, jantar, meia-noite.
- Nos efeitos, `"time": 30` soma 30 minutos. `"next_day": "07:00"` pula para o dia seguinte.
- Dentro de um estômago, cada turno passa 2 minutos (mude com `minutes_per_turn` no inimigo) e cada interlúdio passa os `minutes` dele.

## Efeitos ao entrar na cena: `effects`

Uma cena pode ter `effects` próprios, aplicados quando o jogador chega nela (ex.: marcar uma flag porque viu algo). `set_flag`, `add_condition` etc. aceitam texto ou lista.

## Texto condicional: `extra`

Parágrafos que só aparecem se a condição for verdadeira, colados no fim do texto. Ótimo para manter a história coerente sem duplicar cenas:

```json
"extra": [
  { "if": { "flags": ["beat_mara"] }, "text": "Her eyes flick to your pin. \"Beginner's luck.\"" },
  { "if": { "visited": ["infirmary"] }, "text": "\"Carried to the infirmary, I heard.\"" },
  { "text": "To be continued..." }
]
```

## Tipos de devoração: `intent`

No inimigo (ou na `struggle` da cena, que tem prioridade):

- `"intent": "digest"` (padrão): ela quer te digerir. O ácido cresce a cada turno.
- `"intent": "play"`: ela só está brincando, mostrando quem manda. Sem ácido, dano pela metade, e o texto fala do humor dela (brincando, se exibindo, convencida, entediada). Depois de `bored_after` turnos (padrão 12) ela se entedia e te solta: conta como derrota.

## Consequências: `on_win` e `on_lose`

Efeitos aplicados quando a luta acaba. Valem no inimigo (sempre que ele luta) e na `struggle` da cena (só naquela luta). Os dois se somam.

```json
"rook": { "intent": "digest",
  "on_win":  { "set_flag": ["rook_grudge"], "relationship": { "rook": -3 } },
  "on_lose": { "relationship": { "rook": 1 } } }
```

Depois use a flag (`rook_grudge`) num `extra` ou num `if` para ela aparecer de marcação. No modo predador (`prey`), `on_win` = você segurou a presa; `on_lose` = ela escapou.

## A vida continua lá fora: `interludes`

Enquanto você está no estômago, a cada 3 turnos (mude com `interlude_every`) aparece o próximo interlúdio da lista, em itálico, e o relógio anda:

```json
"interludes": [
  { "text": "Mara strolls down to the pond for a drink...", "minutes": 20 },
  { "text": "She settles in for a nap...", "minutes": 30, "if": { "flags": ["dating_mara"] } }
]
```

Cada item pode ter `if` e `effects`. `{enemy}` e `{name}` funcionam no texto. Também dá para colocar `interludes` direto na `struggle` de uma cena, para uma luta específica.

## Conversar dentro do estômago: `talk`

Nas brigas existe a ação **Talk** (sem minigame): você tenta convencer ela a te soltar. A chance sobe se ela gosta de você (relacionamento), se ela só está brincando (`intent: play`), se ela está calma e quanto mais a luta dura. Repetir em seguida funciona menos. Se der certo, a luta acaba como vitória e ganha a flag `talked_out_<inimigo>`.

Falas próprias por inimigo (opcional):

```json
"talk": { "success": ["\"Oh, fine. You're too cute when you beg.\""],
          "fail":    ["\"Mm, keep talking,\" Mara purrs."] }
```

## Mapa da semana (Dias 5 a 7)

- **Dia 5, a auditora:** Ms. Quill (troodon da Terrarium Holdings) chega para avaliar a equipe. Manhã em 3 ramos (palestra, monotrilho com a Lia, ronda no jardim com encontros sorteados). Almoço com entrevista. Tarde livre (Dr. Ilsa, armário da Tess, treino com a Vera, Gwen, cochilo). Noite com encontros românticos ou com a equipe.
- **Dia 6, Open Day:** 300 visitantes. Escolha um posto (show da Nell, concurso de tortas, portões, ou vigiar a torre se tiver pistas). Ao meio-dia, o sino da alimentação toca ou não, dependendo do que você fez. À noite, a Ms. Quill tenta te pegar no corredor.
- **Dia 7, o relatório:** reunião com a diretoria. As provas que você juntou (`quill_caught`, `tess_confessed`, `quill_folder`, `clue_letter`) ou as testemunhas (quem gosta de você) decidem como ela cai. Depois, festa e final romântico ou com a equipe.

Flags importantes: `clue_*` (pistas), `suspect_tess`, `bell_stopped`, `tess_confessed`, `tess_ally`, `tess_fled`, `tess_held`, `quill_folder`, `quill_caught`, `saved_visitors`, `contest_champ`, `show_hit`, `rook_rival`, `mara_promise`, `witness`.

## Provocações: `taunts`

Falas da predadora durante a briga. Aparecem no início e em mais ou menos metade dos turnos, conforme a situação:

```json
"taunts": {
  "start":   ["\"Comfy? You're going to be in there a while.\""],
  "tease":   ["\"Go on, wriggle. It's cute.\""],
  "winning": ["\"Getting tired? Just relax.\""],
  "losing":  ["\"Hey! Get back down there!\""]
}
```

`winning` = ela está ganhando (você fraca). `losing` = você está quase saindo. Cada fala pode ser texto ou `{ "text": "...", "if": { ... } }` para lembrar o passado (ex.: `"if": { "flags": ["beat_mara"] }`).

## Derrota: digerida e volta ao início do dia

Se você perde para quem quer te **digerir** (`intent: digest`), aparece o texto de digestão e um botão para acordar no começo do dia, como estava naquela manhã. Texto próprio por inimigo: `"digest_lines": ["...You've been digested."]`. Para uma luta específica usar a cena de derrota normal (`lose`) em vez disso, coloque `"restart": false` na `struggle` (ou no inimigo). Lutas de brincadeira (`play`) sempre usam a cena `lose`.

## Saves

- **Save** (barra de cima ou Opções) abre os slots: 5 slots manuais + "Start of day", que é salvo sozinho toda manhã.
- **Load game** na tela inicial ou nas Opções carrega qualquer slot.
- Os slots ficam guardados no navegador. Para levar o jogo para outro aparelho, use **Export to a file** e depois **Import from a file**.

## Alturas: `height`, `{size:id}`, `taller_than` / `shorter_than`

Cada espécie (em `species`) e cada personagem (em `characters`) tem `"height"` em centímetros. Os números nunca aparecem na tela; viram palavras.

- `{size:mara}` no texto vira "a full head taller than you", "a little taller than you", "about your height", "a little shorter than you" ou "a head shorter than you", comparando a personagem com a sua espécie. Ex.: `"She stands {size:rex}."`
- `{height}` vira a sua altura em palavras ("tall for a crew member", "about average height", "on the short side").
- Em `if`: `"taller_than": ["kiki"]` = você é pelo menos 10 cm mais alta que a Kiki; `"shorter_than": ["rex"]` = você é pelo menos 10 cm mais baixa. Serve em opções e em `extra`.
- Nas brigas: predadora bem mais alta segura melhor (grip um pouco maior); predadora mais baixa segura pior. Presa mais baixa resiste menos; presa mais alta resiste mais.
- Regra da casa: diferenças pequenas (de 145 a 212 cm). Ninguém é gigante, e só cabe UMA pessoa por estômago: se a predadora já tem alguém dentro, ela solta essa pessoa para engolir você.

Motivo do emprego (escolhido no ônibus, cena `bus`): flags `why_money`, `why_fresh`, `why_curious`, `why_protect`. Use em `extra` para a protagonista lembrar por que veio.

## Falas da protagonista nas brigas: `you` e `teased`

O menu das brigas só tem ações físicas (Struggle, Rage, Take Care, Rest, Wait; e Hold tight, Squeeze, Rest quando você come alguém). As falas acontecem sozinhas: às vezes a protagonista comenta, provoca (pode abrir uma brecha) ou xinga quando está mal (a predadora fica furiosa). Quando você come alguém, às vezes ela humilha a presa sozinha.

Falas padrão no código (YOU_LINES, TEASE_LINES, MEAL_TAUNTS). Por inimigo:
- `"you": { "struggle": [...], "rage": [...], "care": [...], "rest": [...], "wait": [...], "tease": [...], "insult": [...], "win": [...] }` (`{enemy}` = nome dela).
- `"teased": { "success": [...], "fail": [...], "insult": [...] }`: a resposta dela.
- Presa: `"you": { "taunt": [...] }` e `"taunted": [...]` (`{prey}` = nome dela).

Discussões de verdade, com escolhas, ficam nas cenas.

## Cuidados com o JSON

- Itens separados por vírgula, mas **sem** vírgula depois do último.
- Textos sempre entre aspas duplas `"..."`.
- Não escreva `</script>` dentro de um texto.
- Se aparecer "syntax error", cole o bloco em https://jsonlint.com para achar a linha.

## Atalho para testar: `chapters`

No topo do JSON, `chapters` cria a opção **Settings → New game starts at**. Um novo jogo começa direto
naquela cena, com dia, hora, flags e relacionamentos prontos (só para testar; deixe em "The beginning" para jogar normal):

```json
"chapters": [
  { "id": "w2_lia", "name": "Week Two (dating Lia)", "scene": "w2_wake", "day": 8, "time": "07:30",
    "flags": ["dating_lia"], "relationship": { "lia": 8 } }
]
```

## Mapa da Semana 2 (Dias 8 a 12, "Quiet Week")

Depois do fim da Semana 1 (`d7_final`, opção "Begin Week Two"). Portões fechados, turnos leves, uma tradição por noite.

- **Dia 8, bar Tar Pit** (`w2_d8_*`, `w2_bar_*`): entrega com a Juno (bartender nova, romance), dardos com a Vera (aposta: quem perde é engolido), karaokê com a Dot, jogo da garrafa "Gulp or Gossip", "house special" da Juno depois de fechar.
- **Dia 9, noite de jogos** (`w2_gn_*`): Snapjaw contra a Anna (quem perde vai "para o pote", a Ms. Rex), Bone Tower, mímica, dados com a Dr. Ilsa, e Sardines (esconde-esconde: o par te esconde dentro dela).
- **Dia 10, RPG de mesa** (`w2_rpg_*`): Hollows and Hunger, mestrado pela Vera. Regra da casa: se o seu personagem é engolido, a mestre te engole de verdade.
- **Dia 11, aniversário da Dot no lago** (`w2_party_*`): presente, Kiki rouba caixa, Nell te carrega no lago, Rook nos juncos, fogueira "Truth or Gulp", show e fogos (a Dot te guarda durante os fogos).
- **Dia 12, free night** (`w2_free_*`, `w2_fort_*`): tempestade com a Lia, ginásio com a Vera, ninho da Mara, bar fechado com a Juno, ou forte de cobertores. Fim: `w2_final`.

Flags úteis: `met_juno`, `juno_special`, `juno_date`, `dating_juno`, `beat_vera_darts`, `ate_vera`, `beat_anna`, `knows_rebecca`, `kept_by_lia`/`kept_lia`, `kept_by_vera`/`kept_vera`, `kept_by_mara`, `kept_by_juno`, `kept_by_dot`, `kept_by_tess`, `dot_kept`, `rook_party`, `kiki_gift`, `zip_stayed`, `rpg_regular`. Condições novas: `tipsy`, `cozy`.

## Mapa da Semana 3 (`w3_*`)

- **Dia 1**: despedida de solteira (Margo e amigas, humanas). Lista da noiva, item 7: "ser engolida por uma garota dinossauro". Trivia no Tar Pit (3 perguntas, placar por flags `w3_q1..3`).
- **Dia 2**: revanche de dardos com a Vera; Steam Caves (termas da equipe): sauna, lama da Gwen, conversa com a Ms. Rex, piscina escondida com o par.
- **Dia 3**: RPG sessão 2, a jogadora entra na dragoa para tirar o badalo amaldiçoado.
- **Dia 4**: Molting Ball (baile de máscaras) e o mistério do "Phantom" que abraça (engole) as pessoas. Pistas: `w3_clue_soap`, `w3_clue_song`, `w3_clue_tail`. É a Tess.
- **Dia 5**: casamento da Margo e do Dev. Fim: "End of Week Three".

Engolimentos românticos são cenas normais (sem briga), com a regra "tap twice to come out".

## Mapa das Semanas 4 a 8 (`w4_*` ... `w8_*`)

Cada semana termina numa cena `wN_final` com a opção "Begin Week ..." para a próxima. A última semana pronta termina em "To be continued..." com `options: []`.

- **Semana 4**: duelo de karaokê contra a cantora Sable (inimiga `sable`), jantar de mistério "Mossgrave", one-shot de terror no apagão, festa do pijama, Noite das Lanternas. Fim `w4_final`.
- **Semana 5**: rota de bares (Bilge da Big Bea, Glasshouse da Celeste, Tar Pit), briga de brincadeira com a Celeste (`celeste`), campeonato de Snapjaw, campanha "Keepers" da Vera (jogam em pares: um guarda o outro), festa no telhado "Starfall", encontros de um mês. Fim `w5_final` ("End of Month One").
- **Semana 6 (Mês 2)**: Lonely Hearts Mixer no Tar Pit (speed dating; nova personagem **Wren**, arquivista microraptor, romance `dating_wren`, inimiga de brincadeira `wren`), pôquer dos donos de bar no escritório da Ms. Rex (quem perde a última mão é guardado pelo vencedor até o amanhecer), piratas do céu mestrados pela Lia (Baleia do Céu = `lia_play`), arquivo da Wren + fogueira com verdade ou desafio no lago, Block Party e a Lantern Walk na muralha. Fim `w6_final`.
- **Semana 7**: Swap Night (a jogadora cuida do Tar Pit; o "último banco" = alguém que precisa ser guardado; nova personagem Marisol), sala de fuga da Ilsa (o duto de ventilação), Ms. Rex mestra o Hollows and Hunger original (o Rei Faminto = `rex_play`; foto da primeira equipe), noite das flores da lua no jardim da Mara, Casino Night e a Roda. Fim `w7_final`.
- **Semana 8**: Shanty Night e o Motim no Bilge (inimiga `bea`), Show de Talentos (mágica da assistente que some, comédia ou dueto com a Dot), o Ovo da Old Mother Moss (a mestra interpreta o filhote), maratona de "Landlords of the Dome" no dia da chuva, show da Dot num palco flutuante no lago. Fim `w8_final`.

Flags úteis novas: `met_wren`, `wren_thursday`, `wren_book`, `wren_friend`, `kept_wren`, `celeste_truce`, `kept_rex`, `kept_by_rex`, `w6_poker_won`, `tess_zip`, `w7_kept_marisol`, `old_king_beaten`, `kept_mara`, `mara_moonflowers`, `talent_winner`, `bilge_captain`, `dragon_egg_token`, `dot_song_kept`.

## Condições temporárias (somem sozinhas com o tempo)

Uma condição pode ter `duration` (minutos de jogo). Ela vai diminuindo conforme o relógio anda (`time`, `next_day`, `clock` da cena, turnos de briga) e some sozinha. `stages` muda o nome conforme ela diminui e pode dar penalidades (`stats`, por exemplo -1 de agilidade) ou `mods`. `fade_text` aparece quando ela acaba.

```json
{ "id": "full", "name": "Full", "duration": 600,
  "stages": [ { "above": 420, "name": "Stuffed", "stats": { "agility": -2 } },
              { "above": 180, "name": "Full", "stats": { "agility": -1 } },
              { "above": 0, "name": "Satisfied" } ],
  "fade_text": "Your belly has finally settled." }
```

- `add_condition` começa a duração completa; `"condition_minutes": { "full": 120 }` (em `effects`) define o tempo exato.
- Automático: comer alguém numa briga (`devour` vencida) dá `full` (Stuffed → Full → Satisfied, ~10 h). Toda briga em que você foi engolida dá `slimy` (Slimy → Damp); perder dá também `woozy` (90 min).
- Já têm duração: `slimy`, `tipsy` (Tipsy → Buzzed), `cozy`, `bruised` (Bruised → Sore). `tired` continua sem duração.

## Arrotos e provocações nas brigas

- Inimigo: campo opcional `"burps": [ ... ]` (linhas com `{enemy}`); sem ele, usa as frases padrão. Ela arrota às vezes durante a briga (mais quando descansa ou massageia), ao ganhar e quando você escapa. Provocações (`taunts`) aparecem com mais frequência.
- Quando você come alguém: você arrota e provoca sozinha de vez em quando; presa pode ter `"burps": [ ... ]` com a reação dela (`{prey}`).

## Mapa das Semanas 9 a 11

- **Semana 9 (fim do Mês 2)**: Paint and Pour na Glasshouse (pintar a Celeste ou alguém em segredo), festa surpresa de aniversário da Juno (tirar ela do bar por 3 horas), LARP no jardim com a Mara como Guardiã da Floresta (`mara` em modo play), Noite dos Fundadores no observatório (discurso da Ms. Rex), Feira de Verão (Keeping Booth da Marisol, tanque de mergulho na Nell, roda-gigante). Fim `w9_final`.
- **Semana 10 (Mês 3)**: acampamento no Wild Quarter (corrida de canoa, história da Hollow Mother, barracas, caça ao tesouro com segredos), clube do livro da Wren (o livro é sobre a equipe), Bar Wars (Tar Pit x Glasshouse x Bilge, o drinque "The First Night"), aniversário da Lia no telhado. Fim `w10_final`.
- **Semana 11**: Soup-Off no Bilge (Mara julga), noite de cinema de terror no observatório, a Tess mestra um mistério aconchegante (acusar a pessoa errada = ela te engole; o culpado é o gato), Duets Night com a Sable, festa na ilha da Nell na noite mais longa. Fim `w11_final`.
- **Semana 12** (Mês 3): chega a novata Kit (pachyrhinosaurus 163; você é a treinadora), esconde-esconde "Sardines" pela cidade, final da temporada de Hollows and Hunger (Old Mother Moss; briga `w12_rpg_shield` ou finais pacíficos), cabaré da Celeste na Glasshouse (número de encerramento: você, a Kit ou a Juno; romance `dating_celeste` em `w12_cab_stay`, exige relacionamento 9), festa surpresa dos três meses no hatchery (pode comer a Lia, a Kit ou a Ms. Rex), baile no telhado. Fim `w12_final` "End of Month Three. To be continued...". Atalho de teste: capítulo `w12`.
- **Semana 13**: dia de chuva com o jogo de cartas Nest Egg (quem pega o blefe guarda a pessoa por uma rodada; briga `w13_kit_keep` com a Kit), karaokê "Two Bars, One Mic" (Juno + Celeste), roller disco do Zip no depósito do monorail (corrida `w13_race_good`/`w13_race_lapped`), jantar de mistério no trem da Ilsa (quem comeu o condutor? Dot), baile da colheita no greenhouse da Mara (concurso de tortas). Fim `w13_final`. Atalho: capítulo `w13`. Inimigos novos: `kit`, `zip` (play).
- **Semana 14**: temporada 2 de Hollows and Hunger (personagem nova: ranger/cook/hunter/whisperer, flags `s2_*`; Fen, a filha da Moss), quiz no Bilge (último lugar = "keelhauled" pela Bea, briga `w14_quiz_final`), festa à fantasia da Wren no Archive, noite de spa nas Steam Caves (Nell te guarda com calma), primeiro encontro da Dot com o Pip (Operation Heron). Fim `w14_final`. Atalho: capítulo `w14`.
- **Semana 15**: Olimpíadas da equipe (times vermelho/azul; Grand Relay: você carrega ou é a carga; brigas `w15_cargo_fight` com a Lia e `w15_cargo_fight_b` com a Vera), stand-up da Kit no Tar Pit, sessão 2 da temporada 2 (Dragon Market), aniversário-soneca da Bertha, festa no barco a vapor da fundadora que a Nell achou no fundo do lago. Fim `w15_final`. Atalho: capítulo `w15`.
- **Semana 16** (Mês 4): aula de drinks com Juno e Celeste (a Bea, depois de um balde de rum, te engole), caça ao fantasma da Tess na Lodge (fantasma = Nell; a fantasma era Maud, irmã da fundadora), resgate dos cem dragõezinhos (temporada 2), sarau de poesia da Wren, formatura da Kit (prova final: ela te segura durante uma música inteira, briga `w16_grad_swallow`). Fim `w16_final` "End of Month Four". Atalho: capítulo `w16`.

Flags novas: `paint_*`, `bday_carried`, `larp_lantern`, `helped_speech`, `booth_volunteer`, `tent_*`, `canoe_won`, `wars_champion`, `gift_*`, `soup_champion`, `tess_case_solved`, `sable_opener`.

## Falas próprias de cada cena (briga ou refeição)

Cada `struggle` ou `devour` pode trazer as próprias falas, para a mesma personagem nunca soar igual em duas cenas. O que não for informado usa as falas padrão da inimiga/presa (e depois as do motor).

```json
"struggle": { "enemy": "mara", "intent": "play", "win": "...", "lose": "...",
  "intro": "Texto do começo da briga.",
  "lines":   { "crush": [...], "squeeze": [...], "shake": [...], "rest": [...], "massage": [...], "blame": [...], "distracted": [...] },
  "follow":  { "crush": [...] },
  "taunts":  { "start": [...], "tease": [...], "winning": [...], "losing": [...] },
  "reactions": { "hurt": [...], "slip": [...], "stage": [...] },
  "you":     { "struggle": [...], "rage": [...], "care": [...], "rest": [...], "wait": [...], "tease": [...], "insult": [...], "win": [...] },
  "teased":  { "success": [...], "fail": [...], "insult": [...] },
  "talk":    { "you": [...], "success": [...], "fail": [...] },
  "narration": { "struggle": [...], "rage": [...], "care": [...], "rest": [...], "wait": [...] },
  "interludes": [ { "text": "...", "minutes": 5 } ],
  "burps": [...], "win_burps": [...], "escape_burps": [...],
  "flavor": [...] }
```

- `flavor`: frases de ambiente a cada turno (no lugar das frases genéricas de "play"/ácido).
- Numa refeição (`devour`): `lines` usa struggle/thrash/rest/plead/tickle; `taunted` = resposta dela às suas provocações; `you.taunt` e `you.burp` = suas falas; `burps` = reação dela quando você arrota.
- `narration`: o que VOCÊ faz em cada ação, descrito no contexto da cena (sem dizer se deu certo). O motor acrescenta só uma frase curta de resultado ("It works.", "Nothing moves.", etc.).
- `teased`: a reação dela quando você provoca (`success`/`fail`) ou insulta (`insult`). As provocações/insultos que acontecem sozinhos só aparecem se a cena tiver `you.tease`/`you.insult` e `teased`.
- Numa refeição, `narration` usa hold/squeeze/soothe/rest, e `follow` usa struggle/thrash/rest/plead/tickle.
- IMPORTANTE: o motor não usa mais textos genéricos de reserva para falas, provocações, insultos, conversa e comentários depois dos golpes. O que a cena não tiver simplesmente não aparece. Por isso, toda briga nova precisa do bloco completo acima, com textos que só fazem sentido naquela cena.
- Todas as 39 brigas e 8 refeições do jogo já têm esse bloco completo.

## Resposta da escolha: `reply`

Uma opção pode ter `"reply": "texto"`. Esse texto aparece no começo da próxima cena, antes do `text` dela. Serve para cada escolha ter consequência própria mesmo quando duas opções levam à mesma cena.

```json
{ "text": "Take the long way", "goto": "w3_d2_wake", "reply": "You take the long way. It goes on forever." }
```

## Trecho condicional dentro do texto: `{?flag|se tiver|se não tiver}`

Dentro de qualquer texto: `{?gone_kiki|Lia throws a pillow|Kiki throws a pillow}`. Se a protagonista tem a marca `gone_kiki`, aparece o primeiro trecho; se não, o segundo. Um dos lados pode ficar vazio. Não use `{`, `}` nem `|` dentro dos trechos.

## Quem é comida e não volta (`gone_<id>`)

Regra do jogo:
- Se OUTRA personagem come alguém e não solta, essa pessoa pode voltar depois dizendo que escapou.
- Se a PROTAGONISTA come alguém, ou a pessoa foge, ou some de vez. Some de vez = marca `gone_<id>` (ex.: `gone_kiki`, `gone_quill`, `gone_silt`, `gone_vex`, `gone_hesper`). Toda cena posterior com essa personagem precisa checar a marca (`no_flags`, `extra` ou `{?gone_id|...|...}`).
- Tess e Ilsa (Dia 4) tentam ser digeridas e fogem (`tess_fled`, `ilsa_fled`).

## Perigo à noite (Semanas 2 a 14)

Voltas para casa com escolha de caminho: o caminho longo é seguro mas cansa; o atalho sorteia um encontro; pedir companhia custa ou rende relacionamento. Predadoras que digerem de verdade (perder = digerida e o dia recomeça):
- Semana 2: desafio da Rook "sem regras" na festa da Dot (`w2_party_rook_hunt`).
- Semana 3: Silt, pescadora do canal, nos Drowned Steps (`w3_way`).
- Semana 5: Vex, que segue gente bêbada dos bares, nas Old Panes (`w5_way`).
- Semana 10: Hesper, velha vigia do túnel da Linha 2 (`w10_way`).
- Semana 13: Vex volta (`w13_way`). Semana 14: Silt volta, no cais do Bilge (`w14_way`).
Escapando, dá para fugir, denunciar ou engolir de volta (soltar ou ficar com ela: `gone_<id>`).

## Versão de 5 semanas (2026-12-11)

O jogo termina em `w5_final`. As semanas 6 a 16 foram cortadas; cópia em `/mnt/project-files/terrarium/rascunhos/terrarium_16semanas.html`.
Cada noite tem poucos caminhos longos (um por noite) em vez de menus com várias mini-atividades.
Fio da Mara: Semana 2 `w2_mara_hunt` (caçada da semana; final `w2_free_mara` na tempestade), Semana 3 `w3_mara_dawn` ("open season", flag `mara_game2`; piscina `w3_private_mara`; lobo no baile `w3_ball_wolf`), Semana 4 (escada no apagão com a Rook `w4_dark_stairs`, esconderijo no terror, cobertor no pijama, roda-gigante), Semana 5 (Vex comeu a Mara no ninho `w5_month_mara`; se você falhar ao tentar arrancá-la, a Vex engole vocês DUAS: `w5_vex_double`, com três saídas: fugir juntas, empurrar a Mara pra fora primeiro, ou ficar de chamego com ela lá dentro; final `w5_mara_finale`, flag `dating_mara`).
Presas novas: `mara`, `vera`, `anna`.

## Risco de digestão em todo engolimento (2026-12-11)

**Brigas que "não eram pra valer"** (`intent: "play"` ou `restart: false`) agora podem virar. Quando você perde, ou ela fica entediada, existe a chance de ela decidir te manter ou esquecer de você. Nesse caso a briga continua, agora pra valer (ácido, vida volta a ~35). Se você perder de novo, é digerido e o dia recomeça.

```json
"struggle": { "enemy": "vera_play", ..., "keep": {
  "chance": 0.35,
  "text":  ["fala dela quando decide te manter"],
  "bored": ["texto de quando ela esquece de você (fim por tédio)"],
  "end":   ["texto da digestão desta cena\n\nYou've been digested."]
} }
```

- `chance` é opcional (padrão 0.35). Ganha +0.15 quando ela fica entediada e cai um pouco quanto maior o relacionamento.
- `"keep": false` desliga o risco. Use só quando ela prometeu desde o começo que ia te soltar (ex.: `d5_demo_mara`, "just for show, I promise").
- Quando a briga vira, a flag `kept_turn_<inimigo>` é marcada.

**Cena de digestão narrativa:** `"digested": true` numa cena mostra o texto e só o botão "Wake up" (reinicia o dia). Exemplo: `w2_rpg_inside_dg`.

**Engolimentos narrativos com risco:** a opção usa `random` entre a continuação segura e a cena `_dg`. O peso depende da escolha: comportar-se dá pouco risco; provocar, chutar ou cochilar dá mais.

```json
{ "text": "Stay silent, like a ghost", "random": [{"goto": "w4_horror_end", "weight": 55}, {"goto": "w4_horror_dg", "weight": 45}], "reply": "..." }
```

**Cenas com isso:**
- Sardinhas: Lia, Vera e as duas da Vera.
- RPG semana 2 (house rule) e semana 3.
- Dardos da semana 3, assassinato da Lia, terror da Vera.
- Kiki e Juno no pijama.
- Sable, VIP da Celeste.
- Mara no telhado, no salgueiro, no baile e no ninho do pijama.

**Mara nas sardinhas:** ela não entra no jogo, ela caça.
1. `w2_sard_mara_caught` é uma briga pra valer.
2. Se você perde, ela te segura até o fim (`w2_sard_mara_kept`).
3. Aí você tem duas saídas: uma última briga (`w2_sard_mara_last`, digestão se perder) ou esperar que ela cumpra a palavra (35% ela solta, 65% digere).

### Nada é garantido + estamina (Samuel, 2026-12-11 18h40)

- **Estamina zerada numa briga é derrota na hora.**
  - Brigas `digest`: você é digerido.
  - Brigas `play`: você perde, e ainda pode cair na chance do `keep`.
  - Quando você está devorando alguém, estamina zerada solta a presa.
  - Abaixo de 30% aparece o aviso "Almost spent".
- **Nenhum engolimento é 100% seguro**, nem os de "tap twice". Todos têm uma escolha mais cuidadosa (risco de 7–15%) e outra mais solta (25–45%).
  - A briga `d5_demo_mara` agora tem `keep` com chance 0.2 ("I lied").
  - Use `"keep": false` só se o Samuel pedir.

### Mara, Nell e o tom dos engolimentos (Samuel, 2026-12-11 23h)

- **Trabalho da Mara (2026-12-14):** segurança particular freelancer, com trabalhos de vez em quando (guarda-costas de gente rica, segurança de festa e evento); no resto do tempo é livre e "toma sol" no jardim. Camiseta preta SECURITY, óculos espelhados. Protege os clientes de todo mundo, menos dela mesma. Citar de leve, sem aumentar o tempo de cena dela.
- **Mara é predadora absoluta. Ninguém come a Mara.**
  - Toda opção de "ir pra cima dela" leva a uma cena `_try` (`w2_bar_mara_try`, `w2_sard_mara_try`, `w2_mara_nest_try`, `w3_pool_try`). Você chega no máximo aos ombros dela, ela ri, todo mundo acha loucura, e ela te come.
  - Em `w4_horror_mara_ate`, `w4_sl_mara_ate` e `w4_wheel_mara_ate` o texto agora conta a virada.
  - A presa `mara` foi removida. Nunca criar cena em que a protagonista come a Mara.
- **Nell é glutona.**
  - Está sempre digerindo ou soltando alguém.
  - Tem três amigas: Dot, Bertha e Gerald, a truta. "Everybody else is lunch, eventually."
  - Exceção à regra de uma pessoa por estômago: a Nell cabe dois.
- **Dia 2, lago:**
  - Pip é adulto (24 anos).
  - Caminhos novos: ela come o Pip mesmo com a sua ajuda (`day2_pip_gone`), e vocês dois dentro dela (`day2_both`). A partir daí você pode empurrar o Pip pra fora, lutar junto ou esperar a Vera.
  - Se a Nell fica com o Pip, ele aparece no jantar dizendo que escapou.
- **Comer gente é normal em Terrarium.** Quem é comido resmunga porque perdeu, não porque foi ofensa ("I had you", "rematch", "nice try"). Nada de "humiliated", "insane" ou "assault".

### Nala Vanterpool (antes Nala; 2026-12-14)

**Quem é:** herdeira mesquinha, mas carismática e apaixonante: insulta você e sorri de um jeito que faz esquecer o insulto, adora uma maldade pequena e respeita quem devolve. Baryonyx, 169 cm (anda de salto). Garras do polegar grandes e pintadas de rosa, cauda com argola de pérola, cabelo platinado, casaco rosa, come peixe defumado de uma latinha com monograma. A mãe está no conselho da Terrarium Holdings. Mora na cobertura da Glass Spire. A motorista é a Mimsy, uma saurópode sonolenta. Chama a protagonista de "Badge".

**Onde aparece:**
- **Dia 1** (`gate_nala`, no caminho para o Lodge): ela passa de carrinho e derruba uma chapeleira: devolver, ignorar ou zoar as garras dela (só zoar leva a uma briga play com `keep`).
- **Dia 5** (`d5_nala`, sentada na mesa da Anna): servir o chá, mandar ela sair, ou comê-la (devour).
- **Semana 2:** booth "VIP" no Tar Pit (`w2_nala_bar`): derrubar a bebida nela (briga digest), duelo de arrogância (spark), ou comê-la. Depois, dança na festa da Dot (`w2_party_nala`).
- **Semana 3:** cisne no baile (`w3_nala_swan`): valsa, esnobar (ela te caça na sacada) ou comê-la no vestiário.
- **Semana 4:** gôndola branca (`w4_nala_gondola`).
- **Semana 5:** jantar na Glass Spire (`w5_month_nala`), com `dating_nala`. Aparece se `b_spark`, `b_soft` ou `b_kissed` e relacionamento ≥ 4.

**Flags:** `b_spark`, `b_soft`, `b_kissed`, `b_ate1`/`b_ate2`/`b_ate3`, `b_got_you`.

**Ao contrário da Mara, a Nala pode ser comida.** Ela fica indignada como gente mimada fica ("Do you know who my mother is?"), não ofendida.


## Editor visual e dificuldade por briga

O `editor/editor-cenas.html` edita tudo deste guia por formulários (cenas, escolhas, condições, efeitos, brigas, inimigos, presas, espécies, aptidões, debuffs, capítulos e personagens com imagem). Campos que o formulário não conhece aparecem em "Outros campos (JSON)" e são preservados.

Dificuldade dos minigames:
- **Por inimigo/presa** (vale em todas as brigas dela): `grip`/`resistance`, `power`, `arrows` (quantas setas acendem) e `reflex` (tempo para apertar: 1 normal, 1.3 = 30% mais tempo, 0.8 = mais rápido).
- **Só numa briga**: os mesmos campos dentro da `struggle` ou `devour` da cena valem só ali, por cima dos do inimigo:

```json
"struggle": { "enemy": "mara", "win": "garden_spat", "lose": "infirmary", "arrows": 3, "reflex": 1.3, "grip": 70 }
```

Campos aceitos assim: `grip`, `power`, `arrows`, `reflex`, `rest_heal`, `acid`, `acid_growth`, `bored_after`, `minutes_per_turn`, `interlude_every`, `resistance`, `strength` e `moves` (pesos, somados aos do inimigo).

## Fama, contadores e perks (escondidos, 2026-12-20)

O jogo lembra o que a jogadora fez. Nada disso aparece em número na tela: só em falas e, na tela Relationships, uma frase vaga ("Word around Terrarium is that you're a big predator.").

**Contadores (`tally`)** contam sozinhos em toda briga:

| Contador | Quando sobe |
|---|---|
| `ate`, `ate_<id>` | você comeu alguém e segurou (devour vencido) |
| `prey_escaped`, `prey_escaped_<id>` | sua presa escapou |
| `swallowed`, `swallowed_by_<id>` | alguém te engoliu (toda briga struggle) |
| `escaped`, `escaped_<id>` | você escapou |
| `hard_escapes` | escapou quase sem vida ou estamina, ou depois de 12+ turnos |
| `hard_meals` | segurou uma presa que quase escapou |
| `lost`, `lost_to_<id>` | perdeu e sobreviveu (brincadeira, `restart: false`) |
| `digested`, `digested_by_<id>` | foi digerida (o dia recomeça, mas os contadores e perks ficam: a cidade lembra) |

`<id>` é o id da personagem (`mara`, `nell`, `rook`...). Uma cena também pode somar contadores seus: `"effects": { "tally": { "bar_fights": 1 } }`.

**Perks** (0 a 5, escondidos): `escape` (as predadoras te seguram menos), `hold` (suas presas resistem menos), `tough` (o ácido machuca menos). Sobem sozinhos: fuga difícil = +1 escape (e +1 tough se escapou quase morta); presa difícil = +1 hold. O jogo mostra uma frase tipo "You're getting slippery." Uma cena também pode dar: `"effects": { "perk": { "escape": 1 } }`.

**Fama (`tendencies`, no topo do JSON):** etiquetas que ligam sozinhas quando a condição é verdade.

```json
{ "id": "big_pred", "name": "a big predator", "note": "anotação sua", "if": { "tally": { "ate": 4 } } }
```

Prontas: `big_pred` (comeu 4+), `slippery` (6 fugas, 2 difíceis), `easy_meal` (engolida 8+ vezes e menos de 4 fugas), `hunted` (digerida 3+). Mude os números à vontade ou crie novas.

**Usar nas cenas:**

- condição: `"if": { "tendency": ["big_pred"] }`, `"no_tendency": ["easy_meal"]`, `"tally": { "ate_mara": 1 }` (pelo menos), `"tally_below": { "digested": 2 }` (menos que), `"perk": { "escape": 2 }`
- texto: `{rep:big_pred|she backs off a step|she grins at you}`
- parágrafo extra: `"extra": [ { "if": { "tendency": ["slippery"] }, "text": "..." } ]`
- briga: no inimigo/presa (ou no `struggle`/`devour` da cena), `"rep": { "big_pred": ["fala..."], "slippery": ["fala..."] }` dá uma fala no começo da briga. Sem `rep`, o jogo usa falas prontas.

**No editor:** em "Quando aparece (condições)" tem a caixa "Fama e contadores" (é conhecida como..., comeu a personagem... pelo menos N, perk pelo menos N). Em "Efeitos" tem os botões +1 escape / hold / tough. A aba "Fama (tendências)" edita as etiquetas.

Já tem falas de fama em 15 cenas (Mara no bar, na piscina e na roda-gigante; Nala, Nell, Rook, Vera, Vex, Anna). Atalhos: "Test: known as a big predator" e "Test: known as impossible to keep down" (Settings > New game starts at).

## Semana 6: "Heat Week" (`w6_*`, 2026-12-17)

Os ventiladores do domo quebram, faz calor e todo mundo fica com fome. Três dias, uma cena grande e perigosa por dia (Samuel pediu para parar no Dia 3). Começa em `w5_final` → "Begin Week Six" → `w6_wake`; termina em `w6_final` ("To be continued...").
- **Dia 1, lago:** a Nell engole a Nala; você pula atrás (`w6_nell_double`): trégua e briga juntas, escada (pisar na cara dela), ou bate-boca que vira beijo (`w6_nell_kiss`, precisa de `b_spark`/`b_soft`/`b_kissed`/`dating_nala` ou afinidade 3). Esperar no cais = a Nala te empurra pra Nell (`w6_nell_solo`). No fim dá pra comer a Nala (`w6_nala_devour`).
- **Dia 2, Ice House:** a Rook tomou a casa de gelo e cobra em peixe. Fuga pelos corredores (trenó de gelo, armário de peixe, câmara fria onde ela fica lenta), luta dentro dela (`w6_ice_caught`) e presa nova `rook` (`w6_rook_devour`; ficar com ela = `gone_rook`).
- **Dia 3, Bilge:** "Pass the Parcel" da Big Bea, você é o pacote (Bea → Juno → todo mundo). Se a Vex estiver disponível (sem `gone_vex`/`vex_exiled`/`vex_banned`) ela invade e rouba o pacote (`w6_pp_vex_fight`); senão a música para na Lia (risco de digestão).
- Atalhos: capítulos "Week Six (single)", "Test: Week 6 Day 2", "Test: Week 6 Day 3". Rascunho não usado do Dia 4 (gala com a Mara) em `rascunhos/semana6_dia4_gala.py`.
