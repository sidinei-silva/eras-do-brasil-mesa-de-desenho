---
name: pixel-art
description: Use sempre que for desenhar, corrigir ou revisar pixel art no repo da mesa de desenho (tile, objeto, boneco, cena de teste). Traz as regras de câmera e escala, as técnicas, o ciclo de revisão e o checklist.
---

# Pixel art no Eras do Brasil

Esta skill não substitui o `AGENTS.md` nem a direção de arte (`../eras-do-brasil/docs/direcao-de-arte.md`). Ela ensina **como** desenhar dentro delas. Se algo aqui contradisser a direção de arte, vale a direção de arte; avise o Sidinei.

## 0. Antes de desenhar

1. Leia o `AGENTS.md` e a direção de arte.
2. Abra a paleta pedida (`.gpl`). Nenhuma cor fora dela.
3. **Olhe as imagens de `references/style/`** (veja o `refs.txt`). Escolha 1 ou 2 como alvo de traço e diga quais na resposta. Elas são só para estudo: nunca copie, recorte ou entregue pixel delas.
4. **Estude a academia** (`academia/00-curriculo.md`): no início da sessão leia os módulos 01, 03 e 04; antes de cada peça, o módulo do tipo dela (05 terreno, 06 objeto/construção, 08 personagem) e o 07 (materiais). Diga na resposta quais leu.
5. Confirme qual **peça** vai desenhar. Uma peça por vez: um tile, um objeto ou um boneco. **Nunca pinte uma cena inteira** como imagem única; cena é montagem de peças na Godot.

## 1. Câmera (uma só, sempre)

- Vista **3/4 de cima** (ortográfica, não isométrica): o chão é visto de cima; tudo que tem altura mostra **o topo e a face da frente**.
- Casa: telhado visto de cima e um pouco de frente, parede da frente visível, porta e janela na parede da frente. Nunca a casa "de frente" com o chão "de cima" ao lado.
- Cerca, curral, árvore, pedra, pote: todos com topo + frente, na mesma inclinação.
- Luz vem de **cima à esquerda**. Toda peça tem sombra na mesma direção.
- Todo objeto que encosta no chão tem **sombra projetada** no chão, para não parecer colado.

## 2. Escala (tabela fixa)

| Coisa | Tamanho |
| --- | --- |
| Tile | 16×16 px |
| Pessoa (boneco) | ~32 px de altura (2 tiles) |
| Porta | **34–38 px de altura** (cabe o boneco com folga), ~14–16 px de largura; parede livre entre o topo da porta e o beiral |
| Janela | ~10–12 px |
| Parede da frente | **≥ 48 px** (3 tiles) do chão ao beiral |
| Beiral | **≥ 12–16 px acima da cabeça** do boneco de 32 px; o boneco de braço levantado (~40 px) não toca no telhado |
| Casa pequena (taipa) | **6–7 tiles de largura, ~6 de altura** (com telhado) |
| Árvore da caatinga | 2–3 tiles de largura, 3–4 de altura (maior que gente) |
| Mandacaru | 1–2 tiles de largura, 2–3 de altura |
| Cerca | 1 tile de altura (a pessoa vê por cima) |
| Pote, pilão, lenha | menos de 1 tile |

Confira a escala ao lado da casa aprovada (`references/environment/riacho_fundo/kit/casa_taipa/`) e do boneco base novo, quando existir.

## 3. Tile ou objeto?

- **Tile (TileMap, 16×16) é só terreno:** chão, caminho, água, margem, paredão, muro longo.
- **Casa, árvore, cerca, pote, mandacaru, curral são objetos (sprites)** por cima do terreno, com pivô na linha de chão e y-sort. A base respeita a grade de 16 px; a altura pode passar dela. Detalhes em `academia/05` e `academia/06`.
- Cada chão tem **3 a 4 variações**; peso visual uniforme; transições com borda irregular; teste 6×6 antes de entregar.

## 4. Técnicas

| Técnica | Regra |
| --- | --- |
| **Clusters** | Pinte em grupos de pixels da mesma cor (cachos). Evite **pixel órfão** (1 pixel sozinho de uma cor): ele vira ruído |
| **Forma orgânica** | Nada de retângulo perfeito em coisa natural. Pedra, copa, telhado e chão têm borda irregular, com degraus de tamanhos diferentes |
| **Sem simetria espelhada** | Mesmo objetos feitos pelo homem têm imperfeição: telha torta, reboco caído, tábua mais curta |
| **Jaggies** | Linha curva ou diagonal com degraus de tamanho crescente/decrescente regular (1-1-2-3, não 1-3-1-2) |
| **Banding** | Não alinhe faixas de tons diferentes lado a lado com a mesma forma; isso achata o volume |
| **Pillow shading** | Proibido sombrear "em volta" da forma. A sombra vem do lado oposto à luz |
| **Hue shifting** | Sombra puxa para frio (azul/roxo), luz puxa para quente (amarelo). Não é só escurecer/clarear |
| **Contorno** | Boneco e item: contorno `#1A1515` (regra do projeto). Cenário: sem contorno preto; use a cor mais escura da própria rampa do objeto |
| **Dithering** | **Proibido o xadrez regular** (cara de computador). Textura vem de cachos desenhados. Dither só em gradiente grande de céu ou água, e mesmo assim irregular |
| **Tons por material** | Base, sombra, luz e no máximo 1 detalhe (4 tons) |
| **Leitura** | Personagem mais contrastado que o chão. Chão é calmo; o detalhe forte fica nos objetos e no boneco |

## 5. Ordem de desenho de uma peça

1. **Silhueta** em 1 cor (forma e escala certas ao lado do boneco).
2. **Cores de base** por material.
3. **Sombra** (lado oposto à luz) e **sombra projetada** no chão.
4. **Luz** (lado da luz, só nas bordas que recebem luz).
5. **Detalhe** (textura em cachos, imperfeições).
6. **Limpeza**: tirar órfãos, corrigir jaggies, conferir paleta.

Camadas com nome, na ordem: `guia`, `silhueta`, `base`, `sombra`, `luz`, `detalhe`. A `guia` fica oculta no fim.

## 6. Ciclo de revisão (obrigatório, no mínimo 2 vezes)

1. Exporte a prévia ×8 e a peça em tamanho real ao lado do boneco.
2. **Abra e olhe a prévia** (Read na imagem).
3. Compare com as referências escolhidas no passo 0.
4. Passe o checklist abaixo e anote o que falhou.
5. Corrija. Repita.

Só entregue depois de pelo menos 2 ciclos.

## 7. Checklist

- [ ] Uma câmera só: topo + frente, mesma inclinação dos outros objetos.
- [ ] Escala bate com a tabela e com o boneco.
- [ ] Luz de cima à esquerda; sombra projetada no chão.
- [ ] Sem retângulo perfeito em coisa natural; sem simetria espelhada.
- [ ] Sem pixel órfão; jaggies regulares; sem banding; sem pillow shading.
- [ ] Sombra fria, luz quente.
- [ ] Sem xadrez de dither.
- [ ] Só cores da paleta pedida.
- [ ] Tile repetido em 6×6 sem padrão visível (se for tile).
- [ ] Lê bem em tamanho real (3×, 1080p) sem zoom.

## 8. Entrega

Como manda o `AGENTS.md` da mesa: `.aseprite` com camadas, `.png` em tamanho real, prévia ×8, `COMO-FOI-FEITO.md` curto. Na resposta: qual referência usou como alvo, quantos ciclos fez e **o que ainda ficou ruim e por quê**.
