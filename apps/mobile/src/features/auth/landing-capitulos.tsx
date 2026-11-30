import { useEffect, useRef, useState, type ReactNode } from 'react';
import {
  Animated,
  Image,
  Pressable,
  useWindowDimensions,
  View,
  type ViewStyle,
} from 'react-native';
import { CURVA, DURACAO, USA_DRIVER_NATIVO, VistaAnimada } from '../../components/animacao';
import { Cartao } from '../../components/cartao';
import { Icone } from '../../components/icone';
import { usePosicaoDaRolagem, useRolarAte } from '../../components/rolagem-animada';
import { Texto } from '../../components/texto';
import { useMovimentoReduzido, useThemeColors, useVisual } from '../../theme/theme-provider';
import {
  capituloDe,
  destinoDoCapitulo,
  posicaoNosCapitulos,
  topoDaSecao,
} from './capitulos-rolagem';
import { FOTOS, type Foto } from './fotos';
import { Ondas } from './ondas';

/** Os três capítulos: uma pessoa (fictícia) por fase da vida, com a interface que ela mais usa. */
const CAPITULOS: readonly {
  foto: Foto;
  cor: 'primariaSuave' | 'avatarD' | 'agendadaSuave';
  nome: string;
  papel: string;
  titulo: string;
  texto: string;
  cartao: 'calendario' | 'familia' | 'voz';
}[] = [
  {
    foto: FOTOS.mariana,
    cor: 'primariaSuave',
    nome: 'Mariana, 32 anos',
    papel: 'Mãe de primeira viagem',
    titulo: 'Quais doses do bebê estão chegando?',
    texto:
      'Sem procurar a caderneta de papel. O app mostra o que está atrasado, o que está agendado e o que já foi aplicado.',
    cartao: 'calendario',
  },
  {
    foto: FOTOS.carla,
    cor: 'avatarD',
    nome: 'Carla, 45 anos',
    papel: 'Cuida de vários familiares',
    titulo: 'Todo mundo no mesmo lugar',
    texto:
      'Troca de pessoa em um toque e divide o cuidado com outros responsáveis, usando um código de convite.',
    cartao: 'familia',
  },
  {
    foto: FOTOS.jose,
    cor: 'agendadaSuave',
    nome: 'Sr. José, 68 anos',
    papel: 'Prefere falar a digitar',
    titulo: 'Pergunte em voz alta',
    texto:
      'Letras grandes, contraste que ele escolhe e um botão de microfone sempre à vista. A resposta vem com a fonte oficial.',
    cartao: 'voz',
  },
];

/** Entra e sai de cena por opacidade e deslocamento; sai da frente do toque quando escondido. */
function Revezar({
  visivel,
  children,
  className = '',
}: {
  visivel: boolean;
  children: ReactNode;
  className?: string;
}) {
  const reduzido = useMovimentoReduzido();
  const valor = useRef(new Animated.Value(visivel ? 1 : 0)).current;
  useEffect(() => {
    if (reduzido) {
      valor.setValue(visivel ? 1 : 0);
      return undefined;
    }
    const animacao = Animated.timing(valor, {
      toValue: visivel ? 1 : 0,
      duration: DURACAO.media,
      easing: CURVA.padrao,
      useNativeDriver: USA_DRIVER_NATIVO,
    });
    animacao.start();
    return () => animacao.stop();
  }, [visivel, reduzido, valor]);
  return (
    <VistaAnimada
      pointerEvents={visivel ? 'auto' : 'none'}
      aria-hidden={!visivel}
      className={className}
      style={{
        opacity: valor,
        transform: [
          { translateY: valor.interpolate({ inputRange: [0, 1], outputRange: [18, 0] }) },
        ],
      }}
    >
      {children}
    </VistaAnimada>
  );
}

/** Linha de uma dose no cartão do primeiro capítulo. */
function LinhaDeDose({
  icone,
  fundo,
  cor,
  nome,
  situacao,
}: {
  icone: 'atrasada' | 'agendada' | 'aplicada';
  fundo: string;
  cor: string;
  nome: string;
  situacao: string;
}) {
  return (
    <View className="flex-row items-center gap-md">
      <View
        aria-hidden
        className="h-[38px] w-[38px] items-center justify-center rounded-[12px]"
        style={{ backgroundColor: fundo }}
      >
        <Icone nome={icone} cor={cor} tamanho={20} />
      </View>
      <View className="min-w-0 flex-1">
        <Texto variante="corpoNegrito">{nome}</Texto>
        <Texto variante="apoio" className="text-textoSecundario">
          {situacao}
        </Texto>
      </View>
    </View>
  );
}

