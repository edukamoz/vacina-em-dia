import pytest

from vacina_nlp.chatbot import COMMAND_OF_HOWTO, HOWTO_OF_COMMAND
from vacina_nlp.classifier import load_intent_examples
from vacina_nlp.entities import (
    date_is_unclear,
    detect_screen,
    extract_dates,
    extract_names,
    extract_relative_day,
)


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("nasceu em 10/02/2026", ["2026-02-10"]),
        ("dia 7-8-2026 ou 01.02.2025", ["2026-08-07", "2025-02-01"]),
        ("em 21 de janeiro de 2000", ["2000-01-21"]),
        ("para 05/11", ["--11-05"]),
        ("15 de março", ["--03-15"]),
        ("em 31/02/2026", []),
        ("sem data nenhuma", []),
        ("de 10/02/2026 até 5/9", ["2026-02-10", "--09-05"]),
    ],
)
def test_ct_nlp_170_datas_com_e_sem_ano_e_descarta_as_que_nao_existem(texto, esperado):
    assert extract_dates(texto) == esperado


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("tomou hoje", "today"),
        ("tomou ONTEM", "yesterday"),
        ("agendar para amanhã", "tomorrow"),
        ("foi anteontem", "day_before_yesterday"),
        ("agendar para semana que vem", None),
    ],
)
def test_ct_nlp_171_dia_relativo(texto, esperado):
    assert extract_relative_day(texto) == esperado


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("adicionar a Maria nascida em 10/02/2026", ["Maria"]),
        ("cadastrar a Ana Clara da Silva", ["Ana Clara da Silva"]),
        ("agendar a BCG da Lívia para amanhã", ["Lívia"]),
        ("adiciona o theo na familia", ["Theo"]),
        ("marcar a vacina como tomada", []),
        ("agendar em Março", []),
    ],
)
def test_ct_nlp_172_nomes_proprios_sem_confundir_com_vacina_ou_mes(texto, esperado):
    assert extract_names(texto) == esperado


@pytest.mark.parametrize(
    ("texto", "tela"),
    [
        ("abrir o painel de gráficos", "painel"),
        ("me leva para os postos de saúde", "postos"),
        ("mostrar o histórico", "historico"),
        ("abrir a tela do pix", "apoiar"),
        ("ir para a aba família", "familia"),
        ("abrir minha conta", "conta"),
        ("abre as novidades de saúde", "novidades"),
        ("abre a tela de doses", "doses"),
        ("ir para lugar nenhum", None),
    ],
)
def test_ct_nlp_173_tela_pedida(texto, tela):
    assert detect_screen(texto) == tela


def test_ct_nlp_174_pares_de_comando_e_explicacao_se_correspondem():
    assert set(COMMAND_OF_HOWTO.values()) == set(HOWTO_OF_COMMAND)
    assert {HOWTO_OF_COMMAND[c] for c in COMMAND_OF_HOWTO.values()} == set(COMMAND_OF_HOWTO)


@pytest.mark.parametrize(
    ("pergunta", "intencao"),
    [
        ("adicionar a Maria nascida em 10/02/2026", "acao_adicionar_pessoa"),
        ("como adiciono uma pessoa", "como_adicionar_pessoa"),
        ("a Lívia tomou a BCG ontem", "acao_registrar_dose"),
        ("como registro que tomei a BCG", "como_registrar_dose"),
        ("agendar a gripe do João para 05/11/2026", "acao_agendar_dose"),
        ("como agendo uma vacina", "como_agendar_dose"),
        ("abrir o painel de gráficos", "acao_abrir_tela"),
        ("onde vejo os gráficos", "como_ver_graficos"),
        ("tenho vacina atrasada", "conta_doses_atrasadas"),
        ("o que significa dose atrasada", "significado_atrasada"),
        ("quem está na minha família", "conta_quem_na_familia"),
        ("quero pizza", "fora_do_escopo"),
    ],
)
def test_ct_nlp_175_comando_ou_explicacao_conforme_a_forma_da_frase(service, pergunta, intencao):
    assert service.chatbot.reply(pergunta).intent == intencao


