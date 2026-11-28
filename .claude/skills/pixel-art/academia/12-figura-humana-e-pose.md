# 12. Figura humana e pose

Fontes (ver 99-biblioteca): Slynyrd (Pixelblog 17 e 49), Arne Jansson (anatomia simplificada no pixel), Derek Yu
(construção do sprite por etapas), Penusbmic (personagem para animar) e o desenho de figura tradicional (linha de
ação, gesto, postura e proporção).

## A regra principal

Uma figura convence pela **postura** e pela **proporção**, não pelo detalhe. Uma pessoa encurvada, com proporções
certas e sem nenhum detalhe interno, lê melhor que uma pessoa cheia de detalhe com a postura errada.

## Ordem obrigatória (nunca pule etapas)

1. **Linha de ação:** uma curva única que atravessa o corpo da cabeça até o pé de apoio. Ela diz a intenção da pose
   (curvado, ereto, inclinado para alguém). Desenhe-a primeiro, numa camada `gesto`.
2. **Esqueleto (wireframe):** cabeça como círculo; coluna seguindo a linha de ação; ombros e quadril como duas
   linhas que se inclinam em sentidos opostos quando o peso está num pé; braços e pernas como segmentos com as
   juntas marcadas (cotovelo, joelho). Camada `esqueleto`.
3. **Linha de gravidade:** uma linha vertical que desce do pescoço. O pé de apoio (ou a bengala) precisa estar
   perto dela; senão a figura "cai".
4. **Volumes:** tórax como caixa ou ovo, pelve como caixa menor, membros como cilindros afinando. Camada `volumes`.
5. **Silhueta:** preencha tudo de uma cor e confira a leitura (módulo 13) **antes** de qualquer detalhe.
6. **Detalhe e luz:** só depois que a silhueta passou.

Faça o esqueleto como lista de pontos (cabeça, pescoço, ombros, cotovelos, mãos, quadril, joelhos, pés) e renderize
um "boneco de palito" para conferir antes de desenhar o corpo.

## Proporções em "cabeças"

| Tipo | Altura total | Observação |
| --- | --- | --- |
| Adulto ideal | 7,5–8 cabeças | alto e alongado; pouco usado em pixel art |
| Adulto do Eras (cena e jogo) | 6–6,5 cabeças | o "modelo de 6 cabeças" do Pixelblog 17 |
| Chibi | 2–4 cabeças | não usar no Eras |

Marcos (de cima para baixo, em cabeças): queixo 1; mamilos 2; umbigo e cotovelos 3; virilha e pulsos ~3,5–4;
joelhos ~5; pés 6–6,5. Os braços caídos vão até o meio da coxa. Ombros do homem adulto têm ~2 cabeças de largura.

## Posturas que contam história

| Personagem | Linha de ação | Corpo | Detalhe que vende |
| --- | --- | --- | --- |
| **Velho** | curva em C para a frente | costas arredondadas no alto, cabeça projetada à frente e abaixo dos ombros, joelhos levemente dobrados, passos curtos | bengala à frente, peso apoiado nela, mão grande em cima |
| **Imponente / ameaçador** | vertical ou inclinada sobre o outro | ombros largos, alto, capa ou roupa que alonga a figura | inclinar-se por cima do outro; a figura domina o espaço |
| **Medo / submissão** | curva para dentro | ombros encolhidos, braços perto do corpo, cabeça baixa | recuar um pé |
| **Confiança** | reta ou em S suave | peito aberto, peso num pé, quadril inclinado | mãos na cintura ou à vontade |
| **Trabalho (vaqueiro)** | diagonal de esforço | corpo inclinado para a ação | ferramenta na diagonal, fora do corpo |

## Peso e contato

- **Pé de apoio** embaixo do centro de massa; o outro pé pode estar à frente.
- **Ombros e quadril** inclinam em sentidos opostos (contrapposto) quando o peso está num pé; em pose neutra,
  ficam paralelos.
- **Bengala/apoio**: forma um triângulo com os pés; a mão fica em cima dela, e o braço desce reto até a mão.
- **Contato entre duas figuras** (mão no ombro): o braço sai do **ombro** de quem toca, nunca da cabeça; a mão
  pousa e "abraça" a forma do ombro; os dois contornos não se fundem — deixe 1 px de vão fora do ponto de contato.

## Mãos e pés em pixel

- Em figuras de 30–80 px, a mão é um **bloco** de 2×2 a 3×4 px; o polegar é 1 px de diferença na forma.
- O pé é um triângulo curto apontando para a frente; em silhueta, a ponta do pé e o calcanhar devem aparecer.

## Erros que a IA costuma cometer

- Desenhar o contorno direto, sem linha de ação e sem esqueleto: o resultado fica rígido ou "não humano".
- Braço saindo da cabeça ou do meio do tronco.
- Figura sem pé de apoio embaixo do centro de massa (parece flutuar ou cair).
- Proporção que muda entre versões (cabeça grande numa, pequena na outra).
