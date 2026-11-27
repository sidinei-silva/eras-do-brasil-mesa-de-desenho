# 02. Cor: paleta, rampa e hue shifting

## Conceitos

- **Valor:** o quanto a cor é clara ou escura. É o que dá forma e leitura. Uma imagem com valores bons funciona até em preto e branco.
- **Matiz (hue):** a "cor" em si (vermelho, azul).
- **Saturação:** a força da cor.
- **Rampa:** sequência de cores de um material, da mais escura à mais clara (ex.: telha: sombra, base, luz, brilho).
- **Hue shifting:** mudar o matiz ao longo da rampa, não só o valor. A sombra puxa para frio (azul/roxo), a luz puxa para quente (amarelo/laranja).

## Regras

1. **Só as cores da paleta pedida.** Se faltar cor, avise; não invente.
2. **Rampa de 3 a 4 tons por material:** sombra, base, luz e, no máximo, um brilho ou um detalhe.
3. **Hue shifting em toda rampa.** Sombra só mais escura, sem mudar o matiz, fica "suja" e sem vida.
4. **Saturação mais alta nos meio-tons,** mais baixa na sombra funda e no brilho.
5. **Contraste de valor entre materiais vizinhos.** Telha e parede precisam de valores diferentes, não só de matizes diferentes.
6. **Hierarquia de saturação na cena:** chão dessaturado; objetos um pouco mais; personagem e sobrenatural com mais.
7. **Cor viva só com função** (regra do projeto): seleção, alerta, tier, recompensa, sobrenatural.

## Teste do cinza

Converta a peça para escala de cinza. Se a forma some, o problema é de **valor**, não de cor. Corrija o valor antes de mexer no matiz.

## Como aplicar no Eras (paleta B)

| Material | Sombra | Base | Luz | Brilho |
| --- | --- | --- | --- | --- |
| Telha | `#3D261C` | `#A8703E` | `#B89976` | `#D8B67A` (pouco) |
| Cal | `#7B7880` (fria) | `#DADDD6` | `#F0E2B6` (quente) | — |
| Madeira | `#3D261C` | `#7C5A3A` | `#A8703E` | — |
| Chão de terra/ocre | `#7C5A3A` | `#9E7D52` | `#B89976` | — |
| Caatinga (folha) | `#3B4238` | `#69705A` | `#A3A585` | — |

Note: a sombra da cal é cinza-azulada (fria) e a luz é creme (quente). Isso é hue shifting com as cores que já existem.

## Erros que a IA costuma cometer

- Sombra só "mais escura do mesmo marrom".
- Materiais vizinhos com o mesmo valor (telha e madeira se fundem).
- Usar a cor mais saturada da paleta em área grande.
