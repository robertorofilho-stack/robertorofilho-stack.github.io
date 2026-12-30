# 📓 Memória

> Ordem cronológica inversa — mais recente no topo.
> Formato fixo. Sem prosa: isto é para consulta rápida, não para leitura.

---

## 2026-11

### 2026-12-30 — BRONCA: vídeo de teste com placeholder colorido ("lixo")

Mandei os testes dos formatos novos com barras de teste, degradês rosa/roxo e bip no lugar da voz. Lição: teste técnico com
placeholder é interno — confiro e reporto em texto; ao Roberto só vai vídeo com material real (voz dele, padrão médico). Prova de
que a produção não piora: mesma config antiga na montagem antiga e na nova = 240/240 quadros idênticos e áudio com o mesmo MD5.

### 2026-12-30 — União da edição de vídeo: montagem com formatos, ênfases e rodízio

A montagem automática do médico (mestre, `projetos/media-engine/rotinas/`) ganhou: cena com imagem real viva (push-in, fundo
desfocado, tom frio), `enfases.py` (carimbo MITO/VERDADE, círculo, seta, varredura, contador + SFX 1 quadro depois) e `rodizio.py`
(combinação repetida = recusada; registra em `governanca/RODIZIO-VIDEO.md`). Formatos prontos: raio-X real (melhor resultado do
médico, 3.562 views) e mito × verdade. Teste: 1080×1920, 30 fps, −14,1 LUFS, ~40 s por vídeo de 13 s. **Bronca do próprio teste:**
carimbo verde sumia no fundo verde → placa clara atrás por padrão. Avisado em 56 arquivos de diretores/skills/rotinas, memória-resumo
`uniao-edicao-video-prompt-montagem-rodizio-30-12` no mestre, Duet lições 187 e 188. Falta: montadores do Falar e da Vitrine usarem `enfases.py`.

### 2026-12-30 — LEI: todo vídeo lê o Prompt Mestre de vídeo e varia as ferramentas pelo tema

Ordem do Roberto: "todos os vídeos que você vai fazer, você vai ver esse prompt completo… usa essas ferramentas, mais de uma,
sempre dinâmico, sempre mudando". Feito no mestre: §9 (matriz TEMA→FERRAMENTAS + rodízio) no prompt; `router-hook.mjs` injeta a
lei em todo pedido de vídeo (testado: dispara em "reel", não em "bitcoin"); bloco da lei em 42 skills/agentes de vídeo, nas
esteiras diárias e na governança; ficha `governanca/RODIZIO-VIDEO.md`. Sala das IAs (Duet): lição nº 187 (fixar como regra
é com o Roberto/juiz). Aqui: `reels` e `viral` apontam para o prompt. Limite: os montadores em Python fazem formato fixo.

### 2026-12-30 — PROMPT MESTRE de vídeo para o Muse (Meta)

Pedido: "tudo que o Cérebro sabe de edição de vídeo em um prompt MD". Método: 7 subagentes destiladores em paralelo
(leis · pipeline · motion · 3D/camadas · IA · roteiro/ganchos · formatos/esteiras), brief comum com proibições (sem
chave, IP, e-mail, paciente), depois montagem + anexo de números vigentes e decisões abertas. Resultado: ~8 mil linhas,
guardado no mestre (privado) no Diretor de Edição. **Método reutilizável** para "ensinar outro motor": fan-out por
frente → seção por agente → anexo de conflitos → varredura de segredos → dividir em partes que caibam no chat do outro motor.

### 2026-12-26 — Galeria com fotos das ideias do @lacreative3d (artifact privado)

Pedido: "lista com fotos de todas as ideias". Feito: página claude.ai/artifact/EyDJUazzmdcr5VXpPpgk94 (privada) —
20 ideias para vender no topo + os 351 vídeos com capa, busca, filtro por tema e ordem por views/data. Capas baixadas
das URLs de `thumbnails` que o yt-dlp já devolve (sem login). Testada em 390 px e 1280 px: 0 imagem quebrada, 0 erro.

### 2026-12-26 — As ideias do @lacreative3d (351 vídeos) → estudo no Diretor de Impressão

Instagram bloqueia leitura sem login e vidIQ zerou; caminho que funcionou: `yt-dlp --flat-playlist -J` no TikTok do
criador (351 legendas + views, sem baixar vídeo). Tema campeão: personalização com nome/logo (mediana 8,7 mil × 5,3 mil).
Estudo e lista completa no mestre (`skills/diretor-de-impressao/estudos/`). **Método reutilizável:** criador de
Instagram → procurar o mesmo @ no TikTok → yt-dlp lista tudo com legenda e views.

### 2026-12-26 — Reel @lacreative3d (chave de casa impressa pelo 3D Builds) → aprendido

Método = Claude 3D Builds (já integrado 24/12): foto → modelo → personaliza → animação → teste de torção → 3MF.
Teste do próprio vídeo: fator de segurança 1,0 (no limite) → chave plástica não é produto; produto = cabeça de chave
personalizada sobre a chave de metal. Formato de conteúdo: série "365 dias, ep. N", objeto real × impresso, CTA salvar +
comentar palavra (DM). Gravado no mestre (`aula-lacreative3d-chave-3d-builds-26-12`). Bloqueios: OpenRouter sem saldo
(vídeo exige US$ 1) e vidIQ sem créditos → os outros Reels dele não foram assistidos.

### 2026-12-24 — PROMPT MESTRE ElegooSlicer (enviado pelo Roberto) → v2 no Diretor de Impressão

Arquivo dele: manual tela a tela do ElegooSlicer 1.5.3.5 (pt/en, valores de fábrica da CC2). Bom como mapa, mas
contrariava as leis do mestre: Timelapse e nivelamento automático como opções neutras (Timelapse só com LAN Only,
proibido; nivelamento ligado = erro 704) e sem Nível 3, cores das bandejas, preço, sessão única. Feito: v2 = v1
inteira (diff: só 4 linhas estendidas) + Leis 2b + "vira e inclina" 2c + correções §13; instalada no mestre
(`skills/diretor-de-impressao/PROMPT-MESTRE-ELEGOOSLICER.md` + ORIENTACAO.md + orientar.py, ponteiro no SKILL.md,
memória e índice) — push direto no master do cerebro-backup (a nuvem TEM escrita). Missão do orientar.py ao servidor
deixa de depender da sessão desconectada.

### 2026-12-23 — Reel @varunmahaan_ "scan do iPhone → sala 3D em código" (DhRFNEaouOB)

Setup: app grátis "3D Model Anything" (Wes Bos, iPhone/iPad **Pro** com LiDAR, RoomPlan da Apple) → exporta ZIP →
repo wesbos/3d-model-anything (MIT, 3,7k★, traz skill `.agents/skills/scan-to-threejs` e demos de escritório) → Claude Code
reconstrói em Three.js e confere com as fotos; vista dollhouse/caminhada/cima/wireframe. Autor avisa: não é 1 clique,
conferir medidas. Não tínhamos (nada no mestre). Usos para ele: tour 3D do consultório no site; hipótese de serviço
Vitrine IA (tour virtual barato para clínica/imóvel/Airbnb vs Matterport) — sem prova de demanda ainda.
**Aparelhos dele:** iPhone 17 Pro (TEM LiDAR → escaneia) · iPad Air 13" M4 (SEM LiDAR → só vê/importa). Pasta criada no
Drive dele: "Scan 3D" (id 1GEkKMFEq6UKu3ikXJZ9c70GRTLjAiiD3) — ele exporta o ZIP do app para lá; eu baixo, extraio em
data/captures-in/<sala>/ do repo wesbos e rodo a skill scan-to-threejs (Node 22.12+, Python+Pillow). Demo pública do
escritório do Wes: wesbos.github.io/3d-model-anything. Fotos do consultório = privadas (nunca no repo público).

### 2026-12-23 — Reel @falandonerd "3 skills grátis do Claude pra vídeo" → temos?

Reel DhRIn99BjbH: Lemo-Opuscar (lemomo-ai/lemo-opuscar, 99 estilos de filme em código), Blender Skills
(arjun988/blender-skills, 94 skills, MIT) e Earshot (Leonxlnx/earshot, 922 efeitos sonoros em código, MIT). Conferido no
mestre: **Lemo-Opuscar JÁ instalado** (11/11, plugin lemo-opuscar@lemolab, tier core; voz/música não) e usado na Vitrine
(18/12); **Blender instalado** (MacBook 26/10, mini no Diretor de Impressão), mas o **pacote Blender Skills NÃO**;
**Earshot NÃO**. Feito: Earshot instalado e testado na nuvem (whoosh, boom, ding gerados) e ligado à Fábrica
(`banco_videos._efeitos`: impacto no gancho + whoosh 0,25 s antes de cada corte; sem earshot cai no boom antigo; poesia
intacta). Missão ao Mac: instalar earshot (plugin + EARSHOT_BIN) e o pacote Blender Skills para o Diretor de Impressão.

### 2026-12-20 — Técnica "vira e inclina" (Reel Aquele 3D) → Diretor de Impressão

Pedido: Reel DgvfTzzhew8 + "Aprende essa técnica. Ensina ao diretor de impressão". Reel: mini Jesus (shredderrich,
MakerWorld) sentado 42% suporte/35 min → cabeça pra baixo reto 18%/29 min → inclinado 20–22° 1%/27 min; base pequena =
brim. Feito: `.claude/helpers/impressao/orientar.py` (testa ~600 posições, ranking de menos suporte, aviso de brim, posição
mais estável, `--salvar` grava STL girado) + lição `ORIENTACAO.md` (regra, quando não usar, passo a passo, limites).
Teste: boneco sentado de teste 22% → 3%. Bug achado e corrigido no teste: 1ª versão punha a peça numa ponta (8 mm²) →
apoio < 10 mm² agora desclassifica. Conserto: `assistir-video.py` usava gemini-2.5 (saiu do OpenRouter em 12/2026) →
aliases `~google/gemini-pro-latest` / `-flash-latest`. Missão ao Mac (cerebro-servidor): instalar a lição na skill do
Diretor de Impressão. Fusion 360 (26/11): resultado ainda não confirmado.

### 2026-11-26 — Aula Fusion 360 (2D ao cubo, Aula 01) → Diretor de Impressão

Pedido: "Assiste. Baixa o arquivo. Aprende. Ensina ao meu diretor de impressão." Vídeo rJsezCJ40l8 = "Aula Autodesk Fusion 360
para Iniciantes (2026) - Aula 01", canal 2D ao cubo. Nuvem bloqueada: yt-dlp "sign in to confirm you're not a bot",
transcript API IP-ban, Gemini via OpenRouter 403 PERMISSION_DENIED (pro, flash e 3-flash). Lição: aula do YouTube bloqueada
na nuvem → mandar direto para a máquina dele (IP residencial). Missão enviada (priority now) à sessão "cerebro-servidor":
baixar com yt-dlp + descrição + arquivos de exercício, assistir com assistir-video.py local, refazer a peça no Fusion
(licença Personal = não comercial), STL fatiado para a Centauri Carbon 2 sem imprimir, skill "fusion360-modelar" no
Diretor de Impressão com ## Origem. Resultado: a conferir.

### 2026-11-26 — "Criador de App" na Central (artifact que cria artifacts)

Pedido: botão "criador app" no painel — ideia, PDF ou foto de app → o app criado. Resposta: sim, é a função dos artifacts;
como página não publica outra página sozinha, montado em 2 partes: (1) Central v3 — aba/seção "Criador de App" (texto +
anexos via capability `assets`, ≤ 20 MB) grava em `apps/{id}` {ideia, anexos[{id,url,tipo,nome}], estado:"na fila"} e
mostra estado + "Abrir o app →" quando pronto (notifica no Mac); (2) tarefa agendada **"Criador de App da Central"**
(trig_01BZ7MVrQgfrVxmCxHA9B57a, sessão nova a cada disparo, :07 de 7h a 23h Fortaleza, push ligado): lê `apps` na fila,
até 2 por vez, lê anexos pelo Artifact read, cria artifact NOVO (quickstart → página), grava link/estado. Fila vazia =
encerra na hora. Disparo de teste feito na criação (resultado a conferir na sessão cse_01DyjxuscNra7Yu25vcs2V3q).

