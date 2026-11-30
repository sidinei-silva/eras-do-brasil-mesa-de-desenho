# 16. Câmera e camadas

Duas partes que andam juntas:
- a **câmera** decide o que o quadro mostra e como;
- as **camadas** decidem como a cena é montada, para poder ser reaproveitada e se mexer.

Leia depois do módulo 15 e antes de começar a miniatura de composição.

---

## Parte A: câmera

### A1. Tamanho do plano

Cada tamanho de plano tem uma função. Escolha pela função, não pelo que fica bonito.

| Plano | O que mostra | Para que serve | No quadro de 320×180 |
| --- | --- | --- | --- |
| **Geral** (muito aberto) | o lugar inteiro; a figura quase some | apresentar um lugar novo, mostrar escala e solidão | figura < 20 px |
| **Aberto** | a figura inteira com o ambiente em volta | a relação da figura com o lugar | figura de 20–60 px |
| **Médio** | da cintura (ou do joelho) para cima | ação e conversa, gesto | o corpo é cortado pelo quadro; tronco de 60–120 px |
| **Fechado** (close) | rosto, mãos ou a ação principal | emoção, clímax, intimidade | a cabeça ou a ação ocupa 40–80 px |
| **Detalhe** | um objeto só | o objeto conta a história (lamparina, ferro, olho) | o objeto ocupa boa parte do quadro |

- Plano longe é emocionalmente distante. Plano perto é intenso.
- **Em pixel art, close tem custo.** Rosto grande pede detalhe de rosto, e nossas figuras são silhuetas
  (módulo 13). No close, prefira mãos, objeto, olhos no escuro ou a silhueta recortada contra a luz, em vez de um
  rosto desenhado.

### A2. Altura e ângulo da câmera

| Câmera | Efeito | Quando usar no Eras |
| --- | --- | --- |
| **Na altura do olho** | neutra, cotidiana | padrão para conversas e cenas calmas |
| **Baixa** (olha para cima) | poder, ameaça, grandeza | o golpe, a Árvore, o homem sem rosto |
| **Alta** (olha para baixo) | fragilidade, solidão, pequenez | o esquecido, o povo diante do Rasgo |
| **Inclinada** (horizonte torto) | desequilíbrio, coisa errada | no máximo uma vez na abertura; em pixel art a diagonal serrilha, então incline pouco e limpe as bordas |

- **Ângulo horizontal:** de perfil, a ação lê melhor em pixel art (o golpe, o apontar); a frente serve para
  confronto; de costas, a figura olha junto com quem assiste (o povo olhando o Rasgo).
- Câmera baixa em 2D se faz assim: horizonte mais baixo no quadro, figura ocupando a parte de cima, chão quase
  sumindo.
- Câmera alta é o contrário: horizonte alto ou fora do quadro, muito chão em volta da figura.

### A3. Composição dentro do quadro

- **Terços:** o foco fica num terço, quase nunca no centro exato. O horizonte fica no terço de cima ou no de baixo,
  nunca no meio.
- **Respiro:** deixe espaço na direção para onde a figura olha ou age. Sem respiro, ela parece presa contra a
  borda.
- **Espaço negativo** em volta de uma figura conta isolamento.
- **Linhas guia:** rua, raiz, rachadura e cerca levam o olho ao foco.
- **Foco:** é o maior contraste de valor e a maior saturação do quadro (módulos 11 e 15).
- **Área da legenda:** x 210–310 calma, sem foco, sem contraste forte. Ela entra na miniatura desde o começo.

### A4. Sequência entre cenas (montagem)

O vídeo é uma sequência, e a câmera de uma cena depende das cenas vizinhas.

- **Não repita o mesmo tamanho de plano** duas cenas seguidas, a não ser de propósito. A sequência ganha ritmo
  quando alterna entre aberto, médio e fechado.
- **Lugar novo** começa aberto ou geral. **Clímax** pede fechado. **Consequência** volta a abrir.
- Mantenha a **direção do olhar e da ação** entre cenas: se o Agripino vai para a direita numa cena, ele não volta
  para a esquerda na seguinte sem motivo.

**Mapa da abertura:**
- as cenas 03, 06 e 07 estão aprovadas;
- nas outras, o plano é só uma sugestão, que a miniatura confirma ou corrige;
- confira o ritmo antes de propor o plano de uma cena nova.

| Cena | Plano | Câmera | Por quê |
| --- | --- | --- | --- |
| 01 Lamparina | detalhe | olho | quem conta acende a história |
| 02 Dois mundos | geral | olho | apresentar o mundo e o Véu |
| 03 A Árvore (aprovada) | aberto | baixa | a grandeza da Árvore |
| 04 A guerra | aberto | olho | muita gente, ação |
| 05 O esquecido | médio | alta | ele pequeno e sozinho na sombra |
| 06 Encruzilhada (aprovada) | médio, duas figuras | olho | o pacto |
| 07 O golpe (aprovada) | fechado | baixa | o clímax |
| 08 O Rasgo | geral | olho ou alta | a consequência espalhada pelo mundo |
| 09 O recado | fechado | olho | intimidade, sussurro |
| 10 Alguém acordou | detalhe | olho | olhos no escuro, corte para o título |

### A5. Movimento de câmera num loop de 8 quadros

- **Câmera parada é o padrão.** O movimento vem de dentro da cena (luz, folhas, poeira, figuras).
- **Tremor:** use 1 px em 1–2 quadros, só em impacto (o golpe, o Rasgo). Mais que isso cansa.
- **Pan com parallax:** só se a cena foi montada em camadas (Parte B). O deslocamento é em pixels inteiros, cada
  camada na sua velocidade, e o loop precisa fechar sem salto.
