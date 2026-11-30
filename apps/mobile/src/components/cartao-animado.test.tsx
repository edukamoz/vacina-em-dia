import { act, render, screen } from '@testing-library/react-native';
import { Animated, Platform, Text } from 'react-native';
import * as tema from '../theme/theme-provider';
import { AparecerNaTela, BrilhoDoMouse, ouvirMouseNoCartao } from './cartao-animado';

type Observado = (entradas: { isIntersecting: boolean; boundingClientRect: DOMRect }[]) => void;

/** `IntersectionObserver` de mentira: o teste decide quando o elemento "aparece". */
function comObservador() {
  const estado: { avisar?: Observado; desligado: boolean } = { desligado: false };
  const global_ = globalThis as unknown as Record<string, unknown>;
  const antes = global_['IntersectionObserver'];
  global_['IntersectionObserver'] = class {
    constructor(avisar: Observado) {
      estado.avisar = avisar;
    }
    observe() {}
    disconnect() {
      estado.desligado = true;
    }
  };
  const os = jest.replaceProperty(Platform, 'OS', 'web');
  return {
    estado,
    desfazer: () => {
      global_['IntersectionObserver'] = antes;
      os.restore();
    },
  };
}

const aviso = (isIntersecting: boolean, bottom = 900) => [
  { isIntersecting, boundingClientRect: { bottom } as DOMRect },
];

const cartao = (
  <AparecerNaTela indice={1} testID="caixa">
    <Text>conteúdo</Text>
  </AparecerNaTela>
);

const opacidade = () => {
  const estilos = [screen.getByTestId('caixa').props['style']].flat(3);
  return Object.assign({}, ...estilos).opacity as number | undefined;
};

afterEach(() => jest.restoreAllMocks());

describe('cartões de "O que o app faz" (apresentação)', () => {
  test('CT-APP-A11: fica escondido até aparecer na tela e então entra, uma vez só', async () => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(false);
    const { estado, desfazer } = comObservador();
    try {
      await render(cartao);
      expect(opacidade()).toBe(0);
      await act(async () => estado.avisar?.(aviso(false)));
      expect(estado.desligado).toBe(false);
      await act(async () => estado.avisar?.(aviso(true)));
      expect(estado.desligado).toBe(true);
      expect(screen.getByText('conteúdo')).toBeOnTheScreen();
    } finally {
      desfazer();
    }
  });

  test.each([
    ['sem intervalo definido, usa 80 ms', undefined, 160],
    ['com intervalo de 500 ms, um bloco por vez', 500, 1000],
  ])('CT-APP-A15: %s', async (_nome, intervalo, atraso) => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(false);
    const tempo = jest.spyOn(Animated, 'timing');
    const { estado, desfazer } = comObservador();
    try {
      await render(
        <AparecerNaTela indice={2} intervalo={intervalo}>
          <Text>frase</Text>
        </AparecerNaTela>,
      );
      await act(async () => estado.avisar?.(aviso(true)));
      expect(tempo.mock.calls.at(-1)?.[1]).toMatchObject({ delay: atraso, toValue: 1 });
    } finally {
      desfazer();
    }
  });

  test.each([
    ['a faixa "abre": também cresce de 94% até o tamanho normal', true, 2],
    ['os demais blocos só sobem', false, 1],
  ])('CT-APP-A16: %s', async (_nome, abrir, quantas) => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(false);
    const { desfazer } = comObservador();
    try {
      await render(
        <AparecerNaTela abrir={abrir} testID="caixa">
          <Text>faixa</Text>
        </AparecerNaTela>,
      );
      const estilos = [screen.getByTestId('caixa').props['style']].flat(3);
      expect(Object.assign({}, ...estilos).transform).toHaveLength(quantas);
    } finally {
      desfazer();
    }
  });

  test('CT-APP-A11b: quem já ficou acima da tela aparece pronto', async () => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(false);
    const { estado, desfazer } = comObservador();
    try {
      await render(cartao);
      await act(async () => estado.avisar?.(aviso(false, -50)));
      expect(estado.desligado).toBe(true);
    } finally {
      desfazer();
    }
  });

  test.each([
    ['com Reduzir movimento', true, true],
    ['sem como saber se apareceu', false, false],
  ])('CT-APP-A12: %s, o conteúdo nunca é escondido', async (_nome, reduzido, observador) => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(reduzido);
    const ambiente = observador ? comObservador() : null;
    try {
      await render(cartao);
      expect(opacidade() ?? 1).toBe(1);
      expect(screen.getByText('conteúdo')).toBeOnTheScreen();
    } finally {
      ambiente?.desfazer();
    }
  });

  test('CT-APP-A13: o brilho acompanha o mouse, ignora o toque e solta os ouvintes', () => {
    const ouvintes = new Map<string, (evento: PointerEvent) => void>();
    const elemento = {
      getBoundingClientRect: () => ({ left: 100, top: 40 }),
      addEventListener: (nome: string, f: (evento: PointerEvent) => void) =>
        void ouvintes.set(nome, f),
      removeEventListener: (nome: string) => void ouvintes.delete(nome),
    };
    const posicoes: unknown[] = [];
    const parar = ouvirMouseNoCartao(elemento, (ponto) => posicoes.push(ponto));
    ouvintes.get('pointermove')?.({
      clientX: 130,
      clientY: 90,
      pointerType: 'mouse',
    } as PointerEvent);
    ouvintes.get('pointermove')?.({
      clientX: 500,
      clientY: 500,
      pointerType: 'touch',
    } as PointerEvent);
    ouvintes.get('pointerleave')?.({} as PointerEvent);
    expect(posicoes).toEqual([{ x: 30, y: 50 }, null]);
    parar();
    expect(ouvintes.size).toBe(0);
  });

  test('CT-APP-A14: com Reduzir movimento o brilho nem é desenhado', async () => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(true);
    await render(<BrilhoDoMouse cor="#0b6b52" />);
    expect(screen.queryByTestId('brilho', { includeHiddenElements: true })).toBeNull();
  });
});
