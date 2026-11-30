# Vacina em Dia: Design System

Item do Jira: SCRUM-32 (requisitos RNF04 e RNF09). Versão dos tokens 3.1.0 (raios, sombras e a régua de movimento do redesenho, ADR-036 e ADR-037), documento atualizado em 17/11/2026. Fonte dos valores: [`04-design-system/tokens.json`](04-design-system/tokens.json). Decisão relacionada: ADR-011.

O app é **um só código para Android, iOS e web** (RNF09). Por isso o design system é **responsivo desde o início**: o mesmo conjunto de tokens e componentes serve ao celular (pessoa tocando) e à web em computador (mouse e teclado). O público inclui idosos (Sr. José, 68 anos) e pessoas com pouca familiaridade digital, então a acessibilidade é a regra principal, não um acabamento.

## 1. Princípios

1. **Legível primeiro.** Texto grande, contraste alto e fonte desenhada para baixa visão (Atkinson Hyperlegible).
2. **Nunca só pela cor.** Todo estado tem cor, **ícone** e **texto**. Quem não distingue cores ainda lê "Atrasada".
3. **Alvos de toque generosos.** Mínimo de 48 dp, 56 dp nas ações principais e 8 dp de folga entre alvos.
4. **Uma tarefa por tela, uma ação principal por vez.** Menos decisões, menos erro.
5. **Linguagem simples.** Frases curtas, sem sigla nem termo técnico (ver seção 7).
6. **Funciona sem voz e sem toque.** A voz é um atalho, nunca o único caminho; na web tudo é operável por teclado.
7. **Honestidade sobre o conteúdo.** Todo conteúdo vacinal mostra a fonte e a versão e avisa que o app não substitui a caderneta oficial nem a orientação de profissionais de saúde.

## 2. Tokens

### 2.1 Cor

A cor da marca é o **verde-saúde**. São **três temas**: Claro, Escuro e Alto contraste. O tema segue o sistema por padrão; o usuário pode trocar nas configurações. O Alto contraste usa fundo branco, texto preto, bordas pretas de 3 px e **sem fundos tingidos**.

Nomes semânticos (iguais nos três temas; só mudam os valores):

| Token | Uso |
|---|---|
| `fundo`, `superficie` | Fundo da tela e dos cartões |
| `texto`, `textoSecundario` | Texto principal e de apoio |
| `borda` | Contornos de campos, cartões e botões secundários |
| `primaria`, `sobrePrimaria`, `primariaSuave` | Botão principal, texto sobre ele e fundo suave |
| `pendente`, `agendada`, `atrasada`, `aplicada`, `cancelada` (+ `...Suave`) | Os cinco estados da dose |
| `foco` | Anel de foco do teclado |
| `erro`, `erroSuave` | Mensagens de erro |

**Valores dos três temas** (fonte: `tokens.json`, versão 3.1.0, com as mesmas cores da 2.0.0; um teste confere esta tabela com o arquivo):

| Token | Claro | Escuro | Alto contraste | Uso |
|---|---|---|---|---|
| `fundo` | `#f6faf8` | `#0b1512` | `#ffffff` | Fundo da tela |
| `superficie` | `#ffffff` | `#15231e` | `#ffffff` | Fundo dos cartões, campos e janelas |
| `texto` | `#12201b` | `#ecf4f0` | `#000000` | Texto principal |
| `textoSecundario` | `#40524b` | `#b3c4bc` | `#1f2a25` | Texto de apoio (datas, dicas, rótulos secundários) |
| `borda` | `#6b7d75` | `#7f928a` | `#000000` | Contorno de campo, botão secundário e controle (componente: mínimo 3:1) |
| `primaria` | `#0b6b52` | `#6fd0aa` | `#00432f` | Botão principal, links e destaque da marca |
| `sobrePrimaria` | `#ffffff` | `#06231a` | `#ffffff` | Texto e ícone sobre a cor primária |
| `primariaSuave` | `#e1f2ec` | `#16372d` | `#ffffff` | Fundo suave da marca (selos e blocos de destaque) |
| `pendente` | `#44525f` | `#b4c0cc` | `#26323b` | Estado Pendente (texto, ícone e traço) |
| `pendenteSuave` | `#eceff3` | `#25303c` | `#ffffff` | Fundo do selo Pendente |
| `agendada` | `#0a5c9e` | `#8cc4f2` | `#064477` | Estado Agendada |
| `agendadaSuave` | `#e3eff9` | `#14304a` | `#ffffff` | Fundo do selo Agendada |
| `atrasada` | `#b3261e` | `#ffb4ab` | `#8c1007` | Estado Atrasada |
| `atrasadaSuave` | `#fce8e6` | `#4a1f1b` | `#ffffff` | Fundo do selo Atrasada |
| `aplicada` | `#2f6a1d` | `#a5d98f` | `#1b4d0e` | Estado Aplicada |
| `aplicadaSuave` | `#e4f2dc` | `#203a16` | `#ffffff` | Fundo do selo Aplicada |
| `cancelada` | `#5b6670` | `#a5b0bb` | `#3a444d` | Estado Cancelada |
| `canceladaSuave` | `#eeeeee` | `#2a323a` | `#ffffff` | Fundo do selo Cancelada |
| `foco` | `#0a5c9e` | `#8cc4f2` | `#000000` | Anel de foco do teclado (veja 2.4) |
| `erro` | `#b3261e` | `#ffb4ab` | `#8c1007` | Mensagem de erro e botão de perigo |
| `erroSuave` | `#fce8e6` | `#4a1f1b` | `#ffffff` | Fundo da mensagem de erro e do botão de perigo |
| `fundoProfundo` | `#e7f3ee` | `#0f1d18` | `#ffffff` | Ponto final do degradê do fundo da tela |
| `superficieSuave` | `#eef6f2` | `#1c2d27` | `#ffffff` | Fundo de avisos, balões e linhas em destaque |
| `bordaSuave` | `#d5e2dc` | `#2a3d35` | `#000000` | Fio decorativo de cartão, janela e divisória (**não** delimita controle; veja "Cores só decorativas") |
| `primariaProfunda` | `#084c46` | `#4db991` | `#00432f` | Ponto final do degradê do botão principal |
| `decorMenta` | `#bfe9d8` | `#1f4a3c` | `#ffffff` | Manchas decorativas (apresentação) |
| `decorSol` | `#f2b84b` | `#f2b84b` | `#ffffff` | Manchas decorativas (apresentação) |
| `avatarA` | `#bfe9d8` | `#bfe9d8` | `#ffffff` | Fundo de avatar (rodízio) |
| `avatarB` | `#f6dfa6` | `#f6dfa6` | `#ffffff` | Fundo de avatar (rodízio) |
| `avatarC` | `#cfe4f7` | `#cfe4f7` | `#ffffff` | Fundo de avatar (rodízio) |
| `avatarD` | `#f4d3d0` | `#f4d3d0` | `#ffffff` | Fundo de avatar (rodízio) |
| `sobreAvatar` | `#12201b` | `#12201b` | `#000000` | Inicial sobre o fundo de avatar |
| `marcaCrianca` | `#37a882` | `#bfe9d8` | `#00432f` | Logo: figura da criança (ilustração) |
| `marcaPonto` | `#eba92a` | `#f2b84b` | `#00432f` | Logo: ponto de destaque (ilustração) |
| `marcaInvCrianca` | `#bfe9d8` | `#0f4a39` | `#ffffff` | Logo sobre fundo escuro: figura |
| `marcaInvPonto` | `#f2b84b` | `#06231a` | `#ffffff` | Logo sobre fundo escuro: ponto |

