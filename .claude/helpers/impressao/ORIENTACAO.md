# Diretor de Impressão — Lição: orientar a peça para quase zerar suporte

## Origem
- Reel do **Aquele 3D** (Instagram `DgvfTzzhew8`, dez/2026). Modelo usado: "mini Jesus" de **shredderrich** no MakerWorld.
  Números mostrados: sentado (como foi desenhado) **42% do plástico vira suporte, 35 min** · de cabeça pra baixo reto **18%,
  29 min** · de cabeça pra baixo **inclinado 20–22°: 1%, 27 min**.
- Impressão do chaveiro na Elegoo Centauri Carbon 2 (18/11/2026, 20 camadas, sem erro): primeira peça real do Diretor.
- Teste do `orientar.py` (20/12/2026) num boneco sentado de teste: 22% → 3% de suporte só mudando a posição.

## A regra (vale para todo boneco, estátua, miniatura)
1. **Procure a posição em que menos coisa fica no ar.** A impressora não imprime no vazio: tudo que fica em balanço precisa de suporte.
2. **Rampa se sustenta, teto não.** Parede inclinada até ~45° da vertical imprime sozinha; face virada para baixo (queixo, colo,
   barra de roupa, braço esticado) precisa de suporte.
3. **Virar não basta, inclinar resolve.** De cabeça pra baixo reto ainda deixa colo e mãos no ar. Inclinar 20–25° transforma
   esses "tetos" em rampas.
4. **Base pequena = BRIM ligado.** Se a peça fica apoiada em pouca área (topo da cabeça), liga o brim (aba de 5–8 mm) para não
   descolar nem tombar. Começar numa ponta não imprime: precisa de pelo menos uma pequena área plana.
5. **Ganha duas vezes:** menos plástico e menos tempo (no exemplo, 8 min a menos), e menos marca de suporte na peça.

## Quando NÃO usar
- A face que fica para baixo é a mais bonita (rosto). A marca do brim e da primeira camada fica ali. Rosto para cima, se der.
- Peça mecânica com furo ou encaixe: orientar pela resistência (camadas no sentido do esforço), não pelo suporte.
- Peça alta e fina inclinada: risco de balançar. Prefira a posição "mais estável" que o script também mostra.

## Como o Diretor faz (passo a passo)
1. Baixar o STL/3MF (MakerWorld, Printables, Thingiverse; respeitar a licença do autor, muitos são **não comerciais**).
2. Rodar: `python3 .claude/helpers/impressao/orientar.py peca.stl --salvar` (precisa de `pip install trimesh numpy`).
   Ele testa ~600 posições e mostra as 5 de menos suporte, com o giro em X/Y/Z, a altura, a área de apoio, o aviso de brim e
   a posição mais estável. O `--salvar` grava `peca-orientada.stl` já girada.
3. Abrir no fatiador (ElegooSlicer/OrcaSlicer). Conferir com o botão **Orientação automática** e com a prévia do suporte:
   o número do fatiador é o que vale. Suporte em **árvore (tree/orgânico)** só onde ainda sobrar balanço.
4. Brim ligado se o aviso aparecer. Fatiar, comparar gramas e minutos com a posição original e anotar no cartão.
5. Imprimir só com o OK do Roberto.

## Limites honestos do script
Estimativa geométrica (área em balanço × altura até a mesa), não fatiamento: serve para COMPARAR posições, não para dar gramas.
Não enxerga ponte nem detalhe menor que a malha. O OrcaSlicer/ElegooSlicer já tem orientação automática; o script ajuda a ver
o porquê, a pôr a posição estável lado a lado e a rodar em lote.

## Ideia de conteúdo (do próprio formato do Reel)
O Reel é uma simulação animada com antes/depois em números (42% → 18% → 1%). Formato replicável para uma página de impressão 3D:
"por que todo mundo imprime X de cabeça pra baixo", com o número do fatiador real como prova.
