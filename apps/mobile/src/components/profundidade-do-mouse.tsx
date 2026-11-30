import { useEffect, useRef, useState, type ReactNode } from 'react';
import { Animated, Platform, type ViewProps } from 'react-native';
import { useMovimentoReduzido } from '../theme/theme-provider';
import { CURVA, DURACAO, VistaAnimada } from './animacao';

/** Posição do ponteiro em relação ao meio da janela: `x` e `y` vão de -1 a 1. */
export interface PosicaoDoMouse {
  x: Animated.Value;
  y: Animated.Value;
}

/**
 * Diz se a decoração pode seguir o mouse. Só no site, com um ponteiro preciso (mouse ou touchpad),
 * com o movimento liberado e quando a tela pede. Pura, para testar sem navegador.
 */
export function podeSeguirOMouse({
  ativo,
  reduzido,
  plataforma,
  ponteiroFino,
}: {
  ativo: boolean;
  reduzido: boolean;
  plataforma: string;
  ponteiroFino: boolean;
}): boolean {
  return ativo && !reduzido && plataforma === 'web' && ponteiroFino;
}

const limitar = (valor: number) => Math.min(1, Math.max(-1, valor));

/**
 * Converte a posição do ponteiro para a escala de -1 a 1, com 0 no meio da janela.
 *
 * @param x - Posição horizontal, em pixels.
 * @param y - Posição vertical, em pixels.
 * @param largura - Largura da janela.
 * @param altura - Altura da janela.
 * @returns `{ x, y }` limitados a -1 e 1; zeros quando a janela não tem tamanho.
 */
export function posicaoDoPonteiro(x: number, y: number, largura: number, altura: number) {
  if (largura <= 0 || altura <= 0) return { x: 0, y: 0 };
  return { x: limitar((x / largura) * 2 - 1), y: limitar((y / altura) * 2 - 1) };
}

/**
 * Acompanha o mouse para dar profundidade à decoração. Nada de conteúdo ou ação depende disso.
 *
 * @param ativo - Se a tela quer o efeito (por exemplo, só no computador).
 * @returns A posição animada, ou `null` quando o efeito está desligado (ver `podeSeguirOMouse`).
 */
export function useProfundidadeDoMouse(ativo: boolean): PosicaoDoMouse | null {
  const reduzido = useMovimentoReduzido();
  const posicao = useRef<PosicaoDoMouse>({
    x: new Animated.Value(0),
    y: new Animated.Value(0),
  }).current;
  const [ligado, setLigado] = useState(false);

  useEffect(() => {
    const noNavegador =
      Platform.OS === 'web' &&
      typeof window !== 'undefined' &&
      typeof window.addEventListener === 'function';
    const pode =
      noNavegador &&
      podeSeguirOMouse({
        ativo,
        reduzido,
        plataforma: Platform.OS,
        ponteiroFino: window.matchMedia?.('(pointer: fine)').matches ?? false,
      });
    setLigado(pode);
    if (!pode) {
      posicao.x.setValue(0);
      posicao.y.setValue(0);
      return undefined;
    }
    const mover = (evento: PointerEvent) => {
      if (evento.pointerType !== 'mouse') return;
      const alvo = posicaoDoPonteiro(
        evento.clientX,
        evento.clientY,
        window.innerWidth,
        window.innerHeight,
      );
      Animated.parallel(
        (['x', 'y'] as const).map((eixo) =>
          Animated.timing(posicao[eixo], {
            toValue: alvo[eixo],
            duration: DURACAO.enfase,
            easing: CURVA.padrao,
            useNativeDriver: false,
          }),
        ),
      ).start();
    };
    window.addEventListener('pointermove', mover);
    return () => window.removeEventListener('pointermove', mover);
  }, [ativo, reduzido, posicao]);

  return ligado ? posicao : null;
}

/**
 * Camada da cena: desloca o filho até `profundidade` pixels conforme o mouse. Valores maiores
 * parecem mais perto de quem olha; negativos andam no sentido contrário (fundo).
 *
 * @param props.mouse - Posição vinda de `useProfundidadeDoMouse`; `null` deixa a camada parada.
 * @param props.profundidade - Deslocamento máximo, em pixels.
 */
export function Camada({
  mouse,
  profundidade,
  children,
  style,
  ...rest
}: {
  mouse: PosicaoDoMouse | null;
  profundidade: number;
  children: ReactNode;
} & ViewProps & { className?: string }) {
  const andar = (valor: Animated.Value) =>
    valor.interpolate({ inputRange: [-1, 1], outputRange: [-profundidade, profundidade] });
  return (
    <VistaAnimada
      {...rest}
      style={[
        style,
        mouse
          ? { transform: [{ translateX: andar(mouse.x) }, { translateY: andar(mouse.y) }] }
          : {},
      ]}
    >
      {children}
    </VistaAnimada>
  );
}
