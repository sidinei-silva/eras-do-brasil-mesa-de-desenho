# 04. Perspectiva top-down 3/4

## A projeção do Eras

- **3/4 de cima, ortográfica** (sem ponto de fuga, sem isométrico).
- O **chão** é visto de cima.
- Tudo que tem **altura** mostra **o topo** e **a face da frente**. As laterais quase não aparecem (no máximo 1–3 px na sombra).
- Profundidade no eixo Y: **mais embaixo na tela = mais perto** da câmera.
- Toda peça do jogo segue **a mesma projeção**. Misturar projeções é o erro que mais denuncia arte amadora.

## Como desenhar altura

1. A altura "real" vira altura na tela. Uma parede de 3 m é desenhada para cima a partir da linha do chão.
2. O **topo** de um objeto é desenhado **acima** da face da frente, encurtado (achatado).
3. Um telhado de duas águas, de frente: a água de trás aparece como uma faixa achatada em cima; a água da frente ocupa a maior parte do telhado e desce até o beiral.
4. Um objeto redondo (pote, poço) tem o topo como **elipse achatada**, não círculo.

## Linha de chão e pivô

- Cada objeto tem uma **linha de chão** (onde encosta). O pivô (ponto de ordenação) fica nela.
- O personagem atrás do objeto (mais acima na tela) é desenhado por trás; à frente (mais abaixo), por cima. Isso é o **y-sort** da Godot, não arte.
- A parte "alta" do objeto (telhado, copa) pode passar por cima do personagem quando ele está atrás.

## Escala: a mentira consistente

- Em jogos top-down, construções costumam ser **encolhidas** em relação aos personagens: pequenas por fora, espaçosas por dentro. Isso é aceito pelo jogador.
- O que **não** pode encolher: aquilo que o personagem usa. A **porta precisa caber o personagem** (altura da porta ≥ altura do personagem, ou bem próxima). Janela e cerca se medem pelo personagem.
- Defina a escala uma vez e mantenha em todas as peças.

## Como aplicar no Eras

- Boneco: ~32 px. Porta: **34–38 px** de altura. Parede da frente: ≥ 48 px. Cerca: ~16 px (bate na cintura). Casa pequena: 6–7 tiles de largura, ~6 de altura (tabela completa no módulo 06).
- Telhado de telha canal: as telhas correm de cima para baixo, encurtadas no topo.
- Curral: cerca na frente vista de frente; cerca do fundo vista de frente também, mais acima na tela (nunca "planta baixa").

## Erros que a IA costuma cometer

- Curral ou cerca desenhados como planta baixa (vistos de cima), ao lado de uma casa vista de frente.
- Topo de pote como círculo perfeito.
- Porta menor que o personagem.
- Telhado sem a faixa da água de trás, parecendo uma parede marrom.
