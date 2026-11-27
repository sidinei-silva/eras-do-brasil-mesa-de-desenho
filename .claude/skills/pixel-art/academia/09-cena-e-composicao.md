# 09. Cena e composição

## A zona é maior que a tela

- A zona é um **mapa** (várias telas). A tela (640×360) é só a janela da câmera.
- Nunca desenhe uma cena como imagem única. A cena é **montada** na Godot com tiles (terreno) e objetos (sprites).
- Uma "cena de teste" serve para julgar as peças juntas, não para virar arte final.

## Montagem

1. **Terreno** (TileMapLayer): base, manchas, caminhos, margem.
2. **Detalhes de chão** (objetos pequenos sem colisão): tufos, pedrinhas, gravetos, espalhados à mão, em grupos irregulares.
3. **Objetos** (sprites com y-sort): casa, cerca, árvores, mandacaru, pote.
4. **Luz** (na Godot): tinta global do horário + luzes pontuais (lamparina, fogueira).

## Densidade e hierarquia

- **Pontos de interesse** em grupo: a casa com pote, banco e lenha em volta; o curral com o cocho e o boi. Entre os grupos, respiro de chão calmo.
- **Bordas da tela/zona** mais densas (mata, cerca, paredão) e **meio** mais aberto para andar.
- **Caminho** liga os pontos de interesse e guia o olho.
- Repetição quebrada: nunca 3 árvores iguais em linha; varie tamanho, versão e espaçamento.
- **Hierarquia de contraste:** personagem > objetos interativos > objetos de cenário > chão.

## Como aplicar no Eras (Riacho Fundo)

- Grupo da casa (casa, pote, banco, lenha, varal), grupo do curral (cerca, porteira, cocho), margem do rio com pedras e capim, mata de caatinga como borda de cima.
- Caminho batido da casa ao curral e ao rio.

## Erros que a IA costuma cometer

- Encher a tela inteira com o mesmo nível de detalhe.
- Espalhar objetos uniformemente (parece grade).
- Pintar a zona inteira caber numa tela.
