---
name: vygolint-video
description: Use when a gameplay video must become evidence for a vygolint evaluation - extracts one thumbnail per second with ffmpeg, tiles them into contact sheets, reads the sheets as images, measures where the audio track has sound and writes registro_video.yaml with timestamped events; accepts a hand-written log when ffmpeg is missing
---

# Transformar vídeo de gameplay em evidência

> O resultado de uma avaliação vygolint mede a aderência do jogo aos indicadores do vygolint, derivados das diretrizes de Carvalho (2020), e não classifica o jogo como sociointeracionista.

Você não assiste vídeo: você extrai quadros, monta folhas de contato, lê as folhas como imagens e escreve um registro com timestamps. O registro (`registro_video.yaml`) é a prova que os indicadores citam no formato `arquivo hh:mm:ss[-hh:mm:ss] — observação`. Ele também é de onde saem as unidades que os indicadores contam (missões, transições, pontos de feedback e as demais) e os tempos de D10.

Entrada: um arquivo de vídeo e a pasta de saída da avaliação (`<pasta>`, padrão `vygolint-out/`). Saída: `<pasta>/registro_video.yaml` (com mais de um vídeo, `<pasta>/registro_video_<nome>.yaml`, um por vídeo) e `<pasta>/registro_audio_<nome>.yaml`, que diz em que trechos a faixa de áudio tem som e, havendo reconhecedor de fala, o que é dito.

## 1. Verifique as ferramentas

1. Veja a linha `VYGOLINT_FFMPEG` injetada no início da sessão, ou rode `command -v ffmpeg ffprobe`.
2. Se os dois caminhos aparecem, siga para a seção 2.
3. Se algum falta, vá para a seção 6 (sem ffmpeg).

## 2. Extraia os quadros

Cada bloco abaixo é autônomo: o shell não guarda variáveis entre comandos. Substitua os valores de `VIDEO`, `OUT` e `NOME` pelos reais em todo bloco.

1. Leia a duração (em segundos):

```bash
VIDEO="gameplay/sessao1.mp4"; OUT="vygolint-out"; NOME="sessao1"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO"
```

2. Converta a duração para hh:mm:ss e anote em `duracao`.
3. Extraia uma miniatura por segundo e monte as folhas de contato (cada folha é uma grade de 4 colunas por 5 linhas, isto é, 20 s de vídeo em uma imagem):

```bash
VIDEO="gameplay/sessao1.mp4"; OUT="vygolint-out"; NOME="sessao1"
mkdir -p "$OUT/frames/$NOME/sec" "$OUT/frames/$NOME/folhas"
ffmpeg -y -i "$VIDEO" -vf "fps=1,scale=640:-2" "$OUT/frames/$NOME/sec/s%05d.png"
ffmpeg -y -i "$OUT/frames/$NOME/sec/s%05d.png" -vf "tile=4x5:padding=4:margin=4" "$OUT/frames/$NOME/folhas/f%03d.png"
```

4. Para vídeo com mais de 30 minutos (1800 s), troque nos dois comandos: `fps=1/2,scale=480:-2` (uma miniatura a cada 2 s) e `tile=5x6` (60 s por folha). Anote o passo (1 ou 2 s) e a grade que usou.
5. Liste os instantes de mudança de cena. O comando não grava imagens, só os instantes; por isso não leva `-vsync` nem `-fps_mode` (versões recentes do ffmpeg recusam `-vsync`):