**Pares principais e contraste** (fórmula do WCAG 2.1; o teste `tokens.test.ts` garante os mínimos):

| Par | Claro | Escuro | Alto contraste |
|---|---|---|---|
| `texto` sobre `fundo` | 16,0:1 | 16,6:1 | 21,0:1 |
| `textoSecundario` sobre `fundo` | 7,9:1 | 10,2:1 | 14,8:1 |
| `textoSecundario` sobre `superficieSuave` | 7,6:1 | 7,9:1 | 14,8:1 |
| `borda` sobre `fundo` (componente, mínimo 3:1) | 4,1:1 | 5,6:1 | 21,0:1 |
| `sobrePrimaria` sobre `primaria` | 6,5:1 | 8,9:1 | 11,4:1 |
| `sobrePrimaria` sobre `primariaProfunda` | 9,8:1 | 6,9:1 | 11,4:1 |
| `foco` sobre `fundo` (mínimo 3:1) | 6,6:1 | 10,0:1 | 21,0:1 |
| `erro` sobre `erroSuave` | 5,5:1 | 8,2:1 | 9,6:1 |
| Cada estado sobre o seu `...Suave` (selo) | 5,1 a 7,0:1 | 5,9 a 8,2:1 | 9,6 a 13,1:1 |

**Metas e resultado:** texto normal exige 4,5:1 e componente de interface exige 3:1 (WCAG 1.4.3 e 1.4.11, nível AA). O texto principal está acima de 7:1 (nível AAA). O ponto mais baixo de texto é a `cancelada` no tema Claro, com 5,1:1. No Escuro, o menor contraste de texto é 5,9:1. No Alto contraste, o menor é 9,6:1 (todos acima de 7:1).

**Cores só decorativas.** Três grupos de tokens ficam abaixo de 3:1 contra o fundo de propósito e **nunca** carregam informação nem delimitam um controle: `bordaSuave` (1,3:1 no Claro e 1,6:1 no Escuro; fio de cartão, janela e divisória, sempre junto de sombra ou de fundo diferente), `marcaCrianca` e `marcaPonto` (2,8:1 e 2,0:1 no Claro; só no logo) e `decorMenta`, `decorSol` e `avatarA` a `avatarD` (manchas e fundos de avatar). Quem delimita botão, campo, opção ou interruptor usa `borda` (3:1 ou mais). No Alto contraste os fios decorativos viram `borda`, de 3 px. Os cartões de dose, que se tocam para abrir o detalhe, também usam o fio suave: o que os identifica como alvo é o conteúdo e a sombra, e no Alto contraste a borda forte. Se um dia um desses tokens passar a carregar informação, troque por `borda` ou pelo token do estado. O teste `CT-TOK-10` impede `bordaSuave` nos componentes de controle.

**Verde da marca e verde de "Aplicada".** Os dois são verdes, mas ficam separados por **matiz** (a primária é um verde-azulado, a "Aplicada" é um verde de folha, cerca de 58° de diferença) e por **função**: a "Aplicada" **sempre** aparece com o ícone de confirmação e o texto "Aplicada" em um selo. O verde da marca nunca aparece sozinho como estado de dose.

**Estados nos gráficos.** As cores dos cinco estados têm quase o mesmo brilho (de 1,0 a 1,4:1 entre si, nos três temas), então só a cor não separa as fatias para quem não distingue cores ou vê em tons de cinza. No painel de gráficos cada estado ganha também uma **textura** (`features/charts/padroes.tsx`): Aplicada lisa, Agendada em listras diagonais, Pendente em pontos e Atrasada em grade. A rosca, a legenda e as barras por pessoa usam a mesma textura. O selo da dose segue usando ícone e texto.

### 2.2 Tipografia

- **Família:** Atkinson Hyperlegible (fonte livre, desenhada para legibilidade por pessoas com baixa visão). Carregada com `expo-font` (pacote `@expo-google-fonts/atkinson-hyperlegible`, verificado no npm em 06/10/2026). Fonte reserva do sistema enquanto carrega.
- **Base:** 18 dp. Todo texto escala com a configuração de tamanho do sistema até **200%** (WCAG 1.4.4); nenhum componente pode quebrar nem esconder conteúdo nessa escala.
- **Pesos:** regular (400) e negrito (700).