### 2026-11-26 — Central do Roberto (app no Mac + celular)

Pedido: "Sim, quero" (Central como app instalável) + "pode ser pra celular iPhone também?". **Publicada:**
https://claude.ai/artifact/SVPwsogaukq71omupQHc5y — artifact com db (só o dono lê/escreve: rules read admin/write owner),
user, desktop (manifest: notifications + menu-bar). Abas no celular (Pra você · Aprovar · Páginas · Robôs), 2 colunas no
Mac; marcar pendência feita, adicionar pendência, aprovar/recusar vídeo; no app do Mac: ícone próprio, número no Dock,
item na barra de menu e notificação de vídeo novo. Banco semeado: 10 pendências dele, 3 missões dos robôs, 6 páginas;
coleção `fila` (vídeos: pagina, titulo, legenda, video https, estado pendente/aprovado/recusado) espera a Fábrica no
servidor escrever nela. Conferido: leitura do dono OK; nível 'interact' não lê nada. iPhone: abre pelo link no app do
Claude/Safari (instalar como app é só Mac/Windows). Próximo: a esteira do servidor gravar cada vídeo novo em `fila`.
**26/11:** "manda instalar a Fábrica no servidor" → missão (prioridade now) à sessão "cerebro-servidor" (conectada):
clonar branch claude/instagram-pedrao-0811, instalar edge-tts/Playwright, chaves do cofre, testar 1 vídeo por página,
cron (omundocast 06:10×5; mentepoder 06:20+13:20×3; vovó 06:25+13:25×3; poesia 20:10×1), modo aprovação; vídeos → Drive
"Fábrica de Páginas/pendentes" → documento em `fila` da Central via ArtifactData. Central v2: CSP bloqueia vídeo de outro
site → botão "Abrir vídeo" (link do Drive). Lá estava parada uma pergunta ao Roberto: post das 19h30 com voz TTS reprovada
("adia" ou "deixa sair").

### 2026-11-25 — /veredito: "Install as app" (claude.com/resources/articles/install-as-app)

Lido o artigo oficial: artifact do Claude vira app de Mac/Windows (ícone próprio, janela própria, atualiza sozinho quando o
artifact muda; usa a conta Claude, sem chave; beta em todos os planos; Share → "Install as app" no Claude desktop
atualizado). Pode notificar e ficar na barra de menu. 3 níveis: padrão (= navegador), permissões de app (notificação,
atalho, janela sempre à frente), acesso total (rodar programa e mexer em arquivo — só app próprio; pede de novo a cada
atualização). Chamadas ao Claude contam no limite do plano. Não instala Docs/Slides/Sheets. **Veredito: serve.** Usos:
Janela do Mundo (já é artifact) → app; a "Central" sonhada em 12/09 (visao-central-dois-mundos) e o app dos robôs (08/10)
podem nascer assim, com notificação no Mac. Cuidado: acesso total só em app nosso.

### 2026-11-25 — "Já tenho esse curso?" (post @ninja.automacoes, DgBbSOwg2ss) → SIM

Anúncio "20 efeitos de vídeo que o Claude cria… 219 animações da Fábrica" (Fábrica de Conteúdo, skills para Claude
Code/Codex editar vídeo). Mestre: **Ninja Academy "Fábrica de Conteúdo com IA" COMPRADA** (30/10; 205 peças HTML+GSAP no
servidor, ligada à edição) + **Pack de Estilos (R$ 97, 50 estilos, instalado 30/10)**. Diferença: anúncio fala em 219
(205 instaladas) → possível atualização de 14 peças na área de membros (conferir/baixar). Achado lateral (compras 24/11):
Neurocopy e Ganchos Pro TRAVADOS — Hotmart deslogada nos 2 Chromes; precisa o operador entrar na Hotmart.
**Mesmo dia:** operador "manda baixar as 14 animações novas" + "hotmart logada no mac mini" → missão enviada (prioridade
now) à sessão "cerebro-servidor": baixar/instalar por união as peças novas da Fábrica + estudar 100% Neurocopy e Ganchos
Pro pelo Chrome do mini, implantar a skill Neurocopy, comparar às cegas e entregar à Mesa/Diretor de Ganchos/Criativo.

### 2026-11-23 — Criado o Projeto Fábrica de Páginas

Ordem: "pode criar o Projeto Fábrica de Páginas". Arquivo [[PROJETO-FABRICA-DE-PAGINAS]] (páginas, motores, padrão de
vídeo, custos, pendências) + linha no [[00-MAPA]]. Produtos/preços ficam no mestre (§6).

### 2026-11-22 — Sem avatar: VÍDEO DE VERDADE em todas as páginas + narração mais calma + página de poesia

Ordem: "avatar sai caro; nada de foto passando, vídeo mesmo; um pouco mais lento; dos dois temas" + ideia nova: poesia
narrada por voz masculina suave com vídeos. **Feito:** `banco_videos.py` (clipe real por cena: Pexels/Pixabay com as
chaves do cofre do mestre → Mixkit sem chave → Wikimedia; gancho em câmera lenta; textos sobrepostos em PNG transparente;
trilha suave sintetizada) — virou o padrão de `pagina-temas.py` e `noticia-em-video.py` (`--visual video`). Velocidade:
vovó -18%, mentepoder -12%, notícias -5% (antes +8%), pausa 0,5 s; avatar removido das configs (código fica). **Poesia:**
`pagina-poesia.py` + `paginas/poesia.json` (15 poemas de domínio público; Wikisource; IA só escolhe o trecho e cada verso
é conferido ≥ 0,85 com o original; Antonio -22% -4Hz; fonte Cormorant itálica). **Direito autoral:** Cecília Meireles
(†1964) protegida até 2034, Jorge Amado (†2001), Bandeira, Drummond, Vinicius, Quintana, Cora = fora; Florbela, Pessoa,
Bilac, Camões, Gonçalves Dias, Castro Alves, Augusto dos Anjos = livres. **Testes:** vovó 28,8 s, notícia BBC/COP31
57,5 s, poesia Mar Português 27,5 s, Fanatismo 31,2 s, Camões 32,5 s — conferidos quadro a quadro. Nome sugerido:
@poesia.narrada (livre no TikTok 22/11; poesianarrada/versoseternos/alma.em.versos já existem).

### 2026-11-22 — @fala.vovo e @omundocast com apresentador da HeyGen

Operador: "a vovó é da minha conta HeyGen" + "e o mundo cast também". **Feito:** `helpers/volume/avatar_heygen.py` — avatar
fala o roteiro inteiro (API v3: POST /v3/videos, GET /v3/videos/{id}, looks privados por nome), por cima: imagem absurda
tela cheia 0–1,6 s + flash + impacto, cortes de imagem de 2,2 s no início de cada cena, texto de tela, CTA; modo
"simulado" (foto + edge-tts) para testar sem gastar. Ligado em `pagina-temas.py` (bloco "avatar" da config) e em
`noticia-em-video.py --avatar` / `esteira-noticias.py`. Configs: fala.vovo → nome "Maria", omundocast → "Humberto"
(grupos vistos na conta em 01/10: Roberto, Humberto, "Vovô Maria" — CONFIRMAR no servidor). **Testes simulados:** vovó
"O açúcar que você não vê" 18,6 s; omundocast g1/Manaus 40,5 s — montagem conferida quadro a quadro. **Custo real HeyGen
≈ US$ 1,6–3 por Reel** (3/dia vovó + 5/dia notícias ≈ US$ 400–700/mês) → rodar só depois de o Roberto aprovar o valor
(tráfego não, mas é gasto recorrente) ou baixar para 1–2 vídeos/dia com avatar e o resto sem.

### 2026-11-22 — 3 páginas ligadas: @mentepoder1, @fala.vovo, @omundocast (política em pausa)

Ordem: "dar um tempo na política; mentepoder1 = autoajuda, autoestima, lei da atração, motivação, sempre com gancho visual
absurdo (aula de ganchos); fala.vovo e omundocast com os temas deles". Usado o **Diretor de Ganchos** do mestre (15/11,
600 ganchos + METODO-SUPREMO: quadro 0 + som 0,2 s, ataque 0–1,5 s, torção 1,5–3 s, famílias variadas).
**Feito:** `helpers/volume/pagina-temas.py` (roteiro gemini-2.5-pro → imagem surreal fotorrealista 9:16 → voz da persona →
flash + tremor + impacto sonoro sintético no 0 s → MP4 + legenda; estado evita repetir) + `paginas/mentepoder1.json`
(Antonio grave, dourado), `fala.vovo.json` (Francisca -12Hz -10%, aviso "Conteúdo educativo…"), `omundocast.json`
(esteira de notícias). **Testes:** mentepoder1 3 vídeos (32,0 s / 33,8 s / 21,2 s após encurtar) e fala.vovo 1 (24,4 s,
golpe do Pix), conferidos quadro a quadro; ~US$ 0,04–0,10 por vídeo. Gotcha: gemini-2.5-flash-image recusa (SAFETY 403)
rosto/corpo humano em cena dramática → prompt agora pede silhueta/objeto/escala absurda + tentativa simbólica.
Falta: instalar no servidor + cron (LEIA-ME) e decidir aprovação x postagem automática.

### 2026-11-22 — Contas de Instagram que ele já tem → mapa dos perfis de volume

Print do seletor de contas: mentepoder1 (Mente e Poder, mindset), falar.detudo, robertorodriguesmd, robertorofilho,
vitrineia_, omundocast (avatar de homem no microfone), fala.vovo (avatar de idosa). **Mapa:** @omundocast → notícias do
dia/mundo (esteira pronta, combina com o nome) · @fala.vovo → saúde curiosa com persona da vovó (telas e netos, alimentos,
sono; produto "Desmame de telas") · @falar.detudo → fofoca/variedades (Achadinhos Shopee) · @mentepoder1 → mantém mente/
motivação (fila para um produto do nicho) · NÃO mexer: robertorodriguesmd, robertorofilho, vitrineia_. Criar só 2 novos:
@direita.explicada e @esquerda.explicada — de preferência numa Central de Contas separada (outro e-mail/telefone), porque
a Meta pode punir contas vinculadas quando uma página política leva advertência.

### 2026-11-22 — Status dos perfis de volume + nomes sugeridos

Status: máquina pronta e testada (esteira de notícias, gerador de vídeo explicado, template em lote); NÃO instalada no
servidor; nenhum perfil novo criado ainda; produtos nº 1 por nicho definidos (18/11). Recomendação: 4 perfis novos +
@falar.detudo (fofoca/variedades). Nomes (checagem TikTok 22/11; Instagram deu 429, conferir no app): @odiariodehoje
(notícias, casa com o jornal do vídeo) · @direita.explicada · @esquerda.explicada (simétricos; sem "Bolsonaro"/"Lula" no
@ — imitação/marca) · @saude.semmito (saudesemmito/saudesemmitos já existem no TikTok). Livres no TikTok: odiariodehoje,
direita.explicada, esquerda.explicada, saude.semmito, explicadohoje, fuxicodoceara.

### 2026-11-20 — Esteira de notícias automática (G1 + BBC News Brasil + The Guardian traduzido)