```bash
VIDEO="gameplay/sessao1.mp4"
ffmpeg -hide_banner -i "$VIDEO" -vf "select='gt(scene,0.4)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

6. Se não sair nenhum instante, confira primeiro se o ffmpeg imprimiu erro (rode sem o `grep`). Se o comando funcionou e saiu menos de um instante por minuto de vídeo, repita com `gt(scene,0.2)`.
7. Meça o áudio. Os quadros não mostram se uma legenda também é falada nem se um erro toca um som; a faixa de áudio mostra:

```bash
VIDEO="gameplay/sessao1.mp4"; OUT="vygolint-out"
"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_audio.py" "$VIDEO" --out "$OUT"
```

   O script grava `$OUT/registro_audio_<nome>.yaml` (`<nome>` é o nome do vídeo sem extensão) com:
   - `faixa_de_audio`: se o arquivo tem áudio;
   - `trechos_com_som`: intervalos `t`–`fim` em que o áudio passa do limiar de silêncio (−50 dB, ajustável com `--limiar`). O trecho diz que há som, não o que ele é: pode ser fala, música ou efeito;
   - `transcricao`: `nao_disponivel` até você juntar uma transcrição (seção 7), ou `sem_faixa_de_audio`.

   Fora dos trechos com som não há fala nem efeito: isso é fato medido, e vale como evidência de ausência de som naquele instante.
   Quando um único trecho cobre quase todo o vídeo (música ou ambiente contínuo), o mapa não separa efeito de fundo: marque `continua` nos eventos e não conclua nada sobre efeito sonoro. Subir o limiar (`--limiar -35 --nome <nome>_alto`) às vezes isola os sons mais altos; trate o resultado como indício, não como prova.

Instante de cada quadro (PASSO é 1 s, ou 2 s no vídeo longo; COLS x LINS é a grade, 4x5 ou 5x6):

- `sNNNNN.png` (miniaturas): o arquivo de índice k mostra o instante (k − 1) × PASSO s. Ex.: `s00047.png` com PASSO 1 = 46 s = 00:00:46.
- `fNNN.png` (folhas): na folha de índice F, a miniatura da linha r e coluna c (contadas a partir de 1, da esquerda para a direita e de cima para baixo) é a de índice k = (F − 1) × COLS × LINS + (r − 1) × COLS + c. Ex. com grade 4x5 e PASSO 1: folha 3, linha 2, coluna 3 → k = 40 + 4 + 3 = 47 → 00:00:46. A primeira miniatura da folha F mostra (F − 1) × COLS × LINS × PASSO s: a folha 3 começa em 00:00:40.
- A última folha pode terminar com miniaturas pretas: são posições vazias, não quadros do vídeo.
- Mudanças de cena: cada `pts_time` impresso é um instante, em segundos.
- Converta segundos em hh:mm:ss com `python3 -c "import sys; s=int(float(sys.argv[1])); print(f'{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}')" 750`.

## 3. Leia as folhas em ordem

Ler folhas custa bem menos do que ler quadros um a um: um vídeo de 2 minutos são 6 folhas. A folha serve para saber o que está na tela e quando muda; o texto se lê no quadro em resolução cheia.

1. Liste as folhas: `OUT="vygolint-out"; NOME="sessao1"; ls "$OUT/frames/$NOME/folhas"`.
2. Leia as folhas em ordem, de 2 a 4 por vez. Em cada uma, percorra as miniaturas na ordem de leitura e anote, com o instante, o que muda de uma para a outra: troca de tela, cartão de texto, início e fim de missão, feedback, cena sem interação.
3. Confira com os instantes de mudança de cena: cada um deve cair em uma mudança que você anotou. Se um instante cai entre duas miniaturas iguais, extraia aquele segundo (item 4) e veja o que aconteceu.
4. Para ler texto (créditos, balões, HUD, instruções, mensagens de feedback), extraia o quadro em resolução cheia no instante e leia dele. Não transcreva de miniatura quando alguma letra não está nítida:

```bash
VIDEO="gameplay/sessao1.mp4"; OUT="vygolint-out"; NOME="sessao1"
ffmpeg -y -ss 00:04:05 -i "$VIDEO" -frames:v 1 "$OUT/frames/$NOME/x000405.png"
```

5. Para achar o segundo exato de uma transição (início de missão, momento de um feedback) quando o passo é de 2 s, extraia um quadro por segundo do trecho: `VIDEO="gameplay/sessao1.mp4"; OUT="vygolint-out"; NOME="sessao1"; ffmpeg -y -ss 00:04:05 -t 10 -i "$VIDEO" -vf "fps=1" "$OUT/frames/$NOME/x0405_%02d.png"` (o quadro k mostra 00:04:05 + (k − 1) s).
6. Transcreva o texto da tela literalmente; não parafraseie mensagens de feedback.
7. Cruze cada evento com `trechos_com_som` do registro de áudio e anote o campo `som` (seção 4).
8. Plano B, se o harness não lê imagens grandes ou as folhas saem ilegíveis: extraia um quadro em resolução cheia a cada 5 s (10 s no vídeo longo) com `ffmpeg -y -i "$VIDEO" -vf "fps=1/5" "$OUT/frames/$NOME/t%05d.png"` e leia em lotes de 10 a 20; o quadro de índice k mostra (k − 1) × 5 s, com erro de até 2,5 s.

## 4. Registre os eventos

Uma entrada em `eventos` por evento observável, em ordem de tempo. Para cada tipo, registre:

| tipo | `t` e `fim` | `descricao` |
|---|---|---|
| `missao` | início e fim | nome; estado inicial visível; objetivo; ações disponíveis; como foi concluída ou abandonada |
| `minijogo` | início e fim | nome; regras visíveis; objetivo; ações disponíveis; resultado |
| `cenario` | início e fim | nome do espaço (mapa, sala, fase); a missão em curso nele; por onde o jogador pôde andar e com que objetos interagiu |
| `selecao` | instante | tela, menu, mapa ou hub que mostra missões ou minijogos para iniciar; quantos estão disponíveis ao mesmo tempo; qual o jogador iniciou |
| `transicao` | instante | de qual missão ou minijogo para qual; o que a disparou (ação do jogador, tempo, o próprio jogo) |
| `feedback` | instante | ação que o disparou (correta ou incorreta); texto literal exibido; se indica a próxima ação; se varia conforme a ação |
| `erro` | início e fim | ação avaliada como incorreta e tudo o que o jogo exibe ou toca até o jogador poder agir de novo: texto literal, animação, e o som pelos campos de áudio |
| `texto` | instante (e `fim` se longo) | texto literal de instrução, diálogo ou conteúdo; quem fala |
| `escolha` | instante | alternativas visíveis; alternativa escolhida; o que mudou em seguida |
| `entrada` | instante | ponto em que o jogador escreve ou fala (campo de texto, resposta digitada, microfone); o que ele pôde escrever |
| `coleta` | instante | informação ou objeto que o jogador coleta ou recebe; onde ele é usado depois, se a gravação mostra |
| `passivo` | início e fim | o que o jogador assiste sem agir (cena, animação, texto sem interação); quando surgiu a opção de avançar; se foi pulado |
| `outro` | instante (e `fim` se houver) | menus, configurações, pausa, perfil, ranking, comunicação com outros jogadores, tudo o que não cabe acima |

O tipo serve para achar depois, no registro, cada unidade que o inventário lista (`vygolint-avaliar`, passo 2): missão e minijogo (desafio), cenário jogável, ponto de seleção, transição, ponto de feedback e mensagem de feedback, resposta a erro, ponto de entrada de linguagem, informação coletável. As definições estão em `${VYGOLINT_ROOT}/catalog/definicoes.yaml`: leia-as antes, porque dizem o que conta como uma unidade e o que conta uma vez só (duas exibições do mesmo texto são a mesma mensagem de feedback). Registre o evento mesmo sem ter certeza de que ele conta; quem decide é a definição, no inventário.

Áudio de cada evento, a partir de `registro_audio_<nome>.yaml`:

- `som`: `nao` quando o evento cai inteiro fora dos trechos com som; `inicia` quando um trecho com som começa no evento (até 1 s antes ou depois do `t` do evento); `continua` quando o som já tocava antes do evento e segue por ele. Só `inicia` indica som disparado pelo evento; `continua` costuma ser música ou ambiente de fundo.
- `fala`: o texto literal das falas da transcrição que caem no intervalo do evento, quando há transcrição (seção 7). Sem transcrição, não escreva `fala` e não suponha que uma legenda é narrada.
- Registre `som` em todo evento `feedback`, `texto` e `passivo`; nos demais, quando ajudar.

Medidas de tempo seguem o conteúdo, não o ritmo do jogador gravado:

1. A duração de uma cena ou trecho passivo vai do início até a primeira oportunidade de avançar (botão "continuar", fim da animação), não até o momento em que o jogador avançou.
2. Se o jogador demorou a avançar, registre `fim` na primeira oportunidade e anote a espera na `descricao`.
3. Se o vídeo não mostra quando surgiu a opção de avançar, escreva isso na `descricao`; o indicador usará o código ou a documentação para o comprimento do trecho.
4. O que o jogador não fez (área não visitada, missão não alcançada) não é evidência de que o jogo não permite: registre só o que aparece.
5. Em cada evento `passivo`, registre `comprimento`, em segundos: o comprimento integral do trecho, que é o tempo que o jogo leva para exibi-lo inteiro. Na cena ou animação exibida até o fim, é `fim` menos `t`. Na sequência de texto em que só se pode avançar, é a soma, a cada avanço, do tempo entre o texto aparecer e o jogo aceitar o avanço. No trecho que o jogador pulou, é o comprimento que a gravação mostra de outro modo (barra de progresso, contador, a mesma cena inteira em outro ponto); se nada mostra, escreva `comprimento: nao_determinado`.
6. É passivo o intervalo em que a interface não oferece nenhuma ação que altere o estado do jogo, e não o intervalo em que o jogador gravado ficou parado tendo ações disponíveis. Avançar texto e pular cena não tornam o trecho ativo.
7. No topo do registro, grave `inicio_do_jogo` (o instante em que o jogador inicia o jogo no menu) e `fim_do_desfecho` (o instante em que termina a última cena, antes da tela de reiniciar ou sair; o fim do vídeo, se ele acaba antes). As telas de abertura antes do menu (logotipos), o menu inicial e a tela final ficam fora do tempo avaliado, e não são eventos `passivo`: registre-as como `outro`.
8. Grave também `tempo_fora_dos_trechos_passivos`, em segundos: `fim_do_desfecho` menos `inicio_do_jogo`, menos a soma de `fim` menos `t` dos eventos `passivo`. É o tempo gravado em que o jogador tinha ação disponível. D10 usa esse número e os comprimentos; o script soma e divide.
9. Diga em `percorre_o_jogo_inteiro` (`sim` ou `nao`, no topo do registro) se a gravação vai do início ao fim do jogo. Só a gravação que percorre o jogo inteiro mostra o total do que está no caminho do jogo (missões, minijogos, cenários, transições, pontos de seleção e tempo); nas outras, o total vem do código ou da documentação, ou fica desconhecido. Ela não mostra o total do que depende de ações do jogador (erros possíveis, objetos, mensagens).

## 5. Formato de `registro_video.yaml`

```yaml
video: "gameplay/sessao1.mp4"
duracao: "00:12:31"
percorre_o_jogo_inteiro: nao             # sim | nao
inicio_do_jogo: "00:00:25"               # o jogador inicia o jogo no menu
fim_do_desfecho: "00:12:20"              # fim da última cena, ou fim do vídeo
tempo_fora_dos_trechos_passivos: 620     # segundos: (fim_do_desfecho − inicio_do_jogo) menos os trechos passivos como gravados
quadros: "vygolint-out/frames/sessao1"   # pasta raiz dos quadros (sec/, folhas/, x*.png), quando extraídos
audio: "vygolint-out/registro_audio_sessao1.yaml"   # registro de áudio, quando medido
eventos:
  - t: "00:00:40"
    fim: "00:03:50"
    tipo: missao            # missao | minijogo | cenario | selecao | transicao | feedback | erro | texto | escolha | entrada | coleta | passivo | outro
    descricao: "Missão 1: coletar amostras; estado inicial visível, três ações disponíveis"
  - t: "00:03:12"
    tipo: feedback
    descricao: "erro na balança; texto: 'Some as massas antes de pesar'; indica a próxima ação"
    som: inicia             # nao | inicia | continua
    fala: "Some as massas antes de pesar."   # só com transcrição
  - t: "00:06:30"
    fim: "00:08:05"
    tipo: passivo
    descricao: "cena de transição para a missão 2; botão 'continuar' surge em 00:08:05; não pode ser pulada"
    comprimento: 95         # segundos, ou nao_determinado no trecho pulado
    som: continua