| Estilo | Tamanho / linha | Peso | Uso |
|---|---|---|---|
| `titulo1` | 32 / 40 | 700 | Título da tela |
| `titulo2` | 26 / 34 | 700 | Seção |
| `titulo3` | 22 / 30 | 700 | Título de cartão |
| `corpo` | 18 / 27 | 400 | Texto corrido |
| `corpoNegrito` | 18 / 27 | 700 | Destaque |
| `rotulo` | 16 / 24 | 700 | Rótulo de campo e selo |
| `apoio` | 16 / 24 | 400 | Dica, data, aviso |
| `botao` | 18 / 24 | 700 | Texto de botão |
| `exibicao` | 56 / 60 | 700 | Título da apresentação (espaçamento de letras −0,02) |
| `destaque` | 22 / 30 | 400 | Frase de apoio em destaque |

Nenhum texto fica abaixo de 16 dp.

### 2.3 Espaçamento, raios e bordas

| Grupo | Valores (dp) |
|---|---|
| Espaçamento | 4, 8, 12, 16, 24, 32, 48 |
| Raios | campo 16, botão 18, quadro 20, cartão 24, folha 32, selo totalmente arredondado |
| Bordas | fina 1 (fio decorativo), padrão 2, faixa de estado 6, alto contraste 3, anel de foco 3 |

Outros tokens (valores completos em `tokens.json`):

| Grupo | Valores |
|---|---|
| Sombras | `sombra-1`, `sombra-2` e `sombra-3`, em Claro e Escuro; no Alto contraste não há sombra |
| Durações (ms) | rápida 120, padrão 200, enfática 320, lenta 400, suave 450, intervalo entre itens 50 |
| Curvas | `padrao`, `saida` e `mola` |
| Layout (dp) | conteúdo até 960, página até 1184, formulário 440, lateral de Entrar 560; margens 16, 24 e 32 |

### 2.4 Toque, foco e movimento

- **Alvos:** mínimo 48 dp, ações principais 56 dp, folga de 8 dp entre alvos vizinhos. O WCAG 2.5.5 pede 44, nível AAA; a pesquisa com pessoas idosas aponta alvos maiores e folga entre eles.
- **Foco visível:** anel de 3 px com contraste de no mínimo 3:1 contra o que está ao redor, em todo elemento interativo. Obrigatório na web (teclado). Implementado em `apps/mobile/global.css` (`:focus-visible`): anel na cor `foco`, afastado 2 px, com o vão pintado na cor `fundo`. O vão é o que garante o contraste sobre o botão principal, porque a cor `foco` encostada no verde da marca daria só 1,1:1. Antes disso o app usava o contorno padrão do navegador (1 px, cor e forma variam por navegador).
- **Movimento:** durações de 120 a 400 ms e curvas `padrao`, `saida` e `mola` (`tokens.json`); nenhuma animação é essencial. A Conta tem três modos de movimento (guardados no aparelho): **"Seguir o aparelho"** (o padrão, ADR-026), **"Animar sempre"** (vale mesmo que o aparelho peça menos movimento) e **"Reduzir movimento"**; o tema Alto contraste sempre deixa as telas prontas. A apresentação, Entrar e Criar conta têm o atalho "Reduzir movimento", porque a Conta ainda não está ao alcance. Implementação: `Entrada` (entrada escalonada de cada bloco, em `Tela`), `Botao` (escala 0,97 ao pressionar) e `AnelProgresso` (traço em 900 ms e número em 600 ms), todos em `apps/mobile/src/components/animacao.tsx`. Também animados: visto da dose aplicada (520 ms), brilhos da comemoração (um a um, 500 ms, mola), onda da voz e pontos de "escrevendo" (900 ms por ciclo; os pontos no máximo 3 vezes), cartão de dose que sobe 3 px ao passar o mouse (web), e na apresentação o revelar na rolagem e a paralaxe dos objetos (12 a 26 px). Ficaram de fora a inclinação 3D por mouse e o painel lateral/folha animados.
- **Tamanho do texto:** Normal, Grande (×1,15) e Maior (×1,3) na Conta, somados ao tamanho de fonte do sistema; `Texto` escala o corpo e a altura da linha.

### 2.5 Responsividade (celular e web)

| Faixa | Largura | Onde | Navegação | Conteúdo |
|---|---|---|---|---|
| Compacto | menos de 600 | Celular | Barra inferior com 4 abas e o microfone do assistente no centro | Uma coluna, margem de 16 |
| Médio | 600 a 1023 | Tablet e janela estreita | Barra lateral compacta (ícone e texto) | Uma ou duas colunas, margem de 24 |
| Expandido | 1024 ou mais | Web em computador | Barra lateral fixa com texto | Largura máxima de 960 centralizada, doses em duas colunas, margem de 32 |

- O **mesmo componente** muda de disposição, não de comportamento.
- Na web há **estados de passar o mouse e de foco por teclado** que não existem no toque; o estado de pressionado vale para os dois.
- A **ordem de tabulação** segue a ordem visual; o link "Pular para o conteúdo" é o primeiro item a receber o foco na web (`PularParaOConteudo`, no layout raiz): aparece só nesse momento e, ao ser ativado, leva o foco ao contêiner `#conteudo-principal` da tela (`Tela`, `AuthFrame`, apresentação). Não existe no app nativo.
- A **voz na web** exige HTTPS e permissão do microfone; se negada ou indisponível, o botão leva ao campo de texto.
- O **push** não existe na web (ver `sequencia-lembrete.md`); lá, o sinal de dose atrasada aparece dentro do app.

