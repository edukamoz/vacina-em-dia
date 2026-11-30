/**
 * Contas da seção "Para quem é" presa à rolagem. A **posição** vai de 0 (a seção acabou de prender)
 * a 3 (vai soltar): a parte inteira diz o capítulo e a fração, o quanto já se andou nele. Funções
 * puras, para testar sem navegador.
 */

/** Quantos capítulos a seção tem. */
export const QUANTOS_CAPITULOS = 3;

const limitar = (valor: number, maximo: number) => Math.min(maximo, Math.max(0, valor));

/**
 * @param topo - Distância do alto da seção ao alto da tela; negativa depois que ela passou.
 * @param total - Altura da seção inteira.
 * @param area - Altura da parte que fica presa.
 * @returns A posição, de 0 a 3.
 */
export function posicaoNosCapitulos(topo: number, total: number, area: number): number {
  const caminho = total - area;
  if (caminho <= 0) return 0;
  return limitar(-topo / caminho, 1) * QUANTOS_CAPITULOS;
}

/** Índice do capítulo (0 a 2) na posição dada. */
export function capituloDe(posicao: number): number {
  return limitar(Math.floor(posicao), QUANTOS_CAPITULOS - 1);
}

/**
 * Para onde rolar quando a pessoa escolhe um capítulo: o meio do trecho dele.
 *
 * @param indice - Capítulo escolhido (0 a 2).
 * @param rolagem - Posição atual da rolagem, em pixels.
 * @param topo - Distância atual do alto da seção ao alto da tela.
 * @returns A nova posição da rolagem, nunca negativa.
 */
export function destinoDoCapitulo(
  indice: number,
  rolagem: number,
  topo: number,
  total: number,
  area: number,
): number {
  const trecho = (total - area) / QUANTOS_CAPITULOS;
  return Math.max(0, rolagem + topo + (indice + 0.5) * trecho);
}

/**
 * Onde está o alto da seção em relação ao alto da tela. No navegador, mede o elemento na hora (o
 * conteúdo acima pode mudar de altura); sem ele, usa o topo medido no leiaute menos a rolagem.
 *
 * @param elemento - A seção; `null` ou sem `getBoundingClientRect` fora do navegador.
 * @param topoNoConteudo - Topo da seção dentro do conteúdo que rola.
 * @param rolagem - Posição atual da rolagem.
 */
export function topoDaSecao(elemento: unknown, topoNoConteudo: number, rolagem: number): number {
  const medivel = elemento as { getBoundingClientRect?: () => { top: number } } | null;
  return medivel?.getBoundingClientRect?.().top ?? topoNoConteudo - rolagem;
}