```

1. Todo tempo no formato "hh:mm:ss", entre aspas.
2. `fim` só nos eventos com duração.
3. Confira o YAML do arquivo que você gravou (use o mesmo `ARQ` do nome do arquivo: `registro_video.yaml` ou `registro_video_<nome>.yaml`): `OUT="vygolint-out"; ARQ="registro_video.yaml"; "${VYGOLINT_PYTHON}" -c "import sys, yaml; yaml.safe_load(open(sys.argv[1], encoding='utf-8'))" "$OUT/$ARQ"`.
4. Nas provas de `avaliacao.yaml`, cite o arquivo de vídeo e o tempo do evento, nunca o arquivo de quadro nem a folha de contato. O que a prova afirma sobre som ou fala vem dos campos `som` e `fala` do evento. Em D10, `fora_dos_trechos.segundos` é `tempo_fora_dos_trechos_passivos`, e os `segundos` de cada trecho são o `comprimento` do evento `passivo`; o trecho de comprimento não determinado entra em `avaliacao.yaml` com `fontes: {}`.
5. Em `observacoes_gerais` (lista opcional de textos no topo do registro), diga se o áudio foi medido e se foi transcrito, e com qual reconhecedor.

## 6. Sem ffmpeg

1. Diga ao usuário que o ffmpeg não está instalado e que há duas saídas: instalar o ffmpeg ou escrever o registro à mão.
2. Para o registro à mão, mostre ao usuário o formato da seção 5, a tabela de tipos e as regras de tempo da seção 4, e peça um `registro_video.yaml` por vídeo, com `quadros` omitido.
3. Ao receber o registro, confira o YAML e siga a avaliação usando-o como fonte `video`.
4. Se o usuário não puder fornecer nem ffmpeg nem registro, retire `video` de `contexto.fontes` e de `contexto.artefatos` em `avaliacao.yaml` e avise que os indicadores que dependem só de vídeo ficarão sem evidência (valor 0 com cobertura 0).

## 7. Transcreva a fala (opcional)

Só faz sentido quando `trechos_com_som` não está vazio. A transcrição depende de um reconhecedor de fala instalado na máquina.

1. Veja a linha `VYGOLINT_TRANSCRITOR` injetada no início da sessão, ou rode `command -v whisper whisper-cli mlx_whisper`.
2. Se nenhum caminho aparece, não instale nada por conta própria: siga sem transcrição (`transcricao: nao_disponivel` já está no registro), não preencha `fala` em nenhum evento e, na entrega, diga ao usuário que há som no vídeo que não foi transcrito e que um reconhecedor de fala (por exemplo, o `openai-whisper`) permite transcrevê-lo.
3. Com o `whisper` (pacote `openai-whisper`), extraia o áudio, transcreva e junte a transcrição ao registro de áudio. Troque `pt` pelo idioma das falas do jogo:

```bash
VIDEO="gameplay/sessao1.mp4"; OUT="vygolint-out"; NOME="sessao1"
mkdir -p "$OUT/frames/$NOME"
ffmpeg -y -i "$VIDEO" -vn -ac 1 -ar 16000 "$OUT/frames/$NOME/audio.wav"
whisper "$OUT/frames/$NOME/audio.wav" --language pt --model small --output_format json --output_dir "$OUT/frames/$NOME"
"${VYGOLINT_PYTHON}" "${VYGOLINT_ROOT}/scripts/vygolint_audio.py" "$VIDEO" --out "$OUT" --transcricao "$OUT/frames/$NOME/audio.json" --transcritor "openai-whisper small"
```

4. Outro reconhecedor serve, desde que gere um JSON em um destes formatos: `segments: [{start, end, text}]` com tempos em segundos (openai-whisper, faster-whisper, mlx-whisper) ou `transcription: [{offsets: {from, to}, text}]` com tempos em milissegundos (saída `-oj` do whisper.cpp). Passe o arquivo em `--transcricao` e o nome e o modelo em `--transcritor`.
5. O registro de áudio passa a ter `falas` (`t`, `fim`, `texto`), já ajustadas aos trechos com som: o reconhecedor costuma esticar a fala sobre o silêncio em volta dela. Copie para o campo `fala` de cada evento as falas que caem no intervalo dele. `falas: []` com som no vídeo quer dizer que o som não é fala (música ou efeito).
6. Se aparecer `falas_descartadas`, são textos que o reconhecedor produziu em trecho sem som: o reconhecedor inventou, nada foi dito ali. Não use esses textos.
7. Transcrição automática erra, inclusive em palavras comuns. Confira cada fala com o texto exibido na tela no mesmo instante: para nomes próprios e termos do jogo, vale a grafia da tela; se a fala diz algo que a tela não mostra, ou o contrário, registre os dois na `descricao` do evento. Trecho com som e sem fala reconhecida é música ou efeito: não invente texto.

Não rotule o jogo nas descrições: registre o que a tela mostra.