### 2.6 Um desenho para cada forma de uso

A primeira tela escolhe o desenho por `lib/ambiente.ts` (`useAmbiente`):

| Ambiente | Quando | Primeira tela |
|---|---|---|
| `web-grande` | site com janela de 1024 px ou mais | Página completa (design v3.1): menu com as seções; promessa com palco de foto em arco e cartões de interface (a dose da BCG dá para aplicar); Para quem é em três capítulos presos à rolagem; recursos em grade; Fácil de ler, com os seletores reais de tamanho, tema e movimento; Privacidade em letras grandes; faixa final e rodapé |
| `web-pequena` | site no celular ou em janela estreita | Página compacta: palco de foto, capítulos um abaixo do outro, cartão "Leve no celular" e botão Criar conta fixo no pé |
| `app` | Android, iOS ou site instalado (PWA, `display-mode: standalone`) | Abertura enxuta: marca, pessoas e uma folha com "Criar conta" e "Já tenho conta" |

**Abertura (B81, parte 1A, 29/11/2026).** O selo, as duas linhas do título, o texto, os botões e o palco entram em sequência (`Entrada` e `LinhaQueSobe`); o leitor de tela ouve um título só. No computador **com mouse**, o sol, o arco, a foto e os dois avisos decorativos se deslocam de 6 a 20 px conforme o ponteiro (`Camada` e `useProfundidadeDoMouse`). O cartão da BCG fica parado, porque tem um botão. O efeito não liga no toque, no celular, com "Reduzir movimento" nem no Alto contraste, e não muda a rolagem.

**Capítulos na rolagem (B81, parte 1B, 29/11/2026).** No computador, a folha com a foto e a cor de cada pessoa sobe por cima da anterior no ritmo da rolagem; as folhas são opacas, então nunca há duas pessoas sobrepostas. O texto e o cartão trocam por tempo (350 ms) para não ficarem apagados quando a rolagem para. O marcador tem um botão por pessoa (pelo menos 48 dp), com uma barra de progresso; o escolhido se distingue por borda, texto em destaque e estado anunciado. Tocar rola até o capítulo. A seção mede a própria posição na tela; antes, a medida dava sempre zero e a Mariana não aparecia enquanto a seção estava presa.

**Recursos (B81, parte 1C, 30/11/2026).** Cada cartão de "O que o app faz" entra uma vez, quando aparece na tela (`AparecerNaTela`, 400 ms, com 80 ms entre vizinhos); sem como saber se apareceu, o conteúdo não é escondido. No computador com mouse, um brilho de 12% da cor do tema acompanha o ponteiro **atrás do texto** (`BrilhoDoMouse`). O brilho não existe no toque, com "Reduzir movimento" nem no Alto contraste.

**Privacidade e faixa final (B81, parte 1D, 30/11/2026).** As três frases ("Sem CPF.", "Sem cartão do SUS.", "Exclua quando quiser.") entram uma de cada vez, com 500 ms entre elas; o leitor de tela ouve um título só. As três garantias entram em sequência e a faixa final sobe e cresce de 94% até o tamanho normal. Cada uma anima uma vez; com "Reduzir movimento" tudo já aparece pronto.

No computador, o lembrete e o botão de voz que cercam a foto acompanham a rolagem devagar (paralaxe) e as ondas de voz sobem e descem; os capítulos de Para quem é ficam presos à tela e trocam a cada terço da rolagem. Tudo para com "Reduzir movimento" e no Alto contraste (os capítulos viram uma lista, sem prender a rolagem).

## 3. Componentes base

Todos aceitam os três temas, o texto a 200% e uso por teclado, toque e leitor de tela.

| Componente | Variações | Regras principais |
|---|---|---|
| **Botão** | principal, secundário, perigo (cancelar e excluir) | Altura mínima de 56 dp em todos os tipos; texto sempre visível, com ícone opcional; **no máximo um botão principal por tela**; estados: normal, passar o mouse, foco, pressionado, **desativado** (evitar; sem a cor da marca, fundo suave, borda tracejada e texto de apoio, ainda legível) e **carregando** (propriedade `carregando`: indicador no lugar do ícone, toque bloqueado, anunciado como "ocupado", aparência normal); o botão de perigo tem fundo suave de erro, não só a borda |
| **Campo de texto** | texto, e-mail, senha, data | Rótulo sempre visível **acima** do campo (nunca só o texto de exemplo), dica abaixo, erro abaixo com ícone e texto; altura mínima de 56 dp; senha com botão "Mostrar" |
| **Cartão** | simples, de dose, de membro | Fio decorativo de 1 px (`bordaSuave`) com `sombra-1`; no Alto contraste, borda de 3 px e sem sombra; cartão de dose tem faixa de 6 px na lateral com a cor do estado; todo o cartão é um alvo de toque quando abre o detalhe |
| **Selo de estado da dose** | Pendente, Agendada, Atrasada, Aplicada, Cancelada | Ícone + texto + cor; texto no rótulo de acessibilidade ("Dose atrasada") |
| **Botão de voz** | ouvindo, processando, erro | 56 dp ou mais, com ícone de microfone e texto "Perguntar por voz"; mostra o texto reconhecido e oferece "Digitar" se falhar |
| **Caixa de confirmação** | cancelar dose, excluir conta | Título claro, consequência descrita em uma frase, botão perigoso e botão "Voltar" com o mesmo peso visual |
| **Aviso de fonte e versão** | rodapé de conteúdo vacinal | Mostra fonte, versão e a frase de que o app não substitui a caderneta; marca "Calendário de exemplo" quando `is_fictitious` |
| **Janela (modal)** | folha no celular, cartão centralizado no tablet e na web | Usada por Adicionar pessoa, Editar pessoa, Adicionar dose e detalhe da dose (a tela de trás continua visível sob o véu); papel de diálogo com o título como nome; fecha pelo botão "Fechar", tocando no véu e com Esc na web; sem histórico, volta ao início; a entrada (véu e subida) para com "Reduzir movimento" |
| **Navegação** | barra inferior, lateral | 4 abas (Doses, Família, Histórico, Conta) e o botão do assistente; aba atual com pílula atrás do ícone e texto em negrito, não só cor |
| **Estado vazio** | | Ícone, título que convida ("Vamos cadastrar a primeira pessoa") e um botão de ação |
| **Estado de erro** | | O que aconteceu, o que fazer, botão "Tentar de novo"; nunca mensagem técnica |
| **Estado carregando** | esqueleto e indicador | Anuncia "Carregando" ao leitor de tela; sem tela em branco |