/** Cartão de interface de cada capítulo (dados de exemplo). */
function CartaoDoCapitulo({ tipo }: { tipo: (typeof CAPITULOS)[number]['cartao'] }) {
  const cores = useThemeColors();
  if (tipo === 'calendario') {
    return (
      <>
        <Texto variante="corpoNegrito">Calendário de Helena</Texto>
        <LinhaDeDose
          icone="atrasada"
          fundo={cores.atrasadaSuave}
          cor={cores.atrasada}
          nome="BCG, dose única"
          situacao="Era para 01/08/2026"
        />
        <LinhaDeDose
          icone="agendada"
          fundo={cores.agendadaSuave}
          cor={cores.agendada}
          nome="Covid-19, reforço"
          situacao="Agendada para 25/11/2026"
        />
        <LinhaDeDose
          icone="aplicada"
          fundo={cores.aplicadaSuave}
          cor={cores.aplicada}
          nome="Rotavírus, 1ª dose"
          situacao="Aplicada"
        />
      </>
    );
  }
  if (tipo === 'familia') {
    const linhas = [
      ['1 atrasada', 'Helena', 'bg-atrasadaSuave', 'text-atrasada'],
      ['1 agendada', 'Pedro', 'bg-agendadaSuave', 'text-agendada'],
      ['Nenhuma atrasada', 'Carla', 'bg-aplicadaSuave', 'text-aplicada'],
    ] as const;
    return (
      <>
        <Texto variante="corpoNegrito">Sua família</Texto>
        {linhas.map(([estado, pessoa, fundo, texto]) => (
          <View key={pessoa} className="flex-row items-center gap-md">
            <View className={`rounded-selo px-md py-xs ${fundo}`}>
              <Texto variante="rotulo" className={texto}>
                {estado}
              </Texto>
            </View>
            <Texto>{pessoa}</Texto>
          </View>
        ))}
      </>
    );
  }
  return (
    <>
      <Texto variante="apoio" className="text-textoSecundario">
        Você perguntou
      </Texto>
      <Texto variante="corpoNegrito">Quando é a próxima dose da Helena?</Texto>
      <Texto variante="apoio" className="text-textoSecundario">
        Resposta
      </Texto>
      <Texto>A próxima é a Covid-19, reforço, agendada para 25/11/2026.</Texto>
      <View className="flex-row items-center gap-sm">
        <Ondas cor={cores.primaria} barras={6} altura={26} />
        <Texto variante="apoio" className="flex-1 text-textoSecundario">
          Fonte: Calendário Nacional, Ministério da Saúde
        </Texto>
      </View>
    </>
  );
}

/** Foto da pessoa recortada, em pé na base do quadro colorido do capítulo. */
function PessoaDoCapitulo({ foto, altura = '94%' }: { foto: Foto; altura?: `${number}%` }) {
  return (
    <View className="absolute bottom-0 left-0 right-0 items-center" style={{ height: altura }}>
      <Image
        source={foto.fonte}
        accessibilityLabel={foto.alt}
        accessibilityIgnoresInvertColors
        // `contain` mantém a proporção da foto (640 x 856) em qualquer caixa: nunca estica a pessoa.
        resizeMode="contain"
        style={{ width: '100%', height: '100%' }}
      />
    </View>
  );
}

/** Meia largura da passagem entre dois capítulos, em "posições" (um capítulo vale 1). */
const PASSAGEM = 0.22;

/**
 * Fundo colorido e foto de um capítulo, em uma "folha" que sobe por cima da anterior conforme a
 * rolagem. As folhas são opacas: parada no meio do caminho, a tela mostra duas metades inteiras,
 * nunca duas pessoas sobrepostas. Dentro da folha a foto anda um pouco, para dar profundidade.
 */