def test_ct_nlp_176_comando_devolve_as_entidades_e_nao_dados_da_conta(service):
    resposta = service.chatbot.reply("agendar a gripe do João para 05/11/2026")
    assert resposta.entities == {
        "vaccines": ["influenza trivalente"],
        "names": ["João"],
        "dates": ["2026-11-05"],
        "relativeDay": None,
        "dateUnclear": False,
        "screen": None,
    }
    assert resposta.source["name"]
    assert resposta.fallback is False


def test_ct_nlp_177_perguntas_comuns_nao_trazem_entidades(service):
    assert service.chatbot.reply("para que serve a BCG").entities == {}
    assert service.chatbot.reply("bom dia").entities == {}


def test_ct_nlp_178_comando_com_sintoma_vai_para_a_regra_de_seguranca(service):
    resposta = service.chatbot.reply("registrar que a Maria tomou a vacina e teve febre alta")
    assert resposta.safety is True
    assert resposta.intent == "orientacao_medica"


def test_ct_nlp_179_toda_intencao_nova_tem_resposta_curada_com_fonte(service):
    for intencao in service.chatbot._responses["responses"]:
        entrada = service.chatbot._responses["responses"][intencao]
        assert entrada["text"] and entrada["origin"] in {"app", "calendario"}


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("agendar para dez de novembro", ["--11-10"]),
        ("tomou no primeiro de março de 2025", ["2025-03-01"]),
        ("tomou em 1º de março de 2025", ["2025-03-01"]),
        ("nascida em 10 de fevereiro de dois mil e vinte", ["2020-02-10"]),
        ("em vinte e três de maio de dois mil e vinte e cinco", ["2025-05-23"]),
        ("nascido em trinta e um de julho de mil novecentos e noventa e oito", ["1998-07-31"]),
        ("nasceu em 10 do 2 de 2020", ["2020-02-10"]),
        ("nasceu em dez do dois de dois mil e vinte", ["2020-02-10"]),
        ("nascida em 10 02 2020", ["2020-02-10"]),
        ("nascida em 10022020", ["2020-02-10"]),
        ("dia cinco de novembro", ["--11-05"]),
    ],
)
def test_ct_nlp_190_datas_faladas_e_outros_formatos(texto, esperado):
    assert extract_dates(texto) == esperado
    assert date_is_unclear(texto) is False


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("agendar para depois de amanhã", "day_after_tomorrow"),
        ("tomou antes de ontem", "day_before_yesterday"),
    ],
)
def test_ct_nlp_191_dia_relativo_composto(texto, esperado):
    assert extract_relative_day(texto) == esperado
    assert date_is_unclear(texto) is False


@pytest.mark.parametrize(
    "texto",
    [
        "a Maria tomou a BCG dia 5",
        "a Maria tomou a BCG dia cinco",
        "a Maria tomou a BCG em março",
        "a Maria tomou a BCG em marco",
        "a Maria tomou a BCG semana passada",
        "a Maria tomou a BCG mês passado",
        "a Maria tomou a BCG no ano passado",
        "a Maria tomou a BCG há 3 dias",
        "a Maria tomou a BCG faz duas semanas",
        "a Maria tomou a BCG 2 meses atrás",
        "agendar a gripe do João para dia 5 do mês que vem",
        "agendar a gripe da Ana para a próxima segunda",
        "agendar a gripe da Ana para sexta-feira",
        "agendar a gripe da Ana para sábado",
        "agendar a gripe da Ana para semana que vem",
        "agendar a gripe da Ana daqui a 10 dias",
        "agendar a gripe da Ana para 5 de novembro do ano que vem",
        "a Maria tomou a BCG em 10 de março de vinte e cinco",
        "a Maria tomou a BCG em 10/02/20",
        "a Maria tomou a BCG em 31/02/2026",
        "a Maria tomou a BCG em 31 de fevereiro",
        "a Maria tomou a BCG dia 10 do 2",
    ],
)
def test_ct_nlp_192_data_citada_e_nao_entendida_e_sinalizada(texto):
    assert date_is_unclear(texto) is True