### Selo de estado da dose

| Estado | Rótulo | Ícone | Cor (Claro) | Dica de leitura |
|---|---|---|---|---|
| `PENDING` | Pendente | relógio | `pendente` | "Ainda sem data marcada" |
| `SCHEDULED` | Agendada | calendário | `agendada` | "Marcada para DD/MM" |
| `OVERDUE` | Atrasada | triângulo de alerta | `atrasada` | "Era para DD/MM" |
| `APPLIED` | Aplicada | círculo com confirmação | `aplicada` | "Aplicada em DD/MM" |
| `CANCELLED` | Cancelada | círculo com X (texto riscado) | `cancelada` | "Não é mais necessária" |

## 4. Telas principais (MVP)

Cada tela tem versão **compacta (celular)** e **expandida (web)**. O protótipo está no Figma (seção 8).

| Tela | Requisito | Celular | Web |
|---|---|---|---|
| Entrar e criar conta | RF01 | Uma coluna, botão de largura total | Duas colunas: lateral de 560 com a marca e formulário de 440 (implementado em 07/10/2026, ver `docs/14-login-proprio.md`) |
| Consentimento | RF09 | Texto em linguagem simples, botão "Aceito" | Mesmo, em coluna de leitura |
| Início: pessoas da família | RF02 | Lista de cartões de membro | Grade de cartões ao lado da barra lateral |
| Doses | RF03 e RF04 | Faixa de pessoas (chips), bloco de resumo com anel, cartões de dose em "Precisam de atenção" (com o botão rápido **Aplicar**) e "Próximas"; as "Aplicadas" (até 5) ficam recolhidas atrás de um botão enquanto há o que resolver | Duas colunas |
| Detalhe da dose | RF04 | Ações: agendar, registrar aplicação, cancelar | Painel ao lado da lista |
| Histórico | RF08 | Doses aplicadas e canceladas da **família inteira**, agrupadas por ano; cada cartão mostra "Pessoa, data" | Tabela (Vacina, Pessoa, Data, Estado) |
| Perguntar por voz | RF06 | Botão grande de voz e resultado | Mesmo, com atalho de teclado |
| Assistente (chatbot) | RF07 | Conversa com respostas e fonte; abre pelo **microfone no centro da barra de navegação** (celular) ou pelo botão em destaque no pé da barra lateral (tablet e computador) | Coluna central |
| Conta e privacidade | RF09 | "Seus dados" (e-mail), tema em botões de rádio (seguir o aparelho, Claro, Escuro, Alto contraste), privacidade, **sair** e **excluir conta** com confirmação | Cartões lado a lado; botões em linha |

## 5. Acessibilidade: checklist (RNF04)

Verificar em toda tela nova, nos três temas e a 200% de texto.

- [ ] Texto normal com contraste de 4,5:1 ou mais; texto grande e componentes com 3:1 ou mais.
- [ ] Nenhuma informação só por cor; todo estado tem ícone e texto.
- [ ] Alvos de toque com 48 dp ou mais (56 dp nas ações principais) e 8 dp de folga.
- [ ] Texto a 200% sem perda de conteúdo, sem rolagem horizontal e sem sobreposição.
- [ ] Todo elemento interativo com rótulo de acessibilidade, papel e estado (`accessibilityLabel`, `accessibilityRole`, `accessibilityState` no app; atributos ARIA na web).
- [ ] Ordem de foco e de leitura igual à ordem visual; foco visível; operável só por teclado na web.
- [ ] Erros descritos em texto, ligados ao campo, e anunciados ao leitor de tela.
- [ ] Voz com alternativa de digitação; microfone negado tratado com mensagem clara.
- [ ] Respeita "reduzir movimento".
- [ ] Linguagem simples, sem sigla; aviso de fonte e de que não substitui a caderneta.
- [ ] Testado com leitor de tela (TalkBack, VoiceOver e um leitor na web) nas telas principais. Roteiro e tabelas de resultado em `docs/07-testes/acessibilidade-manual.md` (ainda não executado).

## 6. Como os tokens entram no código (SCRUM-23)

Implementado em `apps/mobile`:

1. `tokens.json` continua sendo a **fonte única**. O `tailwind.config.js` lê o arquivo e expõe cada cor como variável CSS (`bg-fundo`, `text-texto`, `border-borda`...), além de espaçamento, raios, bordas, alturas de toque (`min-h-toque` 48 dp, `min-h-principal` 56 dp), tamanhos de texto, famílias e breakpoints (`medio:` 600, `expandido:` 1024). Os nomes das classes seguem o vocabulário do design system (em português), 1:1 com as variáveis do Figma.
2. O `ThemeProvider` (`src/theme/theme-provider.tsx`, Context API, ADR-006) grava as cores do tema ativo como variáveis (`--cor-<token>`). Por padrão segue o sistema (claro ou escuro). **Alto contraste** é escolha do usuário na Conta e também é o tema de quem usa "Seguir o aparelho" e pediu mais contraste ao sistema (`src/theme/contraste-do-sistema.ts`): na web, `prefers-contrast: more` ou o modo de cores forçadas do Windows (`forced-colors: active`); no iOS, "Aumentar contraste"; no Android, "Texto de alto contraste". Quem fixou Claro ou Escuro na Conta não é afetado. Só a leitura na web foi exercitada em teste automatizado; iOS e Android dependem de teste em aparelho.
3. A fonte Atkinson Hyperlegible é carregada com `expo-font` (pacote `@expo-google-fonts`); **verificado na web** (as duas fontes carregam e o título usa a negrito).
4. Componentes base já criados: Texto, Botão, Cartão, Selo de estado da dose e Aviso de fonte, mais o cartão de dose. Os testes (Jest + React Native Testing Library) verificam papéis, rótulos, estados, dica de leitura e o aviso de fonte; um teste confere que os três temas têm os mesmos tokens e que os contrastes mínimos (4,5:1; 7:1 no Alto contraste) valem.