function FolhaDoCapitulo({
  indice,
  posicao,
  altura,
  cor,
  foto,
  atual,
}: {
  indice: number;
  posicao: Animated.Value;
  altura: number;
  cor: string;
  foto: Foto;
  atual: boolean;
}) {
  const subida =
    indice === 0
      ? 0
      : posicao.interpolate({
          inputRange: [indice - PASSAGEM, indice + PASSAGEM],
          outputRange: [altura, 0],
          extrapolate: 'clamp',
        });
  const profundidade = posicao.interpolate({
    inputRange: [indice, indice + 1],
    outputRange: [10, -10],
    extrapolate: 'clamp',
  });
  return (
    <VistaAnimada
      testID={`folha-${indice}`}
      aria-hidden={!atual}
      className="absolute inset-0 overflow-hidden"
      style={{ backgroundColor: cor, transform: [{ translateY: subida }] }}
    >
      <VistaAnimada
        className="absolute inset-0"
        style={{ transform: [{ translateY: profundidade }] }}
      >
        <PessoaDoCapitulo foto={foto} />
      </VistaAnimada>
    </VistaAnimada>
  );
}

/**
 * Marcador de progresso: um botão por pessoa, com uma barra que enche conforme a rolagem passa pelo
 * capítulo dela. Tocar leva a rolagem até o capítulo. O escolhido se distingue pela borda, pelo
 * texto em destaque e pelo estado anunciado, não só pela cor.
 */
function MarcadorDeCapitulos({
  atual,
  posicao,
  aoEscolher,
}: {
  atual: number;
  posicao: Animated.Value;
  aoEscolher: (indice: number) => void;
}) {
  return (
    <View className="flex-row gap-md">
      {CAPITULOS.map((c, indice) => {
        const nome = c.nome.split(',')[0] ?? c.nome;
        const escolhido = atual === indice;
        return (
          <Pressable
            key={c.nome}
            accessibilityRole="button"
            accessibilityLabel={`Ver ${nome}`}
            accessibilityState={{ selected: escolhido }}
            aria-selected={escolhido}
            onPress={() => aoEscolher(indice)}
            className={`min-h-toque flex-1 justify-between gap-sm rounded-botao border-padrao px-md py-sm ${
              escolhido ? 'border-primaria bg-primariaSuave' : 'border-bordaSuave bg-superficie'
            }`}
          >
            <Texto
              variante={escolhido ? 'corpoNegrito' : 'corpo'}
              className={escolhido ? 'text-primaria' : 'text-textoSecundario'}
            >
              {nome}
            </Texto>
            <View aria-hidden className="h-[6px] overflow-hidden rounded-selo bg-bordaSuave">
              <VistaAnimada
                className="h-full rounded-selo bg-primaria"
                style={{
                  width: posicao.interpolate({
                    inputRange: [indice, indice + 1],
                    outputRange: ['0%', '100%'],
                    extrapolate: 'clamp',
                  }),
                }}
              />
            </View>
          </Pressable>
        );
      })}
    </View>
  );
}

/**
 * "Para quem é": três capítulos, um por pessoa. No computador a seção fica presa à tela enquanto a
 * pessoa rola: a folha com a foto e a cor de cada capítulo sobe por cima da anterior no ritmo da
 * rolagem, e o marcador mostra o quanto falta; tocar num nome leva até ele. O texto e o cartão
 * trocam por tempo (350 ms), para nunca ficarem apagados quando a pessoa para de rolar. No celular,
 * no tablet e com "Reduzir movimento" os três aparecem um abaixo do outro, sem prender a rolagem.
 *
 * @param props.preso - Janela larga (computador): usa a seção presa à tela.
 * @param props.className - Classes da caixa da seção (largura e margens da página).
 */
