import {
  capituloDe,
  destinoDoCapitulo,
  posicaoNosCapitulos,
  topoDaSecao,
} from './capitulos-rolagem';

// Seção de 2.530 px presa numa tela de 744 px: sobram 1.786 px de caminho para três capítulos.
const TOTAL = 2530;
const AREA = 744;
const CAMINHO = TOTAL - AREA;

describe('capítulos que acompanham a rolagem (apresentação)', () => {
  test.each([
    ['antes de a seção chegar ao alto', 500, 0],
    ['no instante em que prende', 0, 0],
    ['na metade do caminho', -CAMINHO / 2, 1.5],
    ['no fim do caminho', -CAMINHO, 3],
    ['depois que a seção passou', -CAMINHO - 900, 3],
  ])('CT-APP-A05: %s', (_nome, topo, esperado) => {
    expect(posicaoNosCapitulos(topo, TOTAL, AREA)).toBeCloseTo(esperado);
  });

  test('CT-APP-A05b: sem caminho para percorrer, fica no começo', () => {
    expect(posicaoNosCapitulos(-100, AREA, AREA)).toBe(0);
  });

  test.each([
    [0, 0],
    [0.99, 0],
    [1, 1],
    [1.99, 1],
    [2, 2],
    [3, 2],
  ])('CT-APP-A06: na posição %s mostra o capítulo de índice %i', (posicao, indice) => {
    expect(capituloDe(posicao)).toBe(indice);
  });

  test.each([0, 1, 2])(
    'CT-APP-A07: o marcador do capítulo %i leva ao meio do trecho dele',
    (indice) => {
      // A pessoa está 940 px acima da seção, que é onde ela começa nesta janela.
      const destino = destinoDoCapitulo(indice, 0, 940, TOTAL, AREA);
      const topoAoChegar = 940 - destino;
      expect(posicaoNosCapitulos(topoAoChegar, TOTAL, AREA)).toBeCloseTo(indice + 0.5);
    },
  );

  test('CT-APP-A08: usa a medida real da tela quando há navegador', () => {
    const elemento = { getBoundingClientRect: () => ({ top: -200 }) };
    expect(topoDaSecao(elemento, 940, 0)).toBe(-200);
  });

  test('CT-APP-A08b: sem navegador, calcula pelo topo medido menos a rolagem', () => {
    expect(topoDaSecao(null, 940, 1000)).toBe(-60);
  });
});