Estados de carregando, erro e vazio já existem (`src/components/estados.tsx`) e a tela de doses os usa. O erro nunca mostra mensagem técnica e oferece "Tentar de novo".

Lição de implementação: duas classes de cor no mesmo elemento (por exemplo `text-texto` e `text-sobrePrimaria`) disputam pela ordem do CSS gerado, não pela ordem escrita. O componente Texto só aplica a cor padrão quando quem chama não escolheu outra. Contraste dos botões verificado no navegador nos três temas (mínimo de 6,5:1).

Navegação: quatro abas (Doses, Família, Histórico, Conta), como no design de referência. Os ícones são SVG próprios (`src/components/icone.tsx`), sem biblioteca externa. Limitações conhecidas: o aviso de "texto a 200%" e o teste com leitores de tela ainda precisam ser feitos à mão.

As versões exatas de NativeWind, Expo e da fonte estão em `docs/tech-versions.md`.

### 6.1 Responsividade implementada (web em computador)

A seção 2.5 está implementada no app (`src/lib/layout.ts`, `src/components/barra-de-navegacao.tsx` e `src/components/grade.tsx`):

- **Compacto** (menos de 600 px): barra de abas **embaixo**, uma coluna.
- **Médio** (600 a 1023 px): barra **lateral compacta** de 96 px (ícone e texto), uma coluna.
- **Expandido** (1024 px ou mais): barra **lateral fixa** de 248 px, com o logo e o texto de cada item (itens de 56 px, raio 12); conteúdo com no máximo 960 px **mais** a margem de 32 px de cada lado, espaço de 32 px entre blocos (24 px no celular), **ação principal à direita do título** e **listas de cartões em duas colunas** com 16 px de espaço.
- Cada item de navegação é um **link** de verdade (`role=link`, `aria-current=page` na página atual), com destaque que não depende só da cor e estado de passar o mouse.
- Verificado no navegador em 390, 800 e 1280 px. Ao arrastar a janela, o navegador avisa o app do novo tamanho; nas telas de celular e tablet o layout é decidido pela largura na carga e a cada redimensionamento.

## 7. Linguagem e microcopy

- Texto em português do Brasil, frases curtas, voz ativa, sem "por favor", sem exclamação e sem jargão.
- **Estados da dose:** Pendente, Agendada, Atrasada, Aplicada, Cancelada (sempre com essa grafia).
- **Botões** começam com verbo: "Agendar", "Registrar aplicação", "Cancelar dose", "Excluir minha conta".
- **Erros** dizem o que aconteceu e o que fazer: "Não foi possível salvar. Confira sua internet e tente de novo."
- **Datas** no formato DD/MM/AAAA; com 200% de texto podem quebrar em duas linhas.
- **Nunca** dar orientação médica individual; o assistente responde com conteúdo curado e cita a fonte (RF07, RNF10).

## 8. Protótipo no Figma

