import { render, screen } from '@testing-library/react-native';
import { Platform, Text } from 'react-native';
import * as tema from '../theme/theme-provider';
import {
  Camada,
  podeSeguirOMouse,
  posicaoDoPonteiro,
  useProfundidadeDoMouse,
} from './profundidade-do-mouse';

const TUDO_CERTO = { ativo: true, reduzido: false, plataforma: 'web', ponteiroFino: true };

type Ouvinte = (evento: { clientX: number; clientY: number; pointerType: string }) => void;

/** Uma janela de navegador de mentira: guarda os ouvintes para o teste conferir. */
function comNavegador(ponteiroFino: boolean) {
  const ouvintes = new Map<string, Ouvinte>();
  const alvo = window as unknown as Record<string, unknown>;
  const antes = { ...alvo };
  Object.assign(alvo, {
    innerWidth: 1000,
    innerHeight: 800,
    matchMedia: () => ({ matches: ponteiroFino }),
    addEventListener: (nome: string, ouvinte: Ouvinte) => ouvintes.set(nome, ouvinte),
    removeEventListener: (nome: string) => ouvintes.delete(nome),
  });
  const os = jest.replaceProperty(Platform, 'OS', 'web');
  return {
    ouvintes,
    desfazer: () => {
      for (const chave of [
        'innerWidth',
        'innerHeight',
        'matchMedia',
        'addEventListener',
        'removeEventListener',
      ]) {
        alvo[chave] = antes[chave];
      }
      os.restore();
    },
  };
}

function Cena({ ativo }: { ativo: boolean }) {
  const mouse = useProfundidadeDoMouse(ativo);
  return (
    <Camada mouse={mouse} profundidade={12} testID="camada">
      <Text>enfeite</Text>
    </Camada>
  );
}

afterEach(() => jest.restoreAllMocks());

describe('profundidade que segue o mouse (apresentação)', () => {
  test('CT-APP-A01: só segue com mouse de verdade, no site e com movimento liberado', () => {
    expect(podeSeguirOMouse(TUDO_CERTO)).toBe(true);
    for (const mudanca of [
      { ativo: false },
      { reduzido: true },
      { plataforma: 'android' },
      { ponteiroFino: false },
    ]) {
      expect(podeSeguirOMouse({ ...TUDO_CERTO, ...mudanca })).toBe(false);
    }
  });

  test.each([
    [500, 400, 0, 0],
    [0, 0, -1, -1],
    [1000, 800, 1, 1],
    [1500, -90, 1, -1],
  ])('CT-APP-A02: o ponteiro em (%i, %i) vira (%i, %i), dentro de -1 a 1', (x, y, ex, ey) => {
    expect(posicaoDoPonteiro(x, y, 1000, 800)).toEqual({ x: ex, y: ey });
  });

  test('CT-APP-A02b: janela sem tamanho não gera número inválido', () => {
    expect(posicaoDoPonteiro(10, 10, 0, 0)).toEqual({ x: 0, y: 0 });
  });

  test('CT-APP-A03: escuta o ponteiro e para de escutar ao sair da tela', async () => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(false);
    const navegador = comNavegador(true);
    try {
      const { unmount } = await render(<Cena ativo />);
      const mover = navegador.ouvintes.get('pointermove');
      expect(mover).toBeDefined();
      mover?.({ clientX: 900, clientY: 100, pointerType: 'mouse' });
      mover?.({ clientX: 10, clientY: 10, pointerType: 'touch' });
      expect(screen.getByText('enfeite')).toBeOnTheScreen();
      await unmount();
      expect(navegador.ouvintes.size).toBe(0);
    } finally {
      navegador.desfazer();
    }
  });

  test.each([
    ['com Reduzir movimento', true, true, true],
    ['em tela de toque', false, false, true],
    ['quando desligado pela tela', false, true, false],
  ])('CT-APP-A04: não escuta o ponteiro %s', async (_nome, reduzido, fino, ativo) => {
    jest.spyOn(tema, 'useMovimentoReduzido').mockReturnValue(reduzido);
    const navegador = comNavegador(fino);
    try {
      await render(<Cena ativo={ativo} />);
      expect(navegador.ouvintes.size).toBe(0);
      expect(screen.getByText('enfeite')).toBeOnTheScreen();
    } finally {
      navegador.desfazer();
    }
  });
});