- **Zoom é proibido.** Escalonar pixel art quebra os pixels. Para "aproximar", faça outro quadro, redesenhado
  naquele plano.

---

## Parte B: camadas e kit de peças

### B1. Camadas fixas de toda cena

Toda cena no `.aseprite` usa estas camadas, nesta ordem, com estes nomes. **Cada camada é uma distância só.**

| Camada | O que vai nela |
| --- | --- |
| `90_guia` | guias da legenda, do horizonte e dos terços (oculta, não exporta) |
| `70_fx` | poeira, folhas caindo, faíscas, partículas |
| `60_luz` | luz e sombra que cruzam planos (o reflexo magenta no chão, a sombra de uma nuvem) |
| `50_frente` | moldura de primeiro plano: galho, cerca, moita que corta a borda |
| `40_figuras` | personagens (uma subcamada por figura, se forem várias) |
| `30_meio` | o plano do foco: casas da frente, a Árvore na cena dela, o chão onde as figuras pisam |
| `20_meio_fundo` | casas mais distantes, capela, açude |
| `10_fundo` | horizonte, morros, a Árvore longe |
| `00_ceu` | céu, nuvens, o Rasgo |

- **Sem modos de mistura e sem opacidade.** Tudo em modo normal, 100%, só com cores da paleta B2. A luz da camada
  `60_luz` é pintada com cores da paleta por cima, nunca com camada "multiplicar" ou "overlay", que criam cores
  fora da paleta.
- **Uma coisa, uma camada:** uma casa não tem metade em `20` e metade em `30`. Se ela atravessa planos, está no
  plano errado.
- Cena sem pan pode achatar camadas na exportação, mas o `.aseprite` guarda todas separadas.

### B2. Pronta para parallax

- Se a cena pode ter pan, as camadas `10`–`50` passam do quadro em pelo menos 16 px de cada lado.
- **Velocidades:**
  - `00_ceu`, parado ou quase parado;
  - `10_fundo`, lento;
  - `30_meio`, a velocidade da câmera;
  - `50_frente`, mais rápida que a câmera.

  Velocidades vizinhas não podem ser parecidas.
- Várias camadas simples e equilibradas criam mais profundidade que uma ou duas camadas cheias de detalhe.
- Numa camada que repete, evite um ponto que chame atenção sozinho, para esconder a emenda.

### B3. Kit de peças

O kit é o conjunto de peças de um bioma, guardado para montar cenas com rapidez e coerência. Exemplo:
`references/environment/<bioma>/kit/<peça>/`.

- **Uma peça por pasta,** com uma base e as variações.
  - Peças: casa de taipa, capela, cerca de vara, moita, cacto, juazeiro, pedra, pote, varal.
- **Versões por distância, não por escala:** a mesma peça tem uma versão perto, uma meio e uma longe, cada uma
  redesenhada com o detalhe do seu plano (módulo 15). Nunca reduza uma peça com filtro.
- **Ponto de apoio** fixo em toda peça: o pixel do meio da base, onde ela toca o chão. É ele que se posiciona na
  cena, e é ele que deixa as peças encaixarem sem flutuar.
- **Variação** sem desenhar tudo de novo:
  - trocar partes (porta, janela, telhado, desgaste);
  - trocar cores dentro da mesma rampa (cal branca, cal pintada, reboco caído);
  - combinar peças (casa + cerca + pote).
- **Cuidado com espelhar:** virar uma peça na horizontal inverte o lado da luz. Só espelhe se a luz da cena vier de
  frente, ou se você refizer a sombra depois.
- **Duas peças iguais nunca ficam lado a lado.** Varie também a silhueta, não só a cor.

### B4. Montagem por lista, não por laço

- O `build.py` de cada cena tem uma **lista de posições escrita à mão**: qual peça, qual variação, em que camada e
  em que ponto.
- Nada de colocar peças com laço ou sorteio. Isso gera padrão repetido, e esse padrão já estragou o telhado da
  casa v2 (módulo 11).
- Depois de montar, **costure à mão:**
  - sombra de contato de cada peça no chão;
  - poeira na base das paredes;
  - sobreposição com a camada da frente.

  Sem a costura, as peças parecem coladas.

---

## Erros já vistos na mesa

- **Plano aberto no clímax:** o Agripino de 47 px na cena 07 v1.
- **Mesma câmera da cena anterior,** e a sequência perde o ritmo.
- **Elemento que atravessa planos,** ou uma peça reduzida com filtro em vez de redesenhada.
- **Textura ou peças repetidas por laço:** a casa v2.
- **Casas grudadas e iguais:** a cena 08 v1.

## Fontes

- **Linguagem de cinema** (guias de planos e ângulos da Adobe, Videomaker, Vimeo e Descript):
  - plano aberto apresenta o lugar;
  - médio carrega a conversa;
  - fechado carrega a emoção;
  - ficar num tamanho de plano só deixa a sequência chapada;
  - câmera baixa dá domínio, câmera alta dá fragilidade;
  - longe é emocionalmente distante.
- **Slynyrd:**
  - Pixelblog 23 (Parallax Scrolling): movimento em pixels inteiros; camadas equilibradas escondem o loop.
  - Pixelblog 28 (Side View Tiles): várias camadas simples somam mais que poucas detalhadas.
  - Pixelblog 62: espaço para os sprites e tamanho do quadro definido cedo.
- **Kits modulares** (exercícios de kit modular, Kenney, itch.io e o tutorial de casas modulares do
  2dgameartguru): peças reaproveitáveis que se combinam, giram, sobrepõem e repetem; ponto de apoio consistente
  para encaixar.
- **Mark Ferrari (GDC 2016):** cenas em camadas com luz e cor como linguagem.
- **Sea of Stars e Eastward** (references/style/): enquadramento de cinema e parallax sutil nas cutscenes.
