# 10. Revisão e limpeza

A limpeza é um capítulo próprio em livros como o Pixel Logic: o desenho só fica bom depois de passes de correção.

## Testes de revisão (faça todos)

| Teste | Como | O que procura |
| --- | --- | --- |
| **Tamanho real** | Ver a peça em 1× e em 3× (tela de 1080p) | Se lê sem zoom |
| **Silhueta** | Pintar tudo de 1 cor | Se a forma é reconhecível |
| **Cinza** | Converter para escala de cinza | Se os valores separam as partes |
| **Espelho** | Inverter horizontalmente | Erros de proporção e inclinação que o olho já "acostumou" |
| **Repetição** | Tile 6×6; objeto 3 vezes lado a lado | Padrão visível |
| **Escala** | Peça ao lado do boneco | Porta cabe o boneco? Árvore maior que gente? |
| **Contexto** | Peça sobre o chão da região | Se combina com o chão e não "cola" |
| **Comparação** | Ao lado da referência de traço escolhida | Diferença de traço, densidade e luz |

## Passe de limpeza

1. Tirar pixels órfãos.
2. Corrigir jaggies (degraus irregulares).
3. Desfazer banding.
4. Conferir que só há cores da paleta.
5. Conferir a direção da luz em todas as faces e a sombra projetada.
6. Tirar detalhe que não acrescenta (menos é mais).

## Como relatar

Na entrega, diga: referência usada, ciclos feitos, testes que passaram, testes que falharam e **o que ainda ficou ruim e por quê**. Ser honesto sobre o que falhou é mais útil do que dizer que ficou ótimo.