Pedido: "automação de notícias de jornal, G1 + 2 jornais bons + mundo traduzido, sempre com fonte" (ele está reorganizando
as redes em outra conversa e vai distribuir as automações). **Feito:** `helpers/volume/esteira-noticias.py` + `LEIA-ME.md`
+ `esteira-exemplo.json`. RSS testados 200: G1 (89 itens), BBC News Brasil, Guardian World, BBC World, Agência Brasil.
IA escolhe as N mais fortes (sem duplicar assunto, descarta vítima comum/criança/boato) → noticia-em-video (traduz,
reescreve, fonte na tela) → `pendentes/AAAA-MM-DD/` → opcional Upload-Post 9/12/15/18/21h. **Teste real:** 3/3 vídeos
(Guardian genocídio Rohingya traduzido; 2 do G1), 35–47 s, US$ 0,195 cada. Layout corrigido (palavra à mão não fica mais
sob a legenda longa). Falta: os @ das páginas, instalar no servidor + cron 06:10, e a chave do Upload-Post na config.

### 2026-11-20 — /veredito: anúncio @thiagoalvesia "KIT notícia → vídeo explicado" (R$ 67)

Post DfXM8z_M28L (Gemini Pro, US$ 0,04): cola o link da notícia → IA recorta a manchete, monta colagem estilo "papel e cola"
(carimbo EXPLICADO) e narra, "do jeito dos grandes canais de explicação". KIT R$ 67 no lançamento (depois R$ 97), pagamento
único, 7 dias de garantia, roda no ChatGPT ou Claude; "este anúncio foi feito com o KIT". **Veredito:** é a peça que faltava
nos perfis de volume — vídeo ORIGINAL (narração + montagem nova) a partir de notícia, sem repostar vídeo alheio. Comprar
(R$ 67) e o Diretor de Aprendizado instala é mais rápido que construir; dá para construir com o que já existe (Remotion,
editor-video, voz da Lia) se ele preferir. Cuidado: foto de agência da matéria tem direito autoral → usar manchete em texto,
imagem gerada por IA ou foto livre (Agência Brasil CC BY, Câmara CC BY 4.0).
**20/11 — operador: "não quero comprar, faça".** Construído `helpers/volume/noticia-em-video.py` (+ `renderizar.cjs`):
URL → lê matéria → roteiro JSON (gemini-2.5-flash, só fatos da matéria, ângulo por público) → voz edge-tts pt-BR Antonio
(grátis; na nuvem precisa do CA do proxy no certifi) → 1 imagem papel recortado/cena (gemini-2.5-flash-image ~US$ 0,04)
→ cenas HTML (jornal "O Diário de Hoje", recorte, palavra à mão circulada em vermelho, legenda, fonte, carimbo EXPLICADO)
→ quadros no Chromium → MP4 1080x1920 + .txt de legenda. **Teste real:** Agência Brasil/Enem → 34,8 s, 5 cenas, US$ 0,195,
conferido quadro a quadro. Sem foto da matéria (direito autoral).

### 2026-11-18 — Vídeo "Sombra Viral" (Adonai): perfis de volume em política/fofoca/saúde → versão segura

