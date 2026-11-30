# 99. Biblioteca: vários mestres por tema

A academia não deve seguir um autor só. Para cada tema, leia o que cada mestre ensina; quando eles divergem, siga a
escolha do Eras (direção de arte e módulo 11). Os links são para consulta; as ideias abaixo são resumos.

## Mestres e onde estão

| Mestre | Obra | Link |
| --- | --- | --- |
| cure (Pixel Joint) | The Pixel Art Tutorial (fórum do Pixel Joint, "Resources and Support") | pixeljoint.com |
| Derek Yu (Spelunky) | Pixel Art Tutorial: Basics + Common Mistakes | derekyu.com/makegames/pixelart.html |
| Pedro Medeiros / saint11 (Celeste, TowerFall) | +40 tutoriais em GIF e artigos (linhas, cor, animação) | blog.studiominiboss.com/pixelart · lospec.com/pixel-art-tutorials/author/pedro-medeiros |
| Arne Niklas Jansson | Pixel Art Tutorial (androidarts) | androidarts.com/pixtut/pixelart.htm |
| Raymond Schlitter / Slynyrd | Pixelblog (paleta, luz, top-down, anatomia, animação) | slynyrd.com/blog |
| Michael Azzi | Pixel Logic (livro) | — |
| Daniel Silber | Pixel Art for Game Developers (livro) | — |
| Matej "Retro" Jan | Pixel Art Academy / Retronator (lições rápidas, os 7 elementos da arte) | medium.com/retronator-magazine |
| Mark Ferrari (Loom, Monkey Island, Thimbleweed Park) | GDC 2016 "8 Bit & '8 Bitish' Graphics" | gdcvault.com/play/1023586/8-Bit-8-Bitish-Graphics |
| Penusbmic | Tutoriais de personagem, 12 princípios de animação em pixel, estudo de cena (itch.io) | itch.io |
| Fil Razorback / Les Forges | Curso completo de pixel art (tradução no OpenGameArt) | opengameart.org/content/les-forges-pixel-art-course |
| Canais de vídeo | Brandon James Greer, AdamCYounis, MortMort, Cyangmou, Pixel Pete | YouTube |
| Desenho de figura (fora do pixel) | Linha de ação e gesto; teste de silhueta (Disney); postura e proporção (Jesse Hamm) | — |

## Por tema

### Fundamentos (módulo 01)
- **cure:** pixel art é definido pelo controle de cada pixel, não pela ferramenta; banding, jaggies e AA mal feito
  são os erros clássicos.
- **Derek Yu:** comece pela forma geral e refine; a lista de "erros comuns" (pillow shading, contorno duplo, ruído)
  é um checklist de revisão.
- **Arne:** a escala obriga a sacrificar detalhe; cada pixel deve fazer "trabalho duplo". Cuidado com o impulso de
  fazer padrões, simetrias e contornos em volta de contornos sem função.
- **Pedro Medeiros:** em resolução baixa, linha custa caro; use o mínimo de linhas e deixe a forma se resolver por
  cor e valor.
- **Retronator:** organize o estudo pelos 7 elementos da arte: linha, forma, volume, espaço, valor, cor e textura.

### Cor (módulo 02)
- **Slynyrd:** paleta com rampas que se cruzam; poucas cores por imagem; uma paleta grande de onde se tiram paletas
  menores garante consistência no jogo todo.
- **Arne:** rampas com variação de matiz (hue shift), não só de valor.
- **Pedro Medeiros:** teoria de cor básica aplicada ao pixel (contraste, temperatura, saturação com função).
- **MortMort:** escolher cores atraentes e harmônicas em vez de "cores reais".
- **Silber:** rampa como transição controlada entre cores; montar a paleta antes de desenhar.

### Luz e sombra (módulo 03)
- **Slynyrd (Pixelblog 6):** fonte de luz definida, sombra própria × projetada, oclusão nos encontros.
- **Retronator:** sombra projetada em perspectiva e a linha do terminador (onde a luz vira sombra) numa esfera.
- **Mark Ferrari:** luz e atmosfera fazem a cena; cor animada (color cycling) para água, fogo e céu.
- **Sea of Stars (análises):** luz dinâmica e um roteiro de cor coerente entre regiões; cada bioma é distinto, mas o
  mundo parece um só.

### Figura humana e personagem (módulos 08, 12, 13 e 14)
- **Slynyrd (17 e 49):** proporção por cabeças (modelo de 6 cabeças para sprites), esqueleto simples antes do corpo.
- **Arne:** anatomia simplificada; exagero e simplificação conscientes na escala do pixel.
- **Derek Yu:** construir o sprite por etapas (silhueta, cores base, sombra, detalhe) e revisar com a lista de erros.
- **Penusbmic:** design de personagem pensado para animar; estudos de personagem em painel.
- **Desenho de figura:** a pose nasce da linha de ação; a silhueta precisa contar a pose sozinha; postura e proporção
  convencem mais que detalhe.

### Animação
- **Pedro Medeiros:** antecipação, impacto e recuperação; quadros de impacto mais longos.
- **Penusbmic:** os 12 princípios de animação aplicados ao pixel.
- **Slynyrd (55):** animação top-down em 8 direções, mantendo a proporção entre as direções.

### Cenário, cena e cutscene (módulos 05, 06, 09, 14, 15 e 16)
- **Mark Ferrari:** cenas de fundo com luz e atmosfera fortes; animação por cor em vez de quadros.
- **Sea of Stars:** enquadramento de cinema, movimento ambiente sutil (folhas, água, poeira), coerência de cor.
- **Penusbmic (estudo de cena):** montar uma cena com uma "afirmação" clara, do tile ao conjunto.
- **Slynyrd (top-down):** tiles, objetos, construções e interiores.
- **Slynyrd (Pixelblog 62):** horizonte em faixas primeiro; longe = mais claro, menos saturado, puxado para o céu.
- **FreeGameSprites:** sobreposição, perspectiva atmosférica, gradiente de detalhe (longe = 2 tons).
- **Vampbyte / Etherington Brothers:** frente, meio e fundo; foco no meio; composição por silhuetas e diagonais.
- **Estudos de urbanismo do sertão (Boqueirão do Curema):** capela e largo primeiro, uma rua, traçado irregular.
- **Linguagem de cinema (Adobe, Videomaker, Vimeo, Descript):** aberto estabelece, médio conversa, fechado emociona;
  câmera baixa = poder, alta = fragilidade; alternar tamanhos de plano dá ritmo.
- **Slynyrd (Pixelblog 23 e 28):** parallax em pixel inteiro; várias camadas simples > poucas detalhadas.
- **Kits modulares (Kenney, itch.io, 2dgameartguru):** peças que recombinam, ponto de apoio consistente.

## Quando os mestres divergem

| Tema | Divergência | Escolha do Eras |
| --- | --- | --- |
| Contorno | Uns usam contorno preto em tudo; outros, contorno colorido ou nenhum | Contorno `#1A1515` em personagem e item; cenário sem contorno preto |
| Proporção | Cabeça de 1/3 a 1/2 do sprite (RPG clássico) × proporção mais adulta | Adulto, 6–6,5 cabeças |
| Dither | Uns evitam; outros usam como textura | Sem xadrez; textura por clusters |
| Cores | Paleta mínima × paleta ampla | Paleta B2, até 16 cores por personagem |