@pytest.mark.parametrize(
    "texto",
    [
        "a Maria tomou a BCG",
        "a Maria tomou a BCG hoje",
        "a Maria tomou a segunda dose da hepatite B",
        "marcar na segunda dose da hepatite B",
        "registrar a BCG do Marco",
        "registrar uma dose de reforço da Maria",
        "adicionar a Maria que tem 2 anos",
        "qual a próxima dose",
        "agendar a gripe do João para 05/11/2026",
        "agendar a gripe do João para 5 de novembro",
    ],
)
def test_ct_nlp_193_frase_sem_data_confusa_nao_e_sinalizada(texto):
    assert date_is_unclear(texto) is False


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("adiciona minha filha ana clara nascida em 10/02/2020", ["Ana Clara"]),
        ("adicionar joao pedro da silva nascido em 10/02/2020", ["Joao Pedro da Silva"]),
        ("cadastrar o meu filho davi lucca", ["Davi Lucca"]),
        ("Adicionar Maria eduarda, nascida em 10/02/2020", ["Maria Eduarda"]),
        ("adicionar marco antonio", ["Marco Antonio"]),
        ("adiciona a maria na familia", ["Maria"]),
        ("adicionar ana de 2 anos", ["Ana"]),
        ("adicionar ana dez de fevereiro de 2020", ["Ana"]),
        ("adicionar ana por favor", ["Ana"]),
        ("cadastrar maria como minha filha", ["Maria"]),
        ("adicionar ana e bia", ["Ana"]),
        ("adicionar uma pessoa nova na familia", []),
        ("como adicionar doses fotografando o cartão", []),
        ("adicionar vacina", []),
    ],
)
def test_ct_nlp_210_nome_composto_mesmo_em_minusculas(texto, esperado):
    assert extract_names(texto) == esperado


@pytest.mark.parametrize(
    ("pergunta", "intencao"),
    [
        ("agendar para próxima segunda a gripe da Ana", "acao_agendar_dose"),
        ("Agende a BCG da Maria para semana que vem", "acao_agendar_dose"),
        ("quero agendar a gripe do João para sexta-feira", "acao_agendar_dose"),
        ("qual a próxima vacina da Ana", "conta_proxima_dose"),
    ],
)
def test_ct_nlp_211_pedido_de_agendar_nao_vira_consulta(service, pergunta, intencao):
    assert service.chatbot.reply(pergunta).intent == intencao


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("nascido em 16/09 de 2002", "2002-09-16"),
        ("nascido em 16/09, de 2002", "2002-09-16"),
        ("nascido em 16/9 2002", "2002-09-16"),
        ("nascido em 16/09 de dois mil e dois", "2002-09-16"),
        ("nascido em 16/09 do ano de 2002", "2002-09-16"),
        ("nascido no dia 16 do 9. De 2002.", "2002-09-16"),
        ("nascido em 16 do 9 de 2.002", "2002-09-16"),
        ("nascido em dezesseis do nove de 2.002", "2002-09-16"),
        ("nascido em 16 do nove de dois mil e dois", "2002-09-16"),
        ("nascido em dezesseis do 9 de 2002", "2002-09-16"),
        ("nascido em dezesseis do nove dois mil e dois", "2002-09-16"),
        ("nascido em 16 do 9 de 2 mil e 2", "2002-09-16"),
        ("nascido em 16 do 9 de 2000 e 2", "2002-09-16"),
        ("nascido em 16 de setembro de 2.002", "2002-09-16"),
        ("nascido em 3 do 5 de 1.998", "1998-05-03"),
    ],
)
def test_ct_nlp_194_ano_nao_se_perde_com_numeros_misturados(texto, esperado):
    assert extract_dates(texto) == [esperado]
    assert date_is_unclear(texto) is False