export function CapitulosDeFases({
  preso,
  className = '',
}: {
  preso: boolean;
  className?: string;
}) {
  const cores = useThemeColors();
  const { altoContraste, sombra } = useVisual();
  const reduzido = useMovimentoReduzido();
  const rolagem = usePosicaoDaRolagem();
  const rolarAte = useRolarAte();
  const altura = useWindowDimensions().height;
  const [topoNoConteudo, setTopoNoConteudo] = useState(0);
  const [capitulo, setCapitulo] = useState(0);
  const [alturaDoQuadro, setAlturaDoQuadro] = useState(560);
  const posicao = useRef(new Animated.Value(0)).current;
  const secao = useRef<View>(null);
  const rolado = useRef(0);
  const area = Math.max(560, altura - 24);
  const total = area * 3.4;
  const fixa = preso && !reduzido && rolagem !== null;

  useEffect(() => {
    if (!fixa || !rolagem) return undefined;
    const id = rolagem.addListener(({ value }) => {
      rolado.current = value;
      const nova = posicaoNosCapitulos(
        topoDaSecao(secao.current, topoNoConteudo, value),
        total,
        area,
      );
      posicao.setValue(nova);
      const indice = capituloDe(nova);
      setCapitulo((atual) => (atual === indice ? atual : indice));
    });
    return () => rolagem.removeListener(id);
  }, [fixa, rolagem, topoNoConteudo, total, area, posicao]);

  function escolher(indice: number) {
    setCapitulo(indice);
    const topo = topoDaSecao(secao.current, topoNoConteudo, rolado.current);
    rolarAte?.(destinoDoCapitulo(indice, rolado.current, topo, total, area));
  }

  if (!fixa) {
    return (
      <View className={className}>
        <View className="gap-xxl">
          {CAPITULOS.map((c) => (
            <View key={c.nome} className="gap-lg expandido:flex-row expandido:items-center">
              <View
                className={`h-[320px] w-full overflow-hidden rounded-folha expandido:flex-1 ${
                  altoContraste ? 'border-altoContraste border-borda' : ''
                }`}
                style={{ backgroundColor: cores[c.cor] }}
              >
                <PessoaDoCapitulo foto={c.foto} altura="96%" />
              </View>
              <View className="gap-sm expandido:flex-1">
                <Texto variante="rotulo" className="text-primaria">
                  {`${c.nome} · ${c.papel}`}
                </Texto>
                <Texto variante="titulo2" accessibilityRole="header">
                  {c.titulo}
                </Texto>
                <Texto className="text-textoSecundario">{c.texto}</Texto>
                <Cartao className="gap-md" suave>
                  <CartaoDoCapitulo tipo={c.cartao} />
                </Cartao>
              </View>
            </View>
          ))}
        </View>
      </View>
    );
  }

  const fixo = { position: 'sticky', top: 0, height: area } as unknown as ViewStyle;
  return (
    <View
      className={className}
      onLayout={(evento) => setTopoNoConteudo(evento.nativeEvent.layout.y)}
    >
      <View ref={secao} testID="capitulos-presos" style={{ height: total }}>
        <View style={fixo} className="flex-row items-center gap-[56px]">
          <View className="flex-1 gap-lg" style={{ minHeight: 360 }}>
            <View style={{ minHeight: 330 }}>
              {CAPITULOS.map((c, indice) => (
                <Revezar
                  key={c.nome}
                  visivel={capitulo === indice}
                  className="absolute inset-0 justify-center gap-md"
                >
                  <Texto variante="corpoNegrito" className="text-primaria">
                    {`${c.nome} · ${c.papel}`}
                  </Texto>
                  <Texto variante="titulo1" accessibilityRole="header">
                    {c.titulo}
                  </Texto>
                  <Texto variante="destaque" className="max-w-[460px] text-textoSecundario">
                    {c.texto}
                  </Texto>
                </Revezar>
              ))}
            </View>
            <MarcadorDeCapitulos atual={capitulo} posicao={posicao} aoEscolher={escolher} />
          </View>
          <View className="flex-1 items-center">
            <View
              className="relative w-full max-w-[560px]"
              style={{ aspectRatio: 1, maxHeight: area - 80 }}
              onLayout={(evento) => setAlturaDoQuadro(evento.nativeEvent.layout.height)}
            >
              <View
                className={`absolute inset-0 overflow-hidden rounded-[44px] ${
                  altoContraste ? 'border-altoContraste border-borda' : ''
                }`}
              >
                {CAPITULOS.map((c, indice) => (
                  <FolhaDoCapitulo
                    key={c.nome}
                    indice={indice}
                    posicao={posicao}
                    altura={alturaDoQuadro}
                    cor={cores[c.cor]}
                    foto={c.foto}
                    atual={capitulo === indice}
                  />
                ))}
              </View>
              {CAPITULOS.map((c, indice) => (
                <Revezar
                  key={c.nome}
                  visivel={capitulo === indice}
                  className="absolute bottom-[6%] left-[-3%] w-[68%] max-w-[330px]"
                >
                  <Cartao className="gap-sm p-md" style={sombra(3)}>
                    <CartaoDoCapitulo tipo={c.cartao} />
                  </Cartao>
                </Revezar>
              ))}
            </View>
          </View>
        </View>
      </View>
    </View>
  );
}
