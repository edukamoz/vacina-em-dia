import { screen } from '@testing-library/react-native';
import { createFakeFetch, renderScreen } from '../../test-utils';
import { POLITICA_DE_PRIVACIDADE, PRIVACY_CONTACT, TERMOS_DE_USO } from './legal-content';
import { LegalScreen } from './legal-screen';

jest.mock('expo-router', () => ({
  useRouter: () => ({
    push: jest.fn(),
    replace: jest.fn(),
    back: jest.fn(),
    canGoBack: () => true,
  }),
}));

describe('textos legais', () => {
  test.each([
    ['CT-APP-LG01', TERMOS_DE_USO],
    ['CT-APP-LG02', POLITICA_DE_PRIVACIDADE],
  ])('%s: mostra título, versão e todas as seções de "%#"', async (_id, documento) => {
    await renderScreen(<LegalScreen documento={documento} />, createFakeFetch({}).fetchFn);
    expect(screen.getByRole('header', { name: documento.titulo })).toBeOnTheScreen();
    expect(screen.getByText(documento.subtitulo)).toBeOnTheScreen();
    for (const secao of documento.secoes) {
      expect(screen.getByRole('header', { name: secao.titulo })).toBeOnTheScreen();
    }
  });

  test('CT-APP-LG03: a política diz o que não é coletado, com quem divide e como falar com o autor', () => {
    const texto = POLITICA_DE_PRIVACIDADE.secoes.flatMap((s) => s.paragrafos).join(' ');
    expect(texto).toContain('CPF nem Cartão Nacional de Saúde');
    expect(texto).toContain('Brevo');
    expect(texto).toContain('Google Cloud');
    expect(texto).toContain(PRIVACY_CONTACT);
  });

  test('CT-APP-LG06: a política diz onde os dados ficam, para onde vai a voz e não cita a nuvem antiga', () => {
    const texto = POLITICA_DE_PRIVACIDADE.secoes.flatMap((s) => s.paragrafos).join(' ');
    expect(texto).toContain('nos Estados Unidos');
    expect(texto).toContain('fora do Brasil');
    expect(texto).toContain('Google Cloud Speech-to-Text');
    // O envio de e-mails depende de configuração: a política não afirma que está sempre ligado.
    expect(texto).toContain('quando o envio de e-mails estiver ativo');
    expect(texto).not.toMatch(/Azure|Microsoft|Brasil Sul/);
  });

  test('CT-APP-LG05: a política cita os animais de estimação e o compartilhamento com outros responsáveis', () => {
    const politica = POLITICA_DE_PRIVACIDADE.secoes.flatMap((s) => s.paragrafos).join(' ');
    expect(politica).toContain('animal de estimação');
    expect(politica).toContain('vê e pode editar os dados de saúde de todas as pessoas e animais');
    expect(politica).toContain('e-mail parcialmente oculto');
    const termos = TERMOS_DE_USO.secoes.flatMap((s) => s.paragrafos).join(' ');
    expect(termos).toContain('animais de estimação');
    expect(termos).toContain('outro responsável');
  });

  test('CT-APP-LG04: os termos dizem que o app não substitui a caderneta nem o profissional de saúde', () => {
    const texto = TERMOS_DE_USO.secoes.flatMap((s) => s.paragrafos).join(' ');
    expect(texto).toMatch(/não substitui a caderneta de vacinação oficial/);
  });
});
