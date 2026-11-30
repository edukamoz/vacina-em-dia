import { useEffect, useRef, useState, type ReactNode } from 'react';
import { Animated, Platform, View, type ViewStyle } from 'react-native';
import { useMovimentoReduzido, useVisual } from '../theme/theme-provider';
import { CURVA, DURACAO, USA_DRIVER_NATIVO, VistaAnimada } from './animacao';
import { podeSeguirOMouse } from './profundidade-do-mouse';

/** Ponto dentro de um cartão, em pixels a partir do canto de cima à esquerda. */
export interface PontoNoCartao {
  x: number;
  y: number;
}

interface ElementoQueOuve {
  getBoundingClientRect: () => { left: number; top: number };
  addEventListener: (nome: string, ouvinte: (evento: PointerEvent) => void) => void;
  removeEventListener: (nome: string, ouvinte: (evento: PointerEvent) => void) => void;
}

/** Só há como saber o que está na tela no navegador, com `IntersectionObserver`. */
function daParaObservar(): boolean {
  return Platform.OS === 'web' && typeof globalThis.IntersectionObserver === 'function';
}

/**
 * Faz o bloco entrar quando aparece na tela, uma vez só: sobe 24 px e surge em 400 ms, com 80 ms de
 * atraso por posição. O elemento é observado onde estiver, sem contas com a posição da rolagem. Com
 * "Reduzir movimento", ou quando não há como saber se apareceu, o conteúdo nunca é escondido.
 *
 * @param props.indice - Posição do bloco na fila de entrada.
 * @param props.intervalo - Atraso entre uma posição e a seguinte, em milissegundos (80 por padrão).
 * @param props.abrir - Além de subir, o bloco cresce de 94% até o tamanho normal.
 * @param props.className - Classes de leiaute da caixa (por exemplo, a largura na grade).
 */
export function AparecerNaTela({
  indice = 0,
  intervalo = DURACAO.micro,
  abrir = false,
  className = '',
  testID,
  children,
}: {
  indice?: number;
  intervalo?: number;
  abrir?: boolean;
  className?: string;
  testID?: string;
  children: ReactNode;
}) {
  const reduzido = useMovimentoReduzido();
  const animar = !reduzido && daParaObservar();
  const caixa = useRef<View>(null);
  const progresso = useRef(new Animated.Value(animar ? 0 : 1)).current;
  const [apareceu, setApareceu] = useState(false);

  useEffect(() => {
    if (!animar) {
      progresso.setValue(1);
      return undefined;
    }
    if (apareceu) {
      const animacao = Animated.timing(progresso, {
        toValue: 1,
        duration: DURACAO.lenta,
        delay: indice * intervalo,
        easing: CURVA.padrao,
        useNativeDriver: USA_DRIVER_NATIVO,
      });
      animacao.start();
      return () => animacao.stop();
    }
    const observador = new IntersectionObserver(
      (entradas) => {
        // Quem já ficou acima da tela (salto pelo menu, por exemplo) também conta como visto.
        if (entradas.some((e) => e.isIntersecting || e.boundingClientRect.bottom < 0)) {
          observador.disconnect();
          setApareceu(true);
        }
      },
      { threshold: 0.15 },
    );
    observador.observe(caixa.current as unknown as Element);
    return () => observador.disconnect();
  }, [animar, apareceu, indice, intervalo, progresso]);

  return (
    <View ref={caixa} className={className}>
      <VistaAnimada
        testID={testID}
        className="grow"
        style={{
          opacity: progresso,
          transform: [
            { translateY: progresso.interpolate({ inputRange: [0, 1], outputRange: [24, 0] }) },
            ...(abrir
              ? [{ scale: progresso.interpolate({ inputRange: [0, 1], outputRange: [0.94, 1] }) }]
              : []),
          ],
        }}
      >
        {children}
      </VistaAnimada>
    </View>
  );
}

/**
 * Escuta o mouse sobre um elemento e informa o ponto dentro dele; `null` quando o mouse sai. O toque
 * e a caneta são ignorados.
 *
 * @returns A função que para de escutar.
 */
export function ouvirMouseNoCartao(
  elemento: ElementoQueOuve,
  aoMover: (ponto: PontoNoCartao | null) => void,
): () => void {
  const mover = (evento: PointerEvent) => {
    if (evento.pointerType !== 'mouse') return;
    const caixa = elemento.getBoundingClientRect();
    aoMover({ x: evento.clientX - caixa.left, y: evento.clientY - caixa.top });
  };
  const sair = () => aoMover(null);
  elemento.addEventListener('pointermove', mover);
  elemento.addEventListener('pointerleave', sair);
  return () => {
    elemento.removeEventListener('pointermove', mover);
    elemento.removeEventListener('pointerleave', sair);
  };
}

/**
 * Brilho suave que segue o mouse dentro de um cartão. Coloque como **primeiro filho** do cartão, para
 * ficar atrás do texto. É só decoração: não recebe toque, não é lido pelo leitor de tela e não existe
 * no toque, com "Reduzir movimento" nem no Alto contraste.
 *
 * @param props.cor - Cor do tema em hexadecimal de seis dígitos; o brilho usa 12% dela.
 */
export function BrilhoDoMouse({ cor }: { cor: string }) {
  const reduzido = useMovimentoReduzido();
  const { altoContraste } = useVisual();
  const camada = useRef<View>(null);
  const [ponto, setPonto] = useState<PontoNoCartao | null>(null);
  const [aceso, setAceso] = useState(false);
  const ligado = podeSeguirOMouse({
    ativo: !altoContraste,
    reduzido,
    plataforma: Platform.OS,
    ponteiroFino:
      Platform.OS === 'web' && typeof window !== 'undefined'
        ? (window.matchMedia?.('(pointer: fine)').matches ?? false)
        : false,
  });

  useEffect(() => {
    const cartao = (camada.current as unknown as { parentElement?: ElementoQueOuve } | null)
      ?.parentElement;
    if (!ligado || !cartao) return undefined;
    return ouvirMouseNoCartao(cartao, (novo) => {
      // Ao sair, o brilho apaga no lugar onde estava, sem pular.
      if (novo) setPonto(novo);
      setAceso(novo !== null);
    });
  }, [ligado]);

  if (!ligado) return null;
  return (
    <View
      ref={camada}
      testID="brilho"
      aria-hidden
      pointerEvents="none"
      className="absolute inset-0"
      style={
        {
          opacity: aceso ? 1 : 0,
          transitionProperty: 'opacity',
          transitionDuration: `${DURACAO.passo}ms`,
          backgroundImage: ponto
            ? `radial-gradient(280px circle at ${ponto.x}px ${ponto.y}px, ${cor}1f, transparent 70%)`
            : undefined,
        } as ViewStyle
      }
    />
  );
}