Arquivo: [Vacina-em-dia](https://www.figma.com/design/lZboLAlTDtA2cJQRyKtcdW/Vacina-em-dia) (chave `lZboLAlTDtA2cJQRyKtcdW`). Estado em 20/10/2026 (final):

| Parte | Situação |
|---|---|
| Variáveis de cor | **Na versão 2** (tokens 2.0.0): 36 variáveis por tema, nas coleções **Cor (Claro)**, **Cor (Escuro)** e **Cor (Alto contraste)**, espelhando `tokens.json` |
| Medidas | **Na versão 2**: coleção **Medidas** com 21 variáveis (espaçamento, raios, bordas e alvos de toque) |
| Estilos de texto | **Na versão 2**: 10 estilos com Atkinson Hyperlegible (inclui Exibição e Destaque) |
| Sombras | **Feitas**: 6 estilos (`Sombra/1`, `2` e `3`, em Claro e Escuro; no Alto contraste não há sombra) |
| Componentes | **Na versão 2** (tema Claro): 16 componentes com variantes e propriedades de texto numa seção da página "Fundamentos e componentes": Botão, Campo de texto, Selo de estado, Cartão de dose, Item de navegação, Cartão de membro, Opção, Interruptor, Avatar, Botão de voz, Cartão de seção, Aviso de fonte e versão, Estado vazio, Estado de erro, Estado carregando e Mensagem do chat. Os da versão 1 foram renomeados com o prefixo "v1 ·" |
| Telas do celular (versão 2) | **Feitas** em 20/10/2026 (pelo Figma MCP, com variáveis e estilos ligados): Entrar, Doses (Claro, Escuro e Alto contraste), Família, Histórico, Conta, Detalhe da dose e Assistente; mais Apresentação do app, Criar conta, Esqueci a senha, Postos de saúde, a Conta completa (foto, texto, movimento, tema, privacidade, Pix) e as janelas Adicionar dose, Adicionar pessoa, Apoie o projeto (com QR de exemplo) e Ler caderneta por foto |
| Telas da web (versão 2) | **Feitas** em 20/10/2026 (página "Telas: tablet e web"): Doses em Claro, Escuro e Alto contraste, Conta com cartões de mesma altura, janela Adicionar dose, e a Apresentação em duas larguras (web grande e web pequena) |
| Telas antigas (versão 1) | As 4 da página "Telas: celular" foram renomeadas com o prefixo "v1 ·" (Entrar, Consentimento, Família e Calendário do membro); apague depois de conferir as novas |
| A fazer | Conferir as telas novas (as "v1 ·" foram apagadas pelo autor em 20/10/2026); fotos das pessoas fictícias na Apresentação (o Figma MCP não importa imagens; as telas usam avatares); as telas montadas por código ainda não usam as instâncias dos componentes v2; os componentes só existem no tema Claro (o plano Starter tem um modo por coleção) |

**Como foi feito e por quê.** Os tokens foram aplicados pelo Figma MCP em 15/10/2026 (uma chamada). Em seguida o limite de chamadas do MCP acabou: no plano Starter, assentos View (e Collab) têm até **20 chamadas por mês**; planos Education têm 200 por dia (documentação do Figma consultada em 15/10/2026). Por isso as telas ficaram em um plugin local, que não tem esse limite.

**Limites do plano Starter do Figma** (encontrados na construção):

- **Um modo por coleção.** Por isso os temas são **coleções separadas** com as mesmas variáveis e os mesmos nomes, em vez de três modos de uma coleção. Se o plano passar a permitir modos, basta juntar as coleções (o `tokens.json` é a fonte).
- **Três páginas no máximo.** Páginas usadas: "Fundamentos e componentes", "Telas: celular" e "Telas: tablet e web".
- **Limite de chamadas do Figma MCP** (acima). O plano de estudante do Figma (Education) costuma liberar o plano Professional sem custo; conferir em figma.com/education.

Tudo o que foi criado usa variáveis e estilos (nenhuma cor ou medida solta), então a conferência de contraste vale para o arquivo.

## 9. Referências

- WORLD WIDE WEB CONSORTIUM. *Web Content Accessibility Guidelines (WCAG) 2.1*. 2018. Critérios 1.4.3 (contraste mínimo), 1.4.4 (redimensionar texto), 1.4.11 (contraste de não texto) e 2.5.5 (tamanho do alvo).
- BRAILLE INSTITUTE. *Atkinson Hyperlegible*. Fonte livre desenhada para legibilidade.
- Pesquisas sobre alvos de toque para pessoas idosas, consultadas em 06/10/2026 (por exemplo, o resumo do W3C Mobile Accessibility Task Force sobre tamanho de alvo); os valores variam entre estudos, por isso adotamos margens acima do mínimo do WCAG.

## 10. Versão 3: redesenho em andamento (ADR-036, B77)

Esta seção descreve o **alvo** do redesenho aprovado em 16/11/2026. Enquanto os PRs 1 a 9 não entram, as seções 1 a 8 acima continuam sendo a descrição do que está no código. A cada PR, o trecho correspondente das seções 2, 3 e 4 é atualizado e o item da tabela 10.7 passa a "feito". O protótipo de referência é o quadro "Vacina em Dia: novo design" (Claude); o Figma da versão 2 fica como histórico.

### 10.1 O que continua e o que muda

| Continua | Muda |
|---|---|
| Paleta e os três temas, Atkinson Hyperlegible, base de 18 dp, alvos de 48 e 56 dp, contrastes, nunca só pela cor | Forma (raios e contornos), hierarquia de botões, navegação, cabeçalho de tela, bloco de resumo, movimento |

### 10.2 Forma e profundidade

- **Cartão:** raio 24, fio de 1 px (`bordaSuave`) e sombra suave; sem contorno de 2 px. No Alto contraste: borda de 3 px, sem sombra.
- **Controles** (botão secundário, campo, opção, interruptor, chip): contorno de 2 px na cor `borda` (3:1 ou mais). É o que separa controle de conteúdo.
- **Raios novos:** campo 16, botão 18, cartão 24, folha 32, selo e chip totalmente arredondados.
- **Bloco de resumo:** um por tela, com degradê de `primaria` a `primariaProfunda`, texto em `sobPrimaria`, e o progresso em anel. No Escuro e no Alto contraste, cor chapada.
- **Ícone de estado em "azulejo":** quadrado arredondado de 56 dp com a cor `...Suave` do estado e o ícone na cor do estado; o selo de texto ao lado continua obrigatório.

### 10.3 Navegação e estrutura de tela

- **Barra inferior (celular):** Doses, Família, **microfone central** (Assistente), Histórico, Conta. O microfone tem 64 dp, dentro da barra de 84 dp (fora da área da barra, o toque falharia no Android), com rótulo "Abrir o assistente" e dica "Pergunte sobre vacinas por voz ou por texto". O balão flutuante deixou de existir (PR 2).
- **Web e tablet:** barra lateral com os itens (Doses, Família, Histórico, Postos) e, no pé, o assistente em destaque (no computador com o texto "Assistente, fale ou escreva"; no tablet só o círculo), "Sair" e Conta.
- **Cabeçalho padrão:** título (`titulo1`, 30/36), subtítulo de apoio opcional e a ação à direita. Em Doses, o título é uma saudação com a data e a faixa de pessoas logo abaixo.
- **Faixa de pessoas:** chips de 56 dp com avatar (inicial e cor; sem foto de membro, ver B78), ponto vermelho com a contagem acessível quando há dose atrasada.
- **Ordem de uma tela de lista:** cabeçalho, resumo, "Precisam de atenção", "A caminho", "Já aplicadas" (recolhido), fonte e aviso.
- **Janelas:** folha de 32 dp de raio com alça no topo (celular) e cartão centralizado (web). Confirmação de ação perigosa em caixa centralizada, com a consequência escrita e os dois botões de peso parecido.

### 10.4 Botões

| Tipo | Uso | Aparência |
|---|---|---|
| Principal | Uma ação por tela (por exemplo, "Registrar aplicação") | Fundo `primaria`, texto `sobPrimaria`, 56 dp |
| Secundário | Alternativas | Fundo `superficie`, contorno de 2 px `borda`, 56 dp |
| Texto | Ações de menor peso | Sem fundo, 48 dp; em vermelho (`erro`) para cancelar e excluir |
| Rápido | "Aplicar" no cartão da dose atrasada | Principal compacto, 48 dp de altura |

A ação rápida registra com a data de hoje e confirma antes de gravar, mostrando a data e permitindo trocá-la (aplicar exige data menor ou igual a hoje).

### 10.5 Regra de texto longo (quebra e reticências)

| Tipo de texto | Tratamento |
|---|---|
| Nome da vacina e da dose, estado, datas, erros, botões, rótulos de campo, fonte e avisos | **Quebra de linha, nunca reticências.** O cartão cresce em altura |
| E-mail, nome de pessoa em ficha ou chip, endereço de posto, linhas de apoio | **Reticências** em 1 ou 2 linhas (`truncar` do componente `Texto`) |

- Quem trunca fornece o texto inteiro no rótulo de acessibilidade, na dica ao passar o mouse (web) e na tela de detalhe.
- O truncamento **desliga** com "Tamanho do texto" em Grande ou Maior, ou com fonte do aparelho acima de 130%: o texto quebra (WCAG 1.4.4).
- Todo contêiner de texto tem `min-width: 0` e permite encolher; e-mails e códigos longos usam quebra em qualquer ponto (`overflow-wrap: anywhere`) quando não truncam.
- Teste de aceite de cada tela: nome de pessoa e e-mail muito longos, a 200% de texto, sem rolagem horizontal e sem texto sobreposto.

### 10.6 Consistência (regras verificadas por lint e revisão)

1. Texto só pelo componente `Texto` e suas variantes; nada de tamanho de fonte avulso.
2. Cor só por token; nenhum hexadecimal em arquivo `.tsx`.
3. Espaçamento só na escala 4, 8, 12, 16, 24, 32 e 48; margens de tela de 16, 24 e 32.
4. Raios, sombras, durações e curvas só dos tokens.
5. Um botão principal por tela; hierarquia da seção 10.4.
6. Texto alinhado à esquerda; números e datas no mesmo estilo em todas as telas (DD/MM/AAAA).
7. Ícones só do conjunto do projeto (`src/components/icone.tsx` e `assets/icones`), com ícone novo desenhado no mesmo traço de 2 px.
8. Todo estado novo (carregando, vazio, erro, desativado) usa os componentes de `estados.tsx`.

### 10.7 Movimento

Régua única de tempos e curvas (ADR-037, `duracoes` e `curvas` em `tokens.json`). Cada tempo tem um uso fixo; abrir é mais lento que fechar, e nada que fecha espera.

| Token | Valor | Onde entra |
|---|---|---|
| `escalonamento` | 40 ms | Atraso entre blocos e linhas que entram em sequência |
| `micro` | 80 ms | Espera de dicas; início do traço do visto |
| `rapida` | 150 ms | Fechar janelas e menus; trocar texto no lugar |
| `passo` | 250 ms | Abas deslizantes, acordeão, abrir janela, toque em cartão |
| `media` | 350 ms | Entrada de blocos, aviso, número que sobe, interruptor, troca de capítulo |
| `lenta` | 400 ms | Painéis que abrem, esqueleto que vira conteúdo |
| `enfase` | 500 ms | Visto da dose aplicada, entrada da promessa |

Curvas: `padrao` `cubic-bezier(.22,1,.36,1)` para tudo que abre, fecha, desliza ou muda de tamanho; `salto` `cubic-bezier(.34,1.35,.64,1)` só em entradas curtas (visto, interruptor, número), nunca em saída. Entrada de blocos sobe 14 px e aparece; o aviso de confirmação ("BCG: dose aplicada") sobe em 350 ms e sai em 250 ms; o interruptor passa do fim e assenta (`salto`, 350 ms); a pílula do segmentado desliza em 250 ms; listas que carregam mostram esqueleto que pulsa (1,4 s) e o conteúdo entra com fade; o campo com erro balança uma vez (350 ms); toque com escala de 0,95 a 0,98; o anel de progresso preenche em 900 ms (ciclo próprio). Nada é essencial para entender a tela; tudo para com "Reduzir movimento" (ADR-026), e o Alto contraste fica parado.

### 10.8 Andamento por PR

| PR | Conteúdo | Situação |
|---|---|---|
| 0 | ADR-036, esta seção e o backlog (B77 e B78) | feito (#276) |
| 1 | Tokens 3.0.0, componentes base (`Texto` com `truncar`, `Botao` com `texto` e `compacto`, `Chip`, `Segmentado`, `BlocoResumo`, `AzulejoDeEstado`), regras de lint | feito (#277) |
| 2 | Barra inferior com microfone central; fim do balão | feito (#278) |
| 3 | Doses e detalhe da dose; ação rápida | feito (#279) |
| 4 | Família, formulários, janelas e confirmações | feito (#280) |
| 5 | Histórico, Painel de gráficos e Conta (atalhos, azulejo da marca, chips, caixas de exclusão) | feito (#281) |
| 6 | Postos, Viagem e Novidades (azulejo da marca, distância em selo, destino da viagem em segmentado, títulos sem corte) | feito (#282) |
| 7 | Acesso: Entrar e Criar conta com subtítulo e nota de privacidade (landing, abertura e consentimento já estavam no estilo novo) | feito (#283) |
| 8 | App instalável: convite para instalar depois da primeira dose (botão no Android e no computador, passo a passo no iPhone) | feito (#284) |
| 9 | Fechamento: acessibilidade, capturas e documentos | feito (#285) |