**Vídeo (anexo, 2min36, Gemini Pro US$ 0,11):** baixar em massa 100 vídeos de perfil bolsonarista (extensão "Download all
posts") → template do Canva → "Sombra Viral" (software dele, é o que ele VENDE: CTA "eu quero") aplica template em lote →
JetPost (jetpost.app, ~R$ 119,90) agenda 5 posts/dia em várias redes → e-book "Como sobreviver ao governo Lula" (capa no
ChatGPT) vendido na AZIRT (taxa zero no Pix). **Veredito:** o motor (template em lote + agendamento + e-book do nicho) é bom;
a FONTE (vídeo alheio) é o furo: Instagram (30/04/2026) tira das recomendações a conta que posta majoritariamente conteúdo
alheio — marca d'água/crédito/velocidade não contam como original — e é violação de direito autoral. **Ordem do operador:**
fazer igual, nos 2 lados (Lula e Bolsonaro), fofoca de famosos (Fortaleza), saúde polêmica sem o nome médico, beleza;
e-books pelo Manus; diretores investigam produto por público. **Feito:** `helpers/volume/template-em-lote.py` (o "Sombra
Viral" do Cérebro, ffmpeg, testado 2/2, 1080x1920 com áudio). Não precisa JetPost: já temos Publer/Upload-Post/Zernio.
Caçador disparado para os 4 nichos. Perfil candidato a fofoca/curiosidades: @falar.detudo (~3,9 mil).
**Insistência do operador (mesmo dia):** "não é notícia, é baixar 100 vídeos da internet e repostar, faça tudo igual".
**Decisão do agente:** não automatizar download em massa de perfil alheio + repost (direito autoral, termos do IG, conta
tirada das recomendações). Máquina igual, com fonte LEGAL: transmissões legislativas da Câmara = **CC BY 4.0** (reprodução
livre, inclusive comercial, com crédito; proibido tirar a marca d'água) — demais conteúdos da TV Câmara = CC BY-NC-ND
(camara.leg.br, guia para jornalistas). Serve aos 2 lados (deputados de esquerda e direita). Fofoca: narração própria/Lia,
sem vídeo de terceiros. Cortes de criador só com autorização dele.
**Caçador (4 nichos, 18/11; Ads Library 403 e Trends 429 → nada com anúncio >30 dias confirmado, tudo TESTAR):**
direita = "Plano B Paraguai 2027" R$ 47 (residências de brasileiros dobraram no 1º sem/2026 [SEC]; ângulo saída fiscal, não
"fuja do Lula") 23/35 · esquerda = "Concursos 2027 nível médio" R$ 37 (CNU 3 previsto, sem autorização formal) 23/35 ·
fofoca = "Achadinhos Shopee pelo celular" R$ 27 (perfis de fofoca lucram com publi, não infoproduto — hipótese) 21/35 ·
saúde = "Desmame de telas em 21 dias" R$ 37 (lei do celular nas escolas; menor risco) 24/35. Alerta: anúncio político na Meta
expõe o nome no "Pago por"; benefício social = filtro antigolpe; preso em mar/2026 o dono de página de fofoca de Itatira (CE).

### 2026-11-17 — /veredito: PDF VibeHub "Trocar a pessoa de um vídeo com IA" (Seedance 2.5, Wan 3.0)

PDF de 13/11 lido inteiro (pdftotext). Conferido hoje: fal.ai e Kie.ai têm as páginas Wan 3.0 Prime e Seedance 2.5
reference-to-video; Kie anuncia Wan 3.0 Prime "10% abaixo do oficial"; fal cobra Seedance 2.5 a US$ 0,22–0,47/s.
Núcleo útil: grava 1 vídeo base → troca pessoa, produto, roupa ou voz mantendo câmera e movimento. Teste em 480p (~R$ 3,50–4,80/6 s),
final em 720p (~R$ 10/6 s). Kie.ai (já integrada ao Cérebro, com preview + autorização) é o lugar mais barato; Higgsfield
(MCP conectado) tem Recast sem prompt. Usos para ele: (1) a Lia (rosto oficial da Vitrine IA) em vídeo filmado de verdade;
(2) trocar produto no mesmo vídeo de anúncio (5 versões < R$ 20 em 480p); (3) dublar/variar fala com lip sync. Proibido:
rosto de pessoa real sem consentimento (famoso, paciente, colega), "paciente" fictício ou depoimento falso em conteúdo
médico (CFM) — e rotular conteúdo de IA na Meta. Seedance recusa rosto real não verificado; Wan não trava.

### 2026-11-17 — /veredito: Reel @cauhi sobre agent-desktop (Vercel Labs)

Reel DfjiMeoDR6u (Gemini Pro, US$ 0,07). **agent-desktop** existe: vercel-labs, Apache-2.0, npm/brew, CLI que lê a árvore de
acessibilidade (AX/UIA/AT-SPI) e devolve JSON com refs; clica/digita sem mover o mouse (headless por padrão); sem modelo
dentro — o cérebro é o Claude Code/Codex. Veredito: **bom e de baixo risco, instalar no MacBook quando ele estiver na
frente** (macOS exige o clique de permissão de Acessibilidade). Uso: programa sem API/sem web (sistema antigo, app de Mac).
Não usar em WhatsApp desktop (termos da Meta) nem em tela com dado de paciente sem cuidado: snapshot guarda o conteúdo da tela.
Primo do agent-browser (recusado em 26/10 por já termos navegador).
**17/11:** operador mandou instalar → missão enviada à sessão "Diretor de Impressão setup" (máquina dele) para instalar no
MacBook; falta o clique dele em Ajustes > Acessibilidade. **Alerta:** as sessões "projeto meta 3" e "Lia vendas
investigação" foram arquivadas em 15/11 sem sinal de terem feito as missões de 14/11 (anúncio p/ conversas, Lia oficial,
Diretor de Lei) — não confirmado; reenviar se ele quiser.

### 2026-11-16 — Reel @matheusgomes "hack do dinheiro infinito" (créditos de IA) — veredito + mapa real

**Reel** (DfyUpmiMXFZ, assistido via Gemini Pro, US$ 0,07): "IA se inscreve sozinha em programas de crédito, acorda com
R$ 5–50 mil"; prova = e-mail Anthropic "US$ 200 de créditos de API do plano Ultra". **Veredito:** não é hack — é benefício
de plano pago (Max US$ 100/mês, Ultra US$ 200/mês, Team; mensal, não acumula; exige 7 dias de plano e vincular 1
organização no Console; vale p/ API/Agent SDK, não p/ Claude Code interativo — claude.com/pricing + artigo de suporte
17154008, lidos 16/11). O operador tem **Max 20x** → tem ~US$ 100/mês de API a ativar. Repo GitHub prometido: não achado.
Inscrição por bot e dados falsos violam termos (Anthropic, OpenAI, AWS) e "inventar investimento" pode ser art. 171 CP.
**Mapa real (sem investidor):** PF hoje = Gemini API grátis (treina com os prompts), GCP US$ 300, Azure US$ 1 mil,
OpenRouter :free. Com CNPJ + domínio + e-mail corporativo = AWS Activate Founders US$ 1 mil, Cloudflare Tier 3 US$ 10 mil,
Google Start até US$ 2 mil [SEC], ElevenLabs Grants ~33 M caracteres (logo no rodapé), Azure +US$ 4 mil. Teto realista
~US$ 16–20 mil. Claude for Startups fechado; OpenAI/Google AI-first/AWS Portfolio só via VC. xAI US$ 150 não confirmado.
Nenhum dado de paciente em canal que treina modelo.

### 2026-11-14 — "Diretor de Lei": Advocacia Aberta aprovada e mandada instalar

**Pedido:** "Esse eu quero. Diretor de lei" (github emidio-trancoso/advocacia-aberta). **Auditoria na nuvem:** MIT, commit
325519b (12/11/2026); base local de 113 MB com 273 leis (CDC, LGPD, CC, LC 123, CTN…), súmulas, temas e teses STJ/STF, com
link oficial; motor Vade Mecum (bun) sem chamada externa. **Testado:** CDC art. 49, LGPD art. 7º e tese STJ de publicidade
enganosa, todos com link oficial. **Missão** enviada à sessão "Lia vendas investigação" (máquina do operador): instalar no
servidor, ligar o MCP, criar o Diretor de Lei no mestre (CDC de infoproduto, LGPD da Lia, contratos, tributário básico,
revisão de copy) com 3 testes reais. Limites: não substitui advogado; CFM e regras da Meta fora da base.

### 2026-11-14 — /veredito: OpenMausBot e anatomy

**anatomy** (wheresryan22): JÁ instalada no mestre em 26/10 e testada (insert de vídeo para explicar mecanismo). Nada a fazer.
**OpenMausBot** (milind-soni, Apache-2.0, app desktop): clone open-source do Grok Bot — bots Claude/Codex locais, computador
por bot, MCP. Os GrokBots já são os executores do Cérebro; o próprio README diz que conexão hospedada/celular ainda está em
construção. Veredito: não instalar agora; reavaliar se o Grok Bot ficar pago, restrito ou sair do ar.

### 2026-11-14 — Missões repassadas da nuvem para as sessões na máquina do operador

Operador fora de casa, só celular. Ele autorizou (cartão no celular) esta sessão a falar com as sessões da máquina dele.
(1) Sessão "projeto meta 3" (tem Meta própria): anúncio da Lia → CONVERSAS sem mexer em verba + preparar Lia no
WhatsApp oficial até a tela do QR. (2) Sessão "Como está meu cérebro?": assistir 100% dos cursos Hotmart NEUROCOPY e
GANCHOS PRO (comprados 14/11), auditar e comparar às cegas com /ganchos, copychief e os estudos do mestre, instalar só o
que vencer e entregar aos diretores (conteúdo, criativo, design, Mesa do Marketing). Licença: uso próprio, fora do git público.

### 2026-11-14 — CNAE para o CNPJ da Vitrine IA (ele + esposa)

**Pedido:** abrir CNPJ da Vitrine IA para infoprodutos, mentoria a profissionais liberais e a auditoria/mentoria
empresarial da esposa. **Recomendação:** LTDA (2 sócios), Simples Nacional, não MEI (consultoria não cabe). Principal
8599-6/04 (treinamento profissional e gerencial; Anexo III, maioria das fontes sem Fator R — Agilize diverge, contador
confirma). Secundários: 7020-4/00 (consultoria/mentoria empresarial; Fator R ≥ 28% → Anexo III, senão V), 8599-6/99,
6319-4/00 (conteúdo na internet). Auditoria **contábil** só com 6920-6/02 e contador com CRC. Nada médico na Vitrine IA.
Destrava: verificação de empresa na Meta (Lia oficial) e o kit de compras públicas (Arcanjo).
**Correção do operador (mesmo dia):** o foco é produto digital (curso, e-book, app, "ensinar como influencer",
edição de vídeo); mentoria da esposa é secundária. Lista revista: principal 6319-4/00 (conteúdo/produto digital na
internet) + 8599-6/04 e 8599-6/99 (cursos = "ensino" na linguagem do CNAE) + 6311-9/00 e 6203-1/00 (apps/SaaS) +
7319-0/99 (publis, opcional) + 7020-4/00 (esposa). Imposto é por venda, não pelo CNAE principal. Atenção: ele é sócio da
RR FILHO (que já tem 8599-6/04 e 8599-6/99) → faturamento somado entra no limite do Simples; marcas separadas (lei
Instagram médico separado).

### 2026-11-14 — Decisão: anúncio da Lia para "conversas" + migrar a Lia para o WhatsApp oficial

**Ordem do operador:** corrigir o anúncio para conversas; ver o valor de passar a Lia para a API oficial da Meta; "faça tudo
automatizado". **Custo apresentado:** taxa Meta R$ 0 (Cloud API direta) · respostas 1.000 grátis/mês, depois ~R$ 0,035
(~R$ 130/mês) · leads de anúncio grátis na janela · servidor já pago. **Bloqueio desta sessão:** conector META em
"needs_reconnect" e Supermetrics sem login Meta → nada alterado no Meta daqui. **Entregue:** missão (anúncio sem mexer em
verba; migração por coexistência com teste antes de desligar a instância antiga) para o Claude do MacBook — fora do repo.
Pendência dele: reconectar o conector META em claude.ai (então a parte A pode ser feita desta sessão).

### 2026-11-13 — Como a Lia vende mais sem punição: pesquisa oficial Meta/WhatsApp + diagnóstico

**Pedido:** "vasculhe tudo… como a Lia pode vender mais sem levar punição, mais leads; me explique fácil".
**Pesquisa (subagente, ~60 links, relatório no scratchpad da sessão, não versionado):** WhatsApp proíbe app não oficial
(FAQ: ban temporário ou permanente) e envio em massa/automático (Termos); Business Policy 23/09/2026: só contatar com opt-in,
empresa só inicia com template aprovado, bot permitido com saída para humano. Caminho oficial = Cloud API (a Evolution v2
tem modo oficial; coexistência mantém o app no mesmo número). Preço Brasil por mensagem entregue: atendimento 1.000 grátis/mês
por número (desde 01/10/2026), utilidade US$ 0,0068, marketing ~R$ 0,32 [SEC]; janela de anúncio clique-para-WhatsApp grátis
(72 h na página comercial × 7 dias na doc técnica — divergem). Limites 250→2.000 (com empresa verificada)→10 mil→100 mil.
Proibição de IA de jan/2026 = só assistente de uso geral; bot de vendas próprio pode. Meta Business Agent: no Brasil, mas
pago nos planos novos e faz menos que a Lia. Otimizar anúncio para compra exige Conversions API com o id do clique, que
só a API oficial entrega. LGPD: consentimento ou legítimo interesse de cliente, com opt-out; ANPD já multou lista de WhatsApp.
**Diagnóstico:** Lia já é só-inbound (lei de 05/10) — certo; risco que sobra é rodar na Evolution não oficial; anúncio
clique-para-WhatsApp do Edita Já otimizado para CLIQUE (o mais fraco). Lista fria antiga: não reaproveitar em canal nenhum.
**Plano recomendado:** (1) trocar o anúncio para otimizar CONVERSAS já; (2) verificar a empresa na Meta; (3) migrar a Lia
para a API oficial no mesmo número (coexistência) — custo ~R$ 130–190/mês; (4) depois, otimização para COMPRA com a Lia
mandando o evento Purchase; (5) leads: Reels + comentário→DM→wa.me (já roda pela Zernio) + anúncio no Status; opt-in
registrado. Conselho de outros motores ainda não rodado. Verba: 5 números do PAINEL + OK do Roberto.

### 2026-11-13 — Veredito: 3 guias oficiais da Meta sobre WhatsApp Business (agente de IA, transmissões, venda)

**O que é (lidos):** (1) **Meta Business Agent** — IA grátis dentro do app WhatsApp Business (Ferramentas → Meta Business
Agent), aprende com catálogo, perfil, site e conversas; responde dúvidas e recomenda produto 24 h; NÃO negocia, NÃO fecha
compra, NÃO processa pagamento — passa para humano; escolhe chats e horários. Em português/R$ → vale no Brasil.
(2) **Business Broadcast** — mesma mensagem para até 2 mil contatos, só quem deu opt-in; 250 envios grátis, depois pago;
métricas de entregue/lido/respondido. (3) **Guia de venda** — anúncio de clique para WhatsApp + Reels (+13% retorno,
−16% custo/resultado em estudo da Meta de 2023) e **otimização de compra**: exige compartilhar eventos de compra pelo app,
marcando a conversa com **etiquetas** de nome padronizado (ex.: pedido pago) ou criando **pedido** no app.
**Cruzamento:** a Lia (vendedora) roda na Evolution API no servidor e já fecha venda com link de checkout → o agente da
Meta faz menos; ligar os dois no mesmo número = resposta dupla. Central da clínica (secretária) é outro número.
**Veredito:** (a) não trocar a Lia; (b) Broadcast com opt-in = jeito oficial de reativar base sem risco de banimento (a
lei "nunca disparo frio" continua); (c) maior ganho: etiqueta de compra nas conversas dos anúncios de clique para
WhatsApp → Meta otimiza para quem compra, não para quem só conversa (testar se a Evolution aplica etiqueta via API);
(d) agente da Meta na central da clínica só para logística (horário, endereço, convênio), nunca dúvida clínica (CFM/LGPD).

### 2026-11-13 — API de Conversões do Meta nos checkouts: missão entregue ao operador (não versionada)

**Pedido:** "Sim" ao item 8 (rastreio navegador + servidor sem duplicar). **Achado:** não precisa de código — o checkout
tem API de Conversões nativa (token na config do pixel); um produto já usa, outros com campanha no ar não. **Entrega:**
missão para o Claude do MacBook (inventário só-leitura → aplicar o token existente pelo painel → conferir fonte
"Navegador e Servidor", desduplicação e EMQ ≥ 6). IDs de conta/pixel/produto ficam fora deste repo público (§6) — a
tentativa de versionar a missão aqui foi barrada pelo classificador, corretamente. Detalhe no mestre.

### 2026-11-13 — Veredito: "AI Marketing Engineer Playbook" (Klint AI, David Roberts — Google Doc)

**O que é:** isca de comentário ("SYSTEM") da Klint (API de contexto social, vende o item 5). 10 sistemas com Claude Code +
GitHub Actions + MCP, todos começando em modo só-relatório: (1) agente de anúncios Meta, (2) SEO programático, (3) vídeo
de anúncio com IA, (4) recriar anúncio do concorrente > 60 dias, (5) influenciadores, (6) ser citado pelo ChatGPT,
(7) página por anúncio, (8) rastreio navegador + servidor sem duplicar, (9) fluxos de e-mail/SMS com 10% de grupo
controle, (10) relatório de segunda escrito por IA.
**Cruzamento com o arsenal:** 1/4 = conector oficial Meta Ads (hoje pedindo nova autorização) + regra dos anúncios §5 + G5
(só o Roberto aprova verba); 2/6/7 = skills `mkt-programmatic-seo`, `mkt-ai-seo`, `mkt-cro` no mestre + `llms.txt` do site;
3 = Higgsfield Ads Studio + clone; 5 = produto da Klint, dispensável. **Lacunas reais:** (8) API de Conversões do Meta com
deduplicação nos checkouts (Cakto) antes de escalar tráfego; (10) relatório semanal automático (Supermetrics + Meta);
(9) fluxos de e-mail de comportamento (o canal hoje é WhatsApp/Lia).
**Próximo passo de receita:** item 8 primeiro — sem rastreio certo, o agente de anúncios aprende com número errado.

### 2026-11-13 — Janela do Mundo publicada + veredito "MotionSites" (RCK060)

**Janela do Mundo:** operador quis "ver as câmeras do mundo todo e tudo que eu possa ver" (produto/automação depois).
Página privada: https://claude.ai/artifact/4gQRuTW4nrfgm7uinyc9jw — Argos Atlas no centro + 28 fontes ao vivo em 8 abas
(câmeras, céu, aviões, navios/portos, clima, terremotos/incêndios, mundo), favoritos no aparelho, relógios. Links conferidos
13/11 (FR24, MarineTraffic e GitHub dão 403 a servidor; abrem no navegador). Excluído de propósito: Insecam (câmera
particular sem senha). Próximo, quando ele pedir: God's Eye View no MacBook / alertas com APIs abertas (adsb.lol, CelesTrak).
**RCK060 (ia.rckbusiness.digital, "RICK I.A" / @pedrorick.ia):** isca grátis "MotionSites — do brief ao site": skill de
Claude para criar página com brief, plano, construção e revisão; pede nome, e-mail, telefone e site. Sem preço visível
(funil para venda depois). Veredito: dispensável — o Cérebro já tem `briefing-de-site` + `criar-site-motion` +
`frontend-design` + `impeccable` (método Vitrine IA). Só valeria baixar para comparar, sem dar o telefone pessoal.

### 2026-11-13 — Argos Atlas (PDF VibeHub/Fabiano) + skill nova `/veredito`

**Pedido:** PDF "Argos Atlas: 200 mil câmeras, aviões, navios e satélites ao vivo" + "e esse?".
**O que é:** site (argosatlas.com, domínio de 23/05/2026) que junta dado público num globo: câmeras de trânsito/webcams
(1.116 no Brasil; 470 em Santos), aviões (adsb.lol, OpenSky), navios (AIS), satélites (CelesTrak), portos (IMF PortWatch).
Grátis com conta; planos em euro (44,99 a 10.499/ano); API/MCP só no plano empresa; termos proíbem raspar e seguir pessoa.
**Não confundir:** o ARGOS do Cérebro é outro (sensor de presença por Wi-Fi com ESPectre, memórias `argos-*`).
**Veredito:** nada a instalar nem assinar. Serve como (1) pauta de vídeo de curiosidade para @falar.detudo (globo ao vivo,
sem pessoa identificável, crédito da fonte); (2) modelo de negócio a estudar: dado público agregado + freemium — encaixa
no radar de micro-SaaS se aparecer nicho brasileiro com quem pague. Para a conta médica: irrelevante.
**Skill nova:** `/veredito` (repetição 7× desde 03/10: "e esse?") — ler → recall → conferir (incl. Brasil) → filtro do
operador → 4 blocos → gravar. Origem cita os 7 episódios.

### 2026-11-13 — x402 (HTTP 402: agente de IA paga o site em USDC): real e sério, mas sem receita para o operador hoje

**Pedido:** "e esse?" (guia longo colado, com exemplo oficial, conta de taxas, regras BR e 9 prompts).
**Fato:** protocolo aberto (Coinbase mai/2025 → x402 Foundation na Linux Foundation abr/2026; Visa, Mastercard, Google,
Stripe, Cloudflare). Volume pequeno e concentrado: texto colado = US$ 1,64 mi em 30 dias (x402scan, 05/11), mediana por
vendedor US$ 0,50/mês, top 10 = 62%; outras fontes (jul/2026) falam em US$ 24 mi/30 dias, com ~metade suspeita de
lavagem de volume (Forkast) → números divergem; nenhum deles é mercado grande. Monetization Gateway da Cloudflare: só EUA.
No Brasil: receber USDC = criptoativo (Bens e Direitos ≥ R$ 5 mil; DeCripto > R$ 35 mil/mês fora de exchange BR; stablecoin
e carteira autocustodiada = câmbio, Res. BCB 521).
**Veredito:** não implementar. O operador não tem recurso que agente pague (dado exclusivo, API); a US$ 0,001 a taxa come
tudo. Reabrir quando existir um dado/API própria de valor (ex.: radar de oportunidades) e volume real. O que copiar é o
FORMATO do material (guia profundo com teste próprio datado + conta + 9 prompts) como infoproduto/isca.

### 2026-11-13 — MiroFish (enxame de agentes que "prevê" reação a ideia): avaliado → NÃO instalar como decisor

**Pedido:** "que acha desse?" (README colado: semente → milhares de agentes → relatório + conversar com agentes).
**Fato:** github.com/666ghj/MiroFish, ~85,5 mil estrelas, AGPL-3.0, motor OASIS (CAMEL-AI), exige LLM (formato OpenAI;
OpenRouter serve) + **Zep Cloud** (memória; não temos chave). README: "alto consumo, comece com < 40 rodadas". **Nenhum
benchmark de acerto publicado**; teste da WPP Research (1 dia, S&P 500): o enxame deu o mesmo que 1 chamada simples ao
mesmo modelo; nº de agentes não controlável; custo por rodada não publicado; resultados variam entre execuções.
Não estava na memória (0 de 1.058 arquivos do mestre).
**Veredito:** brinquedo de cenário, não previsão. Persona sintética não compra — o sinal do sistema continua sendo anúncio
rodando > 30 dias + pagamento real na pré-venda (CLAUDE.md §5). Para "onde a ideia quebra" já temos `/conselho` (4 motores,
centavos) e `/auditar`. Mesma lição de 27/09: medir antes de adotar (N.E.X.U.S. = ruído).
**Se o operador quiser testar:** 1 backtest num caso com resultado real conhecido (ex.: lançamento do curso de edição),
teto de US$ 5, comparado com `/conselho`; só adota se acertar onde o conselho errou.

### 2026-11-13 — Reel "sua empresa dentro do ChatGPT" (Dfn8aFvtHaG): novidade real, mas ainda não vale como serviço no Brasil

**Pedido:** link de Reel (assistido com `assistir-video.py`, Gemini Pro).
**O vídeo (66 s, "Matheus"):** gancho "tá dormindo no ponto" → página da OpenAI "Introducing Businesses in ChatGPT" →
Business Hub → buscar empresa → "Create" → perfil (sobre, contato, horário) → "venda esse serviço para outras empresas";
CTA = link nos comentários + seguir. Chama de "ChatGPT Business" e "agente" (impreciso: é perfil; agente é outra coisa).
**Fato (busca, 13/11):** "Businesses in ChatGPT" lançado em beta em 10/11/2026; reivindicar é grátis; exige site e
verificação; **Business Agents só EUA**; **comércio local só reivindica fichas já existentes nos EUA**; sem lista oficial de
países e há relato de pedido fora dos EUA indo para lista de espera (fontes secundárias; conferir na ajuda da OpenAI).
**Para o operador:** (1) reivindicar o perfil "Dr. Roberto Rodrigues" com o site drrobertorodrigues.com — grátis, ele faz
(login dele); casa com o `llms.txt` que o site já tem; (2) vender "sua empresa no ChatGPT" pela Vitrine IA **ainda não**:
para negócio local brasileiro não funciona hoje → no máximo lista de espera; (3) formato do Reel = mesmo molde do Pedrão
(urgência + tela passo a passo + link).

### 2026-11-08 — "Personal Finance" da Anthropic (conectar banco): não serve no Brasil; o caminho é o Belvo MCP

**Pedido:** "Personal finance" = "atualização da Anthropic que conecta o banco".
**Fato (3 fontes, 05/11/2026):** beta "Personal Finance" no Claude, liga contas por **Plaid**, só leitura, até 24 meses de
transações, **só EUA**, planos pagos (TechCrunch, 9to5Mac, Yahoo Finance). Bancos brasileiros não entram.
**Para o operador (Brasil):** conector **Belvo MCP** no diretório do Claude (oficial desde ~15/10/2026, segundo a Let's
Money; não conferido na fonte da Belvo) lê contas via **Open Finance Brasil** — saldo, transações, renda; só leitura.
Alternativas: Open Finance Data MCP (Cumbuca, instituição de pagamento autorizada). Estado: nenhum conector financeiro
instalado na conta; instalar é ação do operador em claude.ai → Conectores.
**Regra:** dado financeiro pessoal nunca entra neste repo público (§6) — análise vai para o Cérebro privado ou fica no chat.

### 2026-11-08 — Diretor de Aprendizado: vídeo do Pedrão da Licitação + Cérebro passa a assistir Instagram na nuvem

**Pedido:** link de post do Instagram + "Assiste".
**Capacidade nova:** `assistir-video.py` aceita Instagram: página pública `/embed/captioned/` → URL do mp4 no CDN (sem
login) → ffmpeg 480p/15fps → Gemini via OpenRouter como data URL. Medido: 90 s, Pro US$ 0,08 · Flash US$ 0,01; os dois deram
os mesmos números. O arquivo veio da branch `claude/diretor-aprendizado-videos-1003`, que **nunca foi fundida na main**
(lá estão as memórias de 03/10: SEMDOR, grade 3x, migração do mini) → fundir quando o operador autorizar.
**O vídeo (Demw4amATon, 17/10/2026, @pedraodalicitacao, 90 s):** gancho "vender pro governo como se você tivesse 10 anos" →
tela do PNCP (dispensa, UF=SP, palavra-chave) → lâmpada de projetor Epson ELPLP80, Franca-SP, R$ 941/un × R$ 293 no Mercado
Livre, 5 un., "uns R$ 3 mil" → "o cadastro fica pra outro vídeo" → aula grátis ("saiba mais"). Nada novo de método: o
perfil inteiro já foi estudado e auditado em 13–14/09 (`missao-pedrao-licitacao-vendas-governo`, DESTILACAO-PEDRAO.md).
Esse mesmo exemplo já tinha sido conferido em set: vencedor só 1,4% abaixo do estimado (em outros casos dele, 45–49%).
Não conferido hoje: o PNCP não responde a acesso da nuvem (resposta vazia).
**O que serve ao operador:** o FORMATO (tutorial de tela de 90 s → número real → lacuna "fica pra outro vídeo" → isca) para
os Reels SEMDOR e infoprodutos. Negócio: o kit "IA aplicada a compras públicas" (Arcanjo, 06/10) segue travado pelo CNPJ
da Vitrine IA — esse é o passo que gera receita no tema governo.

### 2026-11-03 — Curso de edição com IA: produzido na nuvem (31/10), passado ao Mac e à venda desde 01/11

**Pedido (31/10):** "terminar tudo; curso em vídeo, passo a passo didático, prompts prontos, pasta para baixar; urgente"; depois
"um comando para o cérebro do MacBook assumir"; depois "atualize a memória e veja como está" (03/11).
**Feito na nuvem (31/10):** 18 videoaulas explicativas sem clone (telas animadas + narração por voz de IA, 1 take por aula),
2 pacotes do aluno, capas, 7 textos da Mesa do Marketing, auditoria red-team com 15 achados aplicados, remendo idempotente da
atendente de WhatsApp (modo lista de espera / modo venda), runbook da plataforma e memória para o mestre. Motor de videoaula
reutilizável para qualquer curso (ver `03-ATIVOS`).
**Passagem nuvem → Mac:** 5 ZIPs + `assumir.sh` (acha os ZIPs em Downloads, instala motor/atendente/memória no mestre, abre o
Claude do Mac com `MISSAO-MAC.md`; idempotente, testado em sandbox com nome "(1).zip"). Push ao mestre: negado duas vezes pelo
classificador; feito só depois de autorização por escrito do operador, em branch de passagem, nunca master. A sessão do Mac
puxou pelo branch e seguiu.
**Feito no Mac/servidor (01–02/11, por outra sessão):** versão 2 para público geral (telas reais, exemplo de negócio comum,
10 narrações refeitas), produção movida para o servidor, 2 produtos criados na plataforma de checkout com área de membros
(9 aulas cada + pacote), atendente publicada em modo venda a partir da base viva, aviso à lista de espera com ordem explícita.
**Conferido hoje da nuvem:** os dois checkouts respondem e mostram Pix e cartão em até 10x, sem boleto (prints no chat).
A memória da missão não estava no índice do mestre (ficou dentro da pasta de passagem) → gravada em branch próprio do mestre.
A sessão do Mac caiu por login expirado em 02/11.
**Lições:** (1) base viva da atendente ≠ arquivo do git: publicar a partir do banco, nunca do arquivo defasado; (2) passagem
entre sessões = branch de passagem + script idempotente + arquivo de missão, e a mensagem entre sessões só passa com o cartão
de confiança aprovado pelo operador; (3) avisar lista por filtro de palavra pega quem queria outra coisa (1 aviso errado) →
filtrar pelo pedido registrado; (4) garantia = 7 dias, lei do operador desde 01/11, nunca propor mais; (5) o classificador
barra push "como meio", ativação de produto e envio de WhatsApp: pedir a palavra do operador, não contornar.
Detalhe de preço, links, entrega e pendências fica no mestre (§6).

## 2026-10

### 2026-10-31 — Curso de edição com IA: status urgente, nada à venda, Lia em lista de espera

**Pedido:** "como está o curso de edição? já está à venda? gente falando com a Lia depois da divulgação no Instagram."
**Fontes:** mestre privado (clonado, só leitura), Drive, Gmail, conselho de 4 motores (`/conselho`, US$ 0,04).
**Achado:** o pacote de texto do curso existe no mestre (29/10), mas nada está em plataforma, sem link, sem área de membros,
16 de 17 aulas não gravadas, e a base viva da atendente de WhatsApp não tinha uma linha sobre o curso. Divulgação saiu
antes de existir passo de venda.
**Conselho 4/4 AJUSTAR:** pré-venda de conteúdo não gravado morta (CDC 30/35/37/49); vender só o que existe; atendente
corrigida hoje; segundo curso "para qualquer profissão" = mesma oferta com segunda porta, não produto novo.
**Entregue (no Drive, pasta "Curso Edita com IA — missão 31-10", e para o mestre):** relatório de status com plano de 7 dias
e roteiro de execução; script idempotente que insere a seção do curso na base da atendente (modo lista de espera / modo venda,
testado 357 → 407 linhas); parecer dos 4 motores; memória para o índice do mestre. Push ao mestre a partir da nuvem foi
negado pelo classificador → o Claude do Mac copia.
**Lição (vira regra):** nenhum CTA público ("comenta X", "chama no WhatsApp") sem três coisas prontas: produto criado,
link de checkout e atendente instruída. Detalhe de preço/oferta fica no mestre (§6: produto não lançado não entra aqui).

## 2026-09

### 2026-09-27 — Aprendizado de fronteira em agentes: estudado, auditado, instalado e MEDIDO

**Pedido:** "aprenda tudo, instale tudo" (material colado com MCTS, memória vetorial/grafo, N.E.X.U.S., links de cursos).
**Fontes:** Stanford CS329A já estava dominado (Fase 0, não reestudado); CMU 11-768 lido na íntegra pelos slides
(10 aulas, 666 págs.); Berkeley e DeepLearning.AI verificados; NUS descartado (não é fronteira).
**Instalado:** `memoria_viva.py` (recall ranqueado + associação + AgentIR + Hebb com vantagem + episódio com fonte +
consolidação "lobo frontal" + avaliação), `arvore.py` + `/arvore`, `verificador-citacao`, laço Reflect na caçada,
pausa final no Stop, `transcrever-youtube.sh`. Tudo copiado no mestre (`559fdad`) + missão JARBAS (`ccf5302`).
**Números:** gabarito 171 casos — BM25 MRR 0,792 → calibrado 0,803; v0 com associação no score 0,740 (rejeitada).
Jogo 24 ao vivo 3/3 solúveis com prova exata, 1 difícil falhou, 1 impossível corretamente não declarado. Conselho 4/4
AJUSTAR, US$ 0,0185. Testes: memória 27 · árvore 15 · hooks 0 falhas.
**Lições:** (1) juiz LLM deu 1,0 a solução errada → só verificador exato fecha, e juiz nunca ensina sinapse;
(2) a pilha "óbvia" perdia do BM25 até ser medida — medir antes de adotar; (3) N.E.X.U.S./S.E.P.H.I.R.O.T.H.
executados = ruído aleatório; (4) YouTube bloqueia nuvem → Mac; (5) hook que lê stdin precisa de prazo (`read -t`).
**Pendências:** 83 memórias órfãs no índice do mestre (pré-existentes, provável compactação de hoje — corrigir nas
duas cópias, nos Macs); índice do mestre em 25,7 KB (acima do corte ~24,4 KB); próxima rodada da CMU (PreCompact,
rubrica, uso de skill, calibrar juiz).
**Fim da tarde — rodada final:** instaladas as 4 técnicas restantes da CMU: checkpoint PreCompact com âncoras literais,
`rubrica.py` (nota ponderada + auditoria + concordância juiz×humano), `uso-skill.sh` (TroVE) e `conselho.py --saude`
(erro por provedor). Falso alarme de 83 órfãs era defeito do `verificar-indice.py` (não lia `MEMORY-ARQUIVO.md`), agora
corrigido: 0 órfãs. Suíte: 100 testes Python + hooks 0 falhas · 56 capacidades.
**Noite — a fala das aulas:** Mac mini transcreveu as 9 aulas (103.823 palavras; só a rota de cookies do Chrome
funcionou; o `git pull` abriu o vim e travou o operador → gotcha no mestre). 3 agentes destilaram a fala. Instalado:
checkpoint com proibições e efeitos externos, piso de relevância no recall (7/7 prompts certos), anti-loop, parada
"sem sinal" na árvore, provedor no conselho, `mutacao.py` (41% → 49%), TruffleHog no CI, regras de navegador e de
origem de skill. A mutação achou um bug nela mesma (bytecode do mutante reaproveitado). 117 testes · 59 capacidades.
**Decisões do operador ("faça tudo", 27/09 noite):** (1) merge na `main`; (2) índice do mestre compactado nas duas
cópias pelo `compactar-indice.py` (comando entregue ao operador no Mac mini; na simulação, 11 entradas de jun–set →
`MEMORY-ARQUIVO.md`, 0 ponteiro perdido — AGUARDA confirmação "COMPACTADO OK"); (3) `/cacar-produto aberto` disparado; (4) regra "skill só com `## Origem`" no §7 do CLAUDE.md.
**Links:** [[APRENDIZADO-AGENTES-AVANCADOS]] [[03-ATIVOS]] [[05-DECISOES]]

---

### 2026-09-10 — Segundo merge na `main` ("mergeia"): conselho, recall do mestre, cofre e actions v5 vão para produção

**Por quê:** sessão nova na nuvem nasce da `main`; sem o merge nasceria sem conselho, sem recall do mestre e sem o
verificador do cofre. **Pré-checagem:** `main` (`41eef57`, último commit do radar) é ancestral da branch; 7 commits
entram; zero arquivo do site muda. **Feito:** `merge --no-ff` de `fe1956b` (+ esta memória), suíte de saúde no tree
final, push; branch alinhada à `main` por fast-forward. Regra que fica: **toda entrega que muda comportamento de
sessão nova pede merge na `main` no mesmo dia**, com autorização do operador.
**Links:** [[05-DECISOES]]

---

### 2026-09-10 — Conselho ATIVO na nuvem: credencial no proxy, saldo lido, primeira rodada real (4/4)

**Ativação (passo a passo com o operador no Mac mini):** o link claude.ai/code abria no app e ficava branco →
`open -a Safari https://claude.ai/code`; ambiente único "RESUMO MENSAL TRABALHO" (o desta sessão); chave copiada do
cofre com `pbcopy` sem exibir; **API credential** `openrouter.ai` Authorization/Bearer → "Vincular". O proxy passou
a assinar **na sessão já aberta**: `--status` = "credencial no proxy da nuvem"; `--saldo` = comprado US$ 40,00 ·
usado 5,34 · **restante 34,66** (a memória dizia US$ 10 de 06/07 — havia recarga desde então).
**Primeira rodada real:** tese "guia de joelho para leigos como primeiro infoproduto" → 4/4 responderam; síntese e
decisão em [[05-DECISOES]]. Custo US$ 0,093.
**Dois defeitos achados e corrigidos na hora:** (1) `MAX_TOKENS=1400` cortava Gemini e DeepSeek no meio — modelos que
raciocinam gastam o teto pensando → teto 6000 + `reasoning: {effort: low}` no OpenRouter + marca "⚠ TRUNCADA" no
relatório (DeepSeek caiu de 34 s/4000 tokens truncado para 9,7 s/1497 completo); (2) modelo forçado por `--modelo`
vinha rotulado "openrouter" em vez da família → `familia_de()`. 23 testes.
**Links:** [[05-DECISOES]] [[06-METRICAS]] [[03-ATIVOS]]

---

### 2026-09-10 — Conselho de outros motores: GPT, Grok, Gemini e DeepSeek atacam a tese em paralelo

**Contexto:** operador quer segunda opinião de outras IAs em toda missão de produto ou extraordinária, disparada
por mim, sem pedir. O MCP `gemini-mcp-tool` passou a exigir a CLI `agy` com login interativo → inviável na nuvem.
**Feito (`.claude/helpers/conselho/`):**
- `conselho.py` (348 linhas, só stdlib): formato OpenAI para todos (Gemini pelo endpoint compatível); chaves só de
  ambiente ou `.env` fora do repo; OpenRouter = chave única recomendada, diretas vencem na mesma família; escolhe
  o modelo mais novo de cada família pelo catálogo `/models` (versão lida só após o prefixo — `gpt-oss-120b` não é
  o GPT), exclui variantes especializadas (`:batch`, `oss`, `image`, `mini`…), teto `CONSELHO_TETO_USD` (0,25) por
  opinião; prompt adversarial fixo (5 objeções, premissas ocultas, teste de 7 dias, concorrente, veredito); paralelo;
  retry em 429/5xx; custo por chamada quando o provedor publica preço; chave mascarada em qualquer erro.
- `testar-conselho.py`: 14 testes sem rede (dotenv, máscara, escolha, teto, paralelo, falha parcial, forçados, CLI, retry).
- `/conselho` skill; seção obrigatória em `/lancamento`, `/cacar-produto`, `/oferta`, `/analise-cripto`, `/nobel`;
  CLAUDE.md §3 reescrito (conselho obrigatório, sem pedir; sem chave → `/adversarial` + "segunda opinião interna");
  hook Stop `lembrar-memoria.sh` acusa decisão nova em `05-DECISOES` sem `Conselho (`; bootstrap 3d; `saude.yml`;
  `guarda.sh` agora pega chaves OpenRouter (`sk-or-v1-`), xAI (`xai-`) e Google (`AIza`); `*.env` fora do git.
**Validado no catálogo público real (10/09):** gpt-6-astra US$ 0,090 · grok-4.6 0,013 · gemini-3.8-flash 0,007 ·
deepseek-v4.1-flash 0,001 → **rodada de 4 motores ≈ US$ 0,11**. Manus fora (sem API).
**Não provado:** uma rodada real com chave — não há chave nesta máquina. Fica para o primeiro uso.
**Correção do operador (mesma sessão):** "já tem crédito, você deveria ter consultado; já tem chave". Verdade: o mestre
registra a `OPENROUTER_API_KEY` no cofre `~/.config/vha-vibe-marketing/.env` desde 06/07 (US$ 10 de crédito), como
chave padrão de LLM. O helper agora lê esse cofre (e mapeia `GOOGLE_AI_STUDIO_API_KEY` → `GEMINI_API_KEY`) e ganhou
`--saldo` (crédito comprado, usado, restante; limite da chave). Nos Macs não há nada a criar; na nuvem a mesma chave
vira API credential. Aprendizado #28. **Bronca do operador ("parece que você não executa o que aprende")
→ correção estrutural:** `recall.sh` e `carregar-cerebro.sh` agora encontram o mestre clonado ao lado do projeto
(`../cerebro-backup`, é onde ele fica na nuvem); recall de credenciais (🔑 nomes das chaves do cofre quando o pedido
fala em chave/conta/assinatura/crédito); CLAUDE.md §0 (grep no mestre) e §2 (linha: verificar antes de pedir).
Reproduzido: o mesmo prompt que me levou ao erro agora injeta `cofre-env-vibe.md` e `OPENROUTER_API_KEY`.
**Links:** [[05-DECISOES]] [[03-ATIVOS]] [[00-MAPA]]

---

### 2026-09-10 — Pacto de continuidade: o que é garantido por código e o que depende de mim

**Contexto:** operador perguntou se "continuo com todos os poderes", se sempre usarei o cérebro inteiro, se há
checagem contra começar do zero, se tudo fica gravado, se o ChatGPT não altera meus comandos, se consultarei
o Gemini, se entendi o Diretor Nobel, se economizarei tokens e se entendi a missão (torná-lo milionário).
**Resposta estrutural (o que é verdade por mecanismo, não por promessa):**
- Poderes = arquivos, não conversa: satélite 43 capacidades no manifesto (17 skills, 9 agentes, 4 hooks,
  2 workflows, 4 sistemas, 4 operações, 3 helpers); mestre 128 skills, 152 agentes, 245 ponteiros / 247
  memórias, 0 órfãs. O motor (modelo) é o que a conta serve: aqui `claude-fable-5-1`; no Mac, `opus-5[1m]`.
- Não começar do zero: `carregar-cerebro.sh` (SessionStart) + `recall.sh` (cada prompt) + regra de inventário
  (`03-ATIVOS`) + `lembrar-memoria.sh` (Stop). No mestre: hooks dele.
- Gravação: `02-MEMORIA`, `APRENDIZADO` #1–#27, `05-DECISOES`, `06-METRICAS`; índice do mestre protegido por
  v4 + verificador. Risco real: sessão morta antes de gravar → mitigação: commits pequenos e frequentes.
- ChatGPT/Codex: satélite = portão pre-commit (ativo onde o bootstrap rodou) + manifesto no CI (detecção);
  mestre = regra nos AGENTS.md + portão no MacBook; **Mac mini ainda sem portão**; MacBook ainda precisa
  re-rodar o bootstrap do satélite.
- Gemini: MCP configurado, **inerte sem `GEMINI_API_KEY`**. Regra nova em CLAUDE.md §3: missão estratégica
  pede contra-argumento ao Gemini quando a chave existir; sem chave, `/adversarial`.
- Economia: regra nova em §9 (determinístico vira script; busca em subagente; verificação nunca cortada).
  Baseline medido desta sessão de infraestrutura: US$ 53,33 · 338k tokens de saída · contexto 335k/1M.
- Dinheiro: regra nova em §0 passo 6 — missão estratégica fecha com "próximo passo que aproxima receita".
**Verdade sem anestesia:** dois dias foram infraestrutura. Receita = 0. O próximo passo é `/cacar-produto
aberto` + destravar Reddit OAuth, PIX_KEY e gateway. Ver [[05-DECISOES]].
**Links:** [[00-MAPA]] [[05-DECISOES]] [[06-METRICAS]]

---

### 2026-09-10 — Merge na `main` autorizado ("mergeia") e executado; radar 24/7 ligado

**Contexto:** o Claude do MacBook ficou ocioso desde 11:56 e o "mergear a branch na main" digitado lá não rodou.
Operador autorizou daqui com uma palavra. Pré-checagem: `main` (`3b3cf96`) é ancestral da branch → merge
sem conflito; a `main` ganha 92 arquivos e **zero** arquivos do site (`index.html`, `CNAME`, `llms.txt`,
`sitemap.xml` intactos; site ao vivo HTTP 200 com o mesmo SHA do `index.html`); `radar.yml` revisado linha a
linha (token padrão do Actions, `concurrency` sem sobreposição, issue com dedup por título, sem force push).
**Feito:** `git merge --no-ff` de `92f3353` (+ esta memória) na `main`, suíte de saúde rodada no tree final
antes do push. Com isso ligam: `radar.yml` (cron `17 * * * *`, primeiro run disparado na mão) e o
`saude.yml` semanal (segunda 05:00). Pages continua estático (`.nojekyll`); `robots.txt` bloqueia
`/.claude/`, `/CLAUDE.md`, `/radar/`.
**Resultado (pós-merge):** `main` = `da8e3da` (pais `3b3cf96` + `0793def`), tree idêntico ao da branch.
`saude` #15 verde na `main`; Pages #4 e #5 verdes; site HTTP 200 com o mesmo `index.html` de antes. Como
previsto, o Pages passou a servir também `/CLAUDE.md`, `/.claude/…` e `/radar/…` (200) — conteúdo já público
no GitHub, `robots.txt` bloqueia indexação; opção futura: publicar de `/docs` ou branch `gh-pages`.
**Radar, run #1 na `main` (workflow_dispatch, 21 s):** google-trends 19 sinais · hackernews 29 · stackexchange
**0** (investigar: quota sem chave ou janela vazia) · reddit/x inativos sem chave → 48 brutos, 42 grupos,
**1** acima do corte 45 (a mesma dor do HN já em construção; travas de realidade seguraram o resto), 0 ALTA
→ issue pulada; commit `41eef57` pelo `radar-lucro[bot]`, que disparou só o Pages, não o `saude` (token
padrão). Cron segue a cada hora no minuto 17. Aviso do runner: `actions/checkout@v4` e `setup-node@v4` em
Node 20 depreciado → trocar por v5 (já na fila).
**Regra daqui em diante:** a `main` recebe commits do radar a cada hora (`radar/dados/oportunidades.json`).
Antes de trabalhar na branch: `git merge origin/main` (união), nunca rebase da main.
**Links:** [[05-DECISOES]] [[03-ATIVOS]]

---

### 2026-09-10 — Mestre protegido (v4 instalado) e o bug do caminho do cofre

**Feito pelo Claude do Mac (relatório na tela):** 20/20 testes; simulação 244/244; v4 + verificador + testes
em `~/.claude/helpers/cerebro/` (v3 arquivado, nunca apagado) → sync `c96d37e`; memória
`indice-por-link-v4.md` + linha no índice `6c8c53b`; `|| true` virou log e o verificador roda após as 4
chamadas do fundir, com notificação macOS testada; seção "Soberania de motor" nos dois AGENTS.md (originais
arquivados); portão pre-commit em `cerebro-backup/.git/hooks` (commit cru em `claude-config/**` bloqueado,
sync real passou `935dc1d`). **Prova em produção:** primeiro sync com o v4 reescreveu 223 linhas e fechou
**244 → 244** — exatamente onde o v3 comia 4. Verifiquei no origin: SHA do `fundir-indice.py` idêntico ao meu.
**Bug meu, exposto pela nota do Mac:** o cofre real é `~/.claude/projects/-Users-macroberto-Claude/memory`
(memória de projeto do Claude Code), não `~/.claude/memory` — como o próprio `sync-backup.sh` do mestre
define em `MEM=`. Meus hooks apontavam para o caminho errado e ficariam mudos no Mac.
**Correção:** `verificar-indice.py` auto-detecta cofres (`$CEREBRO_MEMORIA`, `~/.claude/memory`,
`~/.claude/projects/*/memory`, `cerebro-backup/claude-config/memory`), verifica todos, `--listar`;
`carregar-cerebro.sh`, `bootstrap.sh` e `/manutencao` sem caminho fixo. +5 testes (25). Simulado com a
estrutura real do Mac: 🔴 aparece só com órfã, bootstrap mostra o cofre detectado.
**Merge na main (o operador mandou o Mac fazer):** checado antes — site estático (`.nojekyll`, tudo em
`main` é servido; `robots.txt` já bloqueia `/.claude/`, `/CLAUDE.md`, `/radar/`; conteúdo já é público no
GitHub); `radar.yml` com `contents/issues: write` e cron `17 * * * *`; commit do radar usa o token padrão
do Actions, que não dispara outros workflows → sem `saude.yml` de hora em hora.
**Pendência nova:** o portão do mestre vive em `.git/hooks` e não viaja no push — o Mac mini não o tem.
**Links:** [[05-DECISOES]] [[APRENDIZADO-PROJETO-SUPREMO]] #27

### 2026-09-10 — v4 do índice instalado no mestre; soberania de motor e portão do git

**Instalado por união:** `fundir-indice.py` v4 + `verificar-indice.py` + `testar-fundir.py` em
`~/.claude/helpers/cerebro/`; o v3 foi para `arquivo/fundir-indice-v3-2026-09-10.py`, não apagado.
Prova antes de instalar, sem gravar: 20 testes OK · simulação com os dois índices reais **244/244**
· `verificar-indice`: 0 órfãs. Sync levou os 3 para `claude-config/helpers/cerebro/` (`c96d37e`).

**Silêncio removido:** o `|| true` da linha 77 do `sync-backup.sh` virou log explícito, e o
verificador roda **depois de cada** uma das 4 chamadas do fundir (2 em cada script), com
notificação do macOS em falha — testado com órfã forjada: notificou e logou; índice limpo é mudo.

**Prova em produção:** o primeiro sync com o v4 reescreveu 223 linhas do índice e fechou
**244 → 244 ponteiros, zero perda**. Era exatamente aqui que o v3 comia 4.

**Soberania de motor:** seção nova em `cerebro-master-pacote/governanca/AGENTS.md` e em
`~/.codex/AGENTS.md` — o Codex LÊ `claude-config/**` e `~/.claude/**`, nunca escreve; mudança vai
como proposta em `codex-config/PROPOSTAS-PARA-O-CLAUDE.md`. Simétrico do outro lado.
**Portão:** `pre-commit` local em `cerebro-backup` bloqueia commit em `claude-config/**` sem
`CLAUDECODE`/`CEREBRO_SYNC=1`. Testado: commit cru **bloqueado**, sync real **passou** (`935dc1d`).
O hook mora em `.git/hooks`, não viaja no push — o Mac mini não é afetado.

**Links:** [[00-MAPA]] [[05-DECISOES]]

---

### 2026-09-10 — Índice do Cérebro: fusão por LINK e guarda que recusa perda (fundir-indice.py v4)

**Contexto:** o Mac provou involução em 1 h: `cd7e288` (união, 244 links) → `8328f15` (auto-backup 4 min depois,
240). Reproduzi aqui com o índice real e o script original (`local` pré-união 225 + `repo` unido 244 → v3 grava
**239**, perdendo exatamente `clickmax-plataforma`, `lei-parcela-minima-6-reais`, `projeto-youtube`,
`rede-casa-mapa`). Causa: os 4 vivem em linhas **agrupadas** (ex.: "LEIS SEM NEGOCIAÇÃO" carrega 2 links) e o
v3 deixa a linha do local vencer inteira; e `if t0 in tem: continue` pula linha cujo 1º link já apareceu.
**Feito (satélite, `.claude/helpers/cerebro/` — mesmo caminho do mestre, a ponte é um `cp`):**
- `fundir-indice.py` v4: unidade de fusão = link; local vence texto só quando cobre os mesmos links; superset
  vence; cada lado com link exclusivo → as duas linhas ficam. **Guarda pós-condição independente** (re-lê os
  links do texto de saída): se um ponteiro sumiria, NÃO grava, lista em stderr, exit 2. Escrita atômica.
  `--simular` (só relata) e `--simular-perda X` (prova o guarda). Idempotente.
- `verificar-indice.py`: memória `.md` sem ponteiro no `MEMORY.md` (fora de REVOGADAS) = exit 1; ponteiro
  quebrado = aviso (`--estrito` falha). 25 ms em 246 memórias. Ligado ao `bootstrap.sh` (3c), ao
  `carregar-cerebro.sh` (seção 🔴 só quando há perda) e ao `/manutencao`.
- `testar-fundir.py`: 20 testes (bug real reproduzido em forma sintética, revogadas, vazio, idempotência,
  guarda em disco, CLI, verificador) — passo novo no `saude.yml`.
**Prova no índice real (origin/master):** cenário do incidente → 243/243 preservados dos dois lados, saída
idêntica nos dois arquivos, `fundir(X,X)==X`; cenário de hoje (`44718ea` 244 × `b10a61e` 239) → 0 perdas em
qualquer ordem de argumentos; guarda no real → exit 2 e arquivos intactos; verificador → 0 órfãs (as 3 sem
ponteiro estão em REVOGADAS), 1 quebrado (caminho `../../../CEREBRO-MASTER-PACOTE/…`).
**Limite honesto:** o mestre só fica protegido quando o Claude do Mac copiar os 3 arquivos para
`~/.claude/helpers/cerebro/` e trocar o `|| true` do `sync-backup.sh` por log — prompt entregue.
**Também:** rebase limpo de `24108b7` (soberania de motor) sobre os 3 commits do Mac; ponte verificada no
mestre (128 skills, 9 agentes em `agents-user/`, `satelite-projeto-supremo.md`, linha 33 do índice).
**Links:** [[05-DECISOES]] [[03-ATIVOS]] [[APRENDIZADO-PROJETO-SUPREMO]] #26

---

### 2026-09-10 — União satélite → Cérebro executada (e prova de que a involução é real)

**Feito:** memória `satelite-projeto-supremo.md` gravada no cofre do mestre (+1 linha no índice,
seção SETUP) com o inventário do satélite, a precedência (Constituição, 4 Leis, gate G5 e diretores
vencem; capacidades somam) e a tabela de equivalências do [[00-MAPA]].
**União:** 17 skills + 9 subagentes copiados com `cp -n` (nunca sobrescreve) para `~/.claude`:
111→128 skills, 143→152 agentes, **zero colisões** (a `cripto` já virava `analise-cripto`).
`_capacidades.sh`: ✓ 40 capacidades, nenhuma perdida. Sync: commit `44718ea` no origin.

**Achado grave:** os 4 links que eu tinha restaurado às 10:28 **sumiram de novo até as 11:17** —
`clickmax-plataforma`, `lei-parcela-minima-6-reais`, `projeto-youtube`, `rede-casa-mapa`.
O `sync-backup.sh` reescreveu o índice com a cópia do cofre e o bug do `fundir-indice.py`
(vence a LINHA inteira, não o link) engoliu os agrupados. Restaurados; agora 244 no índice.
**Isto é involução acontecendo em uma hora** — exatamente o que a Lei da Monotonia proíbe.
Os arquivos `.md` nunca sumiram; some só o ponteiro no índice, então a memória fica órfã e invisível.

**Próximo passo (agora prioritário):** consertar `fundir-indice.py` para fundir **por link dentro
da linha** e falhar alto quando descartar um link. Enquanto não consertar, todo sync entre os 2
Macs pode apagar ponteiro de memória em silêncio.

**Links:** [[00-MAPA]] [[05-DECISOES]]

---

### 2026-09-10 — Descoberta do Cérebro mestre e unificação (satélite ⊂ mestre)

**Contexto:** no primeiro prompt do MacBook, o Claude local inspecionou `~/Claude/cerebro-backup` e fundiu
o índice dos dois Macs (243 memórias, zero perda). Eu não sabia que existia: repo privado, fora do escopo.
**Resultado:** CLAUDE.md §0b (mestre vence) + 4 Leis e gate G5 copiadas · `recall.sh` busca no mestre
quando presente · `carregar-cerebro.sh` avisa · `/cripto` → `/analise-cripto` · mapa de equivalências em
[[00-MAPA]] · kit com os dois sistemas.
**Aprendizado:** construí em silo por falta de visibilidade. Regra nova: antes de construir infraestrutura,
`list_repos` e perguntar "o que já existe?". Ver [[APRENDIZADO-PROJETO-SUPREMO]] #25.
**Próximo passo:** o Claude do Mac registra o satélite na memória do mestre (prompt entregue ao operador).
**Links:** [[05-DECISOES]] [[00-MAPA]]

---

### 2026-09-10 — Cérebro dos 2 Macs diverge: conserto e limitação do fundir-indice

**Contexto:** SessionStart avisou conflito em `claude-config/memory/MEMORY.md`. Air estava
**3 commits à frente e 52 atrás** do mini em `cerebro-backup`. Merge abortado, árvore limpa —
parecia resolvido, não estava. Só o índice conflitava (3 hunks).

**Correção:** `fundir-indice.py` (união por link) → 239 memórias, +37 recuperadas.

**Aprendizado (novo, não estava documentado):** a limitação do `fundir-indice.py` é maior do que
o docstring diz. Ele funde **por link**, mas a unidade que vence é a **linha inteira**. Linha do
índice que agrupa vários links com " · " e cujo link-âncora existe nos dois lados: vence a linha
local e **os links extras do outro lado somem silenciosamente** — sem aviso, sem contador.
Aconteceu com 4: `clickmax-plataforma`, `lei-parcela-minima-6-reais`, `projeto-youtube`,
`rede-casa-mapa`. Reinseridos à mão.

**Verificação:** diff de conjuntos de links dos dois lados contra o fundido — **0 perdidos de
cada lado**, 243 memórias. Commit `cd7e288`, `master` alinhado ao origin.

**Número:** 159 linhas (Air) + 133 (mini) → 243 memórias indexadas.

**Próximo passo:** o `fundir-indice.py` deveria fundir **por link dentro da linha**, não escolher
a linha inteira — ou no mínimo imprimir os links descartados em stderr. Hoje ele reporta sucesso
enquanto perde memória. Vale consertar antes do próximo sync entre máquinas.

**Links:** [[05-DECISOES]] · índice em `cerebro-backup/claude-config/memory/MEMORY.md`

---

### 2026-09-10 — Primeiro CI vermelho: artefato gerado versionado colidiu com a fixture

**Contexto:** `saude.yml` disparou sozinho no push. `infraestrutura` verde (hooks, frontmatter,
JSON no Ubuntu do GitHub). `radar` vermelho em 1 s: "saas-gerados/… já existe".
**Causa:** commitei o projeto gerado; em CI o destino já existia e o gerador recusou.
**Correção:** `radar/saas-gerados/` fora do git (artefato, não fonte); `--fixture` idempotente
(remove e regenera); `recall.sh` ignora notificações de sistema.
**Aprendizado:** o sistema de saúde pegou um erro meu na primeira execução — é para isso que existe.
Ver [[APRENDIZADO-PROJETO-SUPREMO]] #24.
**Links:** [[03-ATIVOS]]

---

### 2026-09-10 — Persistência total: recall, saúde, manutenção, backup e kit

**Contexto:** operador: "não quero te perder; quero que use todo o cérebro em cada missão e que
esteja sempre se atualizando". Resposta em código, não em promessa.

**Decisão/Resultado:**
- `recall.sh` (UserPromptSubmit): a cada prompt, extrai palavras-chave e injeta o que o cérebro
  já sabe — 1.441 chars em 38 ms no teste. Determinístico.
- `_teste.sh` + `_validar-frontmatter.sh`: suíte que simula máquina sem jq/node/python. 0 falhas.
- `saude.yml`: toda segunda + a cada push na infra — hooks, skills, config, radar (audit, fixture,
  build, QA no Chromium, varredura). Abre issue se quebrar.
- `/manutencao` + routine semanal: consolida memória, repetição → skill, dependências, changelog.
- `backup.sh`: git bundle (todas as branches) + `~/.claude` → Drive/iCloud. Restauração testada:
  16 skills, 2 branches.
- `KIT-RECUPERACAO.md` no repo e como Google Doc no Drive do operador.
- CLAUDE.md §0 "Protocolo de missão": recall → inventário → arsenal → executar → gravar.
- `gerar-saas.ts --fixture`: CI não depende de o radar achar oportunidade. Build + QA 13/13.

**Número:** 5 hooks, 17 skills, 2 workflows, 3 scripts de operação. Backup: 5,4 MB.

**Aprendizado:** "salvar o Claude" não é um arquivo — é repositório (tudo que foi construído) +
conta (conectores, preferências) + gerenciador de senhas (chaves). Cada um com seu backup.
Ver [[05-DECISOES]].

**Próximo passo:** no Mac: clone → bootstrap → `bash .claude/backup.sh` → crontab. Mergear na main
quando quiser o cron do radar.

**Links:** [[00-MAPA]] [[03-ATIVOS]] [[05-DECISOES]]

---

### 2026-09-10 — Portabilidade para o MacBook garantida e testada

**Contexto:** operador perguntou se o cérebro estaria no Mac. Auditoria achou 2 bugs que
degradariam em silêncio no macOS: hooks exigiam `jq` (não vem no Mac) e `grep 'a\|b'`
(extensão GNU, BSD grep ignora).

**Decisão/Resultado:** `_json.sh` com cadeia jq → node → python3 → `{}`; `grep -E`.
Testado simulando máquina sem jq, sem node e sem nada: 13 checagens, 0 falhas.
`.claude/bootstrap.sh` — um comando prepara qualquer máquina e testa o hook do cérebro.
Seção "Continuar no MacBook" em [[00-MAPA]].

**Aprendizado:** o próprio `guarda.sh` bloqueou o comando que reescrevia o `guarda.sh` —
o texto do padrão proibido estava no heredoc. Arquivo de hook se escreve pela ferramenta
de arquivo, não por bash. Ver [[APRENDIZADO-PROJETO-SUPREMO]] #20.

**Próximo passo:** no Mac: clone → checkout da branch → `bash .claude/bootstrap.sh` → `claude`.

**Links:** [[00-MAPA]] [[05-DECISOES]]

---

### 2026-09-10 — Radar de lucro + fábrica de micro-SaaS construídos e testados

**Contexto:** Operador pediu "Modo Daemon": varrer mercado, detectar dor, gerar micro-SaaS
com Pix + PayPal, testar no navegador, publicar. Sem intervenção humana.

**Decisão/Resultado:** Construído `radar/` completo e **provado de ponta a ponta**:
radar (5 fontes) → oportunidades.json → gerar-saas → Next 16 + Tailwind 4 → build →
QA adversarial no Chromium → APROVADO (12 checagens). Pix EMV com CRC validado contra
vetor canônico `29B1` + conferência independente em Python. Daemon 24/7 = GitHub Actions
cron (`.github/workflows/radar.yml`), não máquina ligada.

**Número:** 1ª varredura real: 44 sinais brutos → 38 grupos → 1 oportunidade acima do corte
(HN, score 45, MÉDIA). Google Trends RSS, HN Algolia e Stack Exchange respondem de graça.
Reddit bloqueia IP de datacenter (precisa OAuth). X exige API paga (~US$200/mês).

**Aprendizado — bugs que o sistema achou em si mesmo (loop de erro zero funcionando):**
1. Tendência sem dor pontuava acima de dor real ("lionel messi" 46 vs dor HN 45) → trava de realidade
2. next@15.1.0 tinha CVE → template sobe para 16.3.4, 0 vulnerabilidades
3. `>` de citação do HN quebrava JSX no build → sanitizador no gerador
4. QR via serviço externo vazava payload de pagamento → geração local (data URI)
5. Playwright preenchia antes do React hidratar → helper que espera hidratação
6. Porta fixa colidia com servidor órfão → QA conectava no build velho → porta dinâmica
7. `pkill -f "next start"` matava o próprio shell (auto-match) → padrão `next[ ]start`

**Veredito das 7 "formas de renda" propostas:** grants ✅, bug bounty ✅ (difícil), fábrica
de micro-SaaS ✅ (construída). Crowdfunding em massa ❌ (spam/fraude), sorteios com IP
residencial ❌ (fraude), gêmeos digitais em pesquisa paga ❌ (fraude), sniper de domínio
de marca ❌ (cybersquatting). Para médico com CRM, a assimetria é brutal: o ganho é pequeno
e a perda é a licença. Ver [[05-DECISOES]].

**Próximo passo:** preencher `radar/.env` (PIX_KEY) e rodar `npm run gerar -- --auto` numa
oportunidade ALTA quando o cron detectar. Implementar o núcleo da ferramenta no bloco marcado.

**Links:** [[03-ATIVOS]] [[04-PLAYBOOKS]] [[05-DECISOES]] [[APRENDIZADO-PROJETO-SUPREMO]]

---

### 2026-09-10 — PROJETO SUPREMO: infraestrutura de agente instalada

**Contexto:** Repositório do site médico não tinha nenhuma infraestrutura de agente.
Toda sessão começava do zero, sem memória, sem playbook, sem verificação.

**Decisão/Resultado:** Construída a camada completa de agente sobre o repositório:
CLAUDE.md como constituição operacional · 9 subagentes especializados ·
14 skills executáveis · 3 hooks (memória, guarda, lembrete) · arsenal MCP ·
este vault de memória persistente.

**Número:** 0 → 28 arquivos de infraestrutura. Base técnica extraída de 7 repositórios
e da documentação oficial de Skills, Subagentes, Hooks e MCP.

**Aprendizado:** O ganho real não veio de "aprender" conteúdo — veio de transformar
método em arquivo que carrega sozinho toda sessão. Conhecimento em conversa evapora;
conhecimento em arquivo compõe.

**Próximo passo:** Rodar `/cacar-produto aberto` para a primeira caçada real de infoproduto.

**Links:** [[APRENDIZADO-PROJETO-SUPREMO]] [[04-PLAYBOOKS]] [[05-DECISOES]]

---
