# 06. Objetos e construções

## Objeto não é tile

- **Casa, árvore, cerca, pote, mandacaru, curral, poço: são sprites (objetos)**, colocados por cima do terreno. Não entram no TileMap como tiles.
- Motivo: o objeto precisa de **y-sort** (o personagem passa atrás e na frente), colisão própria e, às vezes, uma parte que fica por cima do personagem (telhado, copa).
- A **base** do objeto (a área que ele ocupa no chão) respeita a grade de 16 px. A altura pode passar alguns pixels além da grade.
- Exceção: estruturas longas e repetitivas (muro comprido, cerca muito longa) podem ser **peças modulares** que se encaixam (reta, canto, ponta, porteira).

## Como entregar um objeto

- Um arquivo por objeto, com o **pivô na linha de chão** (centro da base).
- Fundo transparente.
- Sombra projetada numa **camada separada**, para poder ligar/desligar ou trocar à noite.
- Se o objeto tiver parte que cobre o personagem (telhado, copa), separe em **duas camadas**: `base` (fica atrás do personagem quando ele está na frente) e `topo` (sempre por cima).

## Construções

1. **Planta primeiro:** decida quantos tiles a casa ocupa no chão (ex.: 5×2 tiles de base).
2. **Altura da parede da frente:** **no mínimo 48 px (3 tiles)**, do chão ao beiral. O beiral fica **12–16 px ou mais acima da cabeça** do boneco de 32 px: o boneco de braço levantado (~40 px) não pode tocar no telhado. A casa tem que parecer espaçosa para ele.
3. **Telhado:** desenhado acima da parede, com a água de trás achatada em cima, o beiral fazendo sombra (oclusão) na parede, e o volume da telha seguindo a luz.
4. **Porta e janela:** dimensionadas pelo personagem. A porta tem que caber o personagem.
5. **Imperfeição com propósito:** telha torta, telha nova de outra cor, reboco caído mostrando taipa, mancha de umidade. Mas sem exagerar: 2 ou 3 detalhes fortes, não 15.
6. **Detalhes de vida em volta** (objetos separados): pote, banco, lenha, varal, tramela.

## Natureza

- **Árvore:** tronco (cilindro) com raízes que encostam no chão, copa em **cachos** (várias esferas), sombra projetada grande e suave. Na caatinga: galhos tortos aparecendo, copa rala, alguns galhos secos.
- **Mandacaru:** colunas verticais com volume de cilindro e costelas (linhas verticais de luz e sombra), espinhos só sugeridos.
- **Pedra:** forma irregular, topo claro, face média, base escura; divide matiz com o chão.
- **Arbusto/capim:** cachos pequenos, poucos tons, contorno irregular.

## Escala no Eras (boneco de 32 px)

| Objeto | Base no chão | Altura |
| --- | --- | --- |
| Casa de taipa | 6–7 × 2–3 tiles | ~6 tiles (com telhado); parede da frente ≥ 48 px |
| Porta | 1 tile de largura | 34–38 px, com parede livre entre o topo da porta e o beiral |
| Beiral | — | ≥ 12–16 px acima da cabeça do boneco (≥ 44–48 px do chão) |
| Árvore da caatinga | 1–2 tiles | 3–4 tiles |
| Mandacaru | 1 tile | 2–3 tiles |
| Cerca (módulo) | 1 tile | ~16 px |
| Pote | < 1 tile | ~10–14 px |

## Erros que a IA costuma cometer

- Fazer a casa como bloco de tiles do chão.
- Porta menor que o personagem.
- Copa de árvore como uma "bola" única.
- Detalhe demais espalhado (vira ruído) em vez de 2–3 detalhes fortes.