@pytest.mark.parametrize(
    "texto",
    [
        "nascido em 16/09 de 02",
        "nascido em 16/09 de mil",
        "nascido em 16/09/02",
    ],
)
def test_ct_nlp_195_data_sem_ano_com_ano_ilegivel_e_sinalizada(texto):
    assert date_is_unclear(texto) is True


@pytest.mark.parametrize(
    "pedido",
    [
        "excluir o Eduardo",
        "quero excluir a Maria da família",
        "apagar a Ana",
        "pode remover o João",
        "você consegue excluir uma pessoa",
        "editar o nome do Eduardo",
        "quero editar a Maria",
        "mudar a data de nascimento da Ana",
        "corrigir o nome do João",
        "você pode editar uma pessoa",
    ],
)
def test_ct_nlp_212_editar_ou_excluir_pessoa_nao_vira_cadastro_nem_exclusao_da_conta(service, pedido):
    resposta = service.chatbot.reply(pedido)
    assert resposta.intent == "editar_ou_excluir"
    assert "ainda não" in resposta.text
    assert "Abrir a família" in resposta.suggestions


@pytest.mark.parametrize(
    "pedido",
    [
        "excluir minha conta",
        "quero apagar meus dados",
        "apagar tudo",
        "como excluo minha conta",
        "mudar o tema do aplicativo",
        "mudar a data da vacina da Ana",
        "apagar a dose da gripe",
        "alterar minha senha",
        "trocar a minha foto",
    ],
)
def test_ct_nlp_213_pedido_sobre_conta_dose_ou_ajuste_segue_o_caminho_de_antes(service, pedido):
    assert service.chatbot.reply(pedido).intent != "editar_ou_excluir"


@pytest.mark.parametrize(
    "pergunta",
    ["o que você faz", "o que você consegue fazer", "você consegue fazer coisas no site?"],
)
def test_ct_nlp_214_o_assistente_diz_o_que_faz_e_o_que_ainda_nao_faz(service, pergunta):
    resposta = service.chatbot.reply(pergunta)
    assert resposta.intent == "ajuda_o_que_faz"
    for trecho in ("adicionar", "registrar", "agendar", "abrir", "confirmação", "Editar e excluir"):
        assert trecho in resposta.text, trecho


@pytest.mark.parametrize(
    ("sugestao", "intencao"),
    [
        ("Adicionar uma pessoa", "acao_adicionar_pessoa"),
        ("Tenho vacina atrasada?", "conta_doses_atrasadas"),
        ("Abrir o histórico", "acao_abrir_tela"),
        ("Abrir a família", "acao_abrir_tela"),
        ("O que você faz?", "ajuda_o_que_faz"),
    ],
)
def test_ct_nlp_215_os_botoes_de_exemplo_levam_ao_que_prometem(service, sugestao, intencao):
    assert service.chatbot.reply(sugestao).intent == intencao


def test_ct_nlp_216_nenhuma_frase_do_dataset_cai_na_regra_de_editar_ou_excluir(service):
    capturadas = [
        frase
        for frase, _ in load_intent_examples()
        if service.chatbot._asks_to_change_a_person(frase)  # noqa: SLF001
    ]
    assert capturadas == []


def test_ct_nlp_217_a_resposta_de_privacidade_diz_o_que_o_app_guarda_hoje(service):
    resposta = service.chatbot.reply("o app pede cpf")
    assert resposta.intent == "privacidade_dados"
    for trecho in ("e-mail", "senha", "data de nascimento", "doses", "CPF", "excluir", "família"):
        assert trecho in resposta.text, trecho
    # O app tem login desde a ADR-014: o texto antigo dizia o contrário.
    for antigo in ("sem login", "demonstração"):
        assert antigo not in resposta.text, antigo
