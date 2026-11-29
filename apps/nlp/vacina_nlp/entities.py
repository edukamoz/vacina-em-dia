"""Extração de entidades por regras: vacinas citadas e faixa da vida (criança, idoso etc.).

São regras escritas à mão e revisáveis: cada apelido popular aponta para o nome oficial da vacina
no calendário. Um teste confere que todo destino existe no calendário.
"""

from __future__ import annotations

import difflib
import re
from dataclasses import dataclass

from .calendar_data import Calendar
from .preprocess import normalize

# Apelido (já normalizado: minúsculas, sem acento) -> nomes oficiais no calendário.
VACCINE_ALIASES: dict[str, tuple[str, ...]] = {
    "bcg": ("BCG",),
    "tuberculose": ("BCG",),
    "penta": ("penta (DTP+Hib+HB)",),
    "pentavalente": ("penta (DTP+Hib+HB)",),
    "hepatite b": ("hepatite B",),
    "hepatite a": ("hepatite A",),
    "hepatite": ("hepatite B", "hepatite A"),
    "polio": ("poliomielite inativada VIP",),
    "poliomielite": ("poliomielite inativada VIP",),
    "paralisia infantil": ("poliomielite inativada VIP",),
    "vip": ("poliomielite inativada VIP",),
    "rotavirus": ("rotavírus humano",),
    "pneumococica": ("pneumocócica 20-valente", "pneumocócica 10-valente"),
    "pneumo": ("pneumocócica 20-valente", "pneumocócica 10-valente"),
    "meningococica": ("meningocócica C", "meningocócica ACWY"),
    "meningite": ("meningocócica C", "meningocócica ACWY"),
    "gripe": ("influenza trivalente",),
    "influenza": ("influenza trivalente",),
    "covid": ("covid-19",),
    "covid 19": ("covid-19",),
    "coronavirus": ("covid-19",),
    "febre amarela": ("febre amarela",),
    "triplice viral": ("tríplice viral SCR",),
    "scr": ("tríplice viral SCR",),
    "sarampo": ("tríplice viral SCR",),
    "caxumba": ("tríplice viral SCR",),
    "rubeola": ("tríplice viral SCR",),
    "dtp": ("DTP",),
    "dt": ("dT",),
    "dtpa": ("dTpa",),
    "difteria": ("DTP", "dT", "dTpa"),
    "tetano": ("DTP", "dT", "dTpa"),
    "coqueluche": ("DTP", "dTpa"),
    "varicela": ("varicela",),
    "catapora": ("varicela",),
    "hpv": ("HPV4",),
    "papilomavirus": ("HPV4",),
    "dengue": ("DNG4",),
    "dng4": ("DNG4",),
    "vsr": ("vírus sincicial respiratório (VVSR)",),
    "vvsr": ("vírus sincicial respiratório (VVSR)",),
    "sincicial": ("vírus sincicial respiratório (VVSR)",),
    "bronquiolite": ("vírus sincicial respiratório (VVSR)",),
}

# Palavra (normalizada) -> faixa do calendário.
GROUP_KEYWORDS: dict[str, str] = {
    "crianca": "CHILD",
    "criancas": "CHILD",
    "bebe": "CHILD",
    "bebes": "CHILD",
    "recem nascido": "CHILD",
    "infantil": "CHILD",
    "adolescente": "ADOLESCENT_YOUTH",
    "adolescentes": "ADOLESCENT_YOUTH",
    "jovem": "ADOLESCENT_YOUTH",
    "jovens": "ADOLESCENT_YOUTH",
    "adulto": "ADULT",
    "adultos": "ADULT",
    "idoso": "ELDERLY",
    "idosos": "ELDERLY",
    "idosa": "ELDERLY",
    "terceira idade": "ELDERLY",
    "gestante": "PREGNANT",
    "gestantes": "PREGNANT",
    "gravida": "PREGNANT",
    "gravidez": "PREGNANT",
    "gestacao": "PREGNANT",
}

_ANOS = re.compile(r"(?<!\d)(\d{1,3})\s*anos?\b")
_MESES = re.compile(r"(?<!\d)(\d{1,3})\s*mes(?:es)?\b")


def _boundary(phrase: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![a-z0-9]){re.escape(phrase)}(?![a-z0-9])")


# Marcas criadas por _SPOKEN_FORMS quando a frase diz o tipo exato. Ficam fora de VACCINE_ALIASES
# porque a busca usa aquela lista como texto de cada vacina.
_TYPED_ALIASES: dict[str, tuple[str, ...]] = {
    "pneumococica10v": ("pneumocócica 10-valente",),
    "pneumococica20v": ("pneumocócica 20-valente",),
    "meningococicac": ("meningocócica C",),
    "meningococicaacwy": ("meningocócica ACWY",),
    "acwy": ("meningocócica ACWY",),
    "outrotipo": (),  # tipo que não está no calendário: não vira outra vacina
}
_ALL_ALIASES = {**VACCINE_ALIASES, **_TYPED_ALIASES}
_ALIAS_PATTERNS = [
    (alias, _boundary(alias)) for alias in sorted(_ALL_ALIASES, key=len, reverse=True)
]

# O número depois de "pneumo" só é o tipo se não for o começo de uma data ou de uma idade.
_NOT_A_DATE = (
    r"(?!\s(?:(?:de|do)\s)?(?:\d|janeiro|fevereiro|marco|abril|maio|junho|julho|agosto"
    r"|setembro|outubro|novembro|dezembro)|\s(?:anos?|mes|meses)\b|\se\s)"
)
_PNEUMO = r"\bpneumo(?:cocica)?\s"
_MENINGO = r"\b(?:meningo|meningococica|meningite)\s"
# Como a fala pode escrever uma vacina (siglas soletradas, palavra partida) -> forma conhecida.
_SPOKEN_FORMS: tuple[tuple[re.Pattern[str], str], ...] = tuple(
    (re.compile(pattern), replacement)
    for pattern, replacement in (
        (r"\ba ?c ?w ?y\b|\ba ce dablio (?:ipsilon|y)\b", "acwy"),
        (rf"{_MENINGO}acwy\b", "meningococicaacwy"),
        (rf"{_MENINGO}(?:c|ce)\b", "meningococicac"),
        (rf"{_MENINGO}b\b|\bhepatite c\b", "outrotipo"),
        (rf"{_PNEUMO}(?:10|dez)(?:\svalente\b|\b{_NOT_A_DATE})", "pneumococica10v"),
        (rf"{_PNEUMO}(?:20|vinte)(?:\svalente\b|\b{_NOT_A_DATE})", "pneumococica20v"),
        (rf"{_PNEUMO}(?:13|15|23|treze|quinze)(?:\svalente\b|\b{_NOT_A_DATE})", "outrotipo"),
        (r"\bhepatite be\b", "hepatite b"),
        (r"\b(?:be ?ce ?ge|b ?c ?g)\b", "bcg"),
        (r"\b(?:h ?p ?v|aga pe ve)\b", "hpv"),
        # "DTP a Maria tomou" é DTP: o "a" só faz parte da sigla no fim ou antes de uma data.
        (
            r"\b(?:d ?t ?p ?a|de te pe a)(?=$|\s(?:hoje|ontem|amanha|em|dia|da|do|para)\b)",
            "dtpa",
        ),
        (r"\b(?:d ?t ?p|de te pe)\b", "dtp"),
        # "de te" solto é fala comum ("gostaria de te contar"): só vale depois de "a", "da" etc.
        (r"\bd t\b|(?<=\ba )de te\b|(?<=\bda )de te\b|(?<=\bvacina )de te\b", "dt"),
        (r"\b(?:v ?s ?r|ve esse erre)\b", "vsr"),
        (r"\b(?:s ?c ?r|esse ce erre)\b", "scr"),
        (r"\brota virus\b", "rotavirus"),
        (r"\bpenta valente\b", "pentavalente"),
        (r"\bcovide\b", "covid"),
    )
)
# Só nomes longos aceitam um pequeno erro de escrita: em palavra curta, uma letra muda o sentido.
_MIN_TYPO_LENGTH = 7
_TYPO_CUTOFF = 0.85
_TYPO_TARGETS = tuple(a for a in VACCINE_ALIASES if " " not in a and len(a) >= _MIN_TYPO_LENGTH)
# Palavras certas, de outro assunto, quase iguais a um apelido: "influenzae" é uma bactéria.
_NOT_TYPOS = frozenset({"influencia", "influenzae"})


def _closest_alias(word: str) -> str | None:
    """O apelido que a palavra provavelmente quis dizer. Exige a mesma primeira letra: sem isso,
    "inicial" viraria "sincicial"."""
    if len(word) < _MIN_TYPO_LENGTH - 1 or word in _ALL_ALIASES or word in _NOT_TYPOS:
        return None
    targets = [a for a in _TYPO_TARGETS if a[0] == word[0]]
    close = difflib.get_close_matches(word, targets, n=1, cutoff=_TYPO_CUTOFF)
    return close[0] if close else None


def _as_written_in_calendar(normalized: str) -> str:
    """Reescreve formas faladas e pequenos erros para os apelidos conhecidos."""
    for pattern, replacement in _SPOKEN_FORMS:
        normalized = pattern.sub(replacement, normalized)
    return " ".join(_closest_alias(word) or word for word in normalized.split(" "))


_GROUP_PATTERNS = [
    (word, _boundary(word)) for word in sorted(GROUP_KEYWORDS, key=len, reverse=True)
]


def extract_vaccines(text: str, calendar: Calendar) -> list[str]:
    """Nomes oficiais das vacinas citadas no texto, sem repetição e na ordem em que aparecem.

    Os apelidos mais longos valem primeiro e o trecho encontrado é "consumido": ao dizer
    "hepatite B", não entra também o apelido genérico "hepatite". Antes da procura, siglas
    soletradas ("bê cê gê"), pequenos erros em nomes longos ("menigite") e o tipo dito ("pneumo
    10", "meningocócica ACWY") são levados à forma conhecida.
    """
    restante = _as_written_in_calendar(normalize(text))
    achadas: list[tuple[int, str]] = []
    for alias, pattern in _ALIAS_PATTERNS:
        for match in pattern.finditer(restante):
            for name in _ALL_ALIASES[alias]:
                achadas.append((match.start(), name))
            restante = restante[: match.start()] + " " * (match.end() - match.start()) + restante[match.end() :]
    oficiais = set(calendar.vaccine_names())
    ordenadas = [name for _, name in sorted(achadas, key=lambda item: item[0]) if name in oficiais]
    return list(dict.fromkeys(ordenadas))


@dataclass(frozen=True)
class GroupMention:
    """Faixa da vida citada, com a idade em meses quando a pessoa a informou."""

    group: str
    age_months: int | None = None


def detect_group(text: str) -> GroupMention | None:
    """Descobre a faixa do calendário citada: por palavra ("idoso") ou por idade ("30 anos").

    A idade segue os limites oficiais: criança até 9 anos, adolescente e jovem até 24, adulto
    até 59 e idoso a partir de 60.
    """
    normalizado = normalize(text)
    anos = _ANOS.search(normalizado)
    meses = _MESES.search(normalizado)
    idade_meses: int | None = None
    if anos:
        idade_meses = int(anos.group(1)) * 12
    elif meses:
        idade_meses = int(meses.group(1))
    if idade_meses is not None:
        if idade_meses < 120:
            return GroupMention("CHILD", idade_meses)
        if idade_meses < 300:
            return GroupMention("ADOLESCENT_YOUTH", idade_meses)
        if idade_meses < 720:
            return GroupMention("ADULT", idade_meses)
        return GroupMention("ELDERLY", idade_meses)
    for word, pattern in _GROUP_PATTERNS:
        if pattern.search(normalizado):
            return GroupMention(GROUP_KEYWORDS[word])
    return None


# ---------------------------------------------------------------------------------------------
# Entidades dos comandos do assistente (B61): datas, dia relativo, nomes e tela. Tudo por regras
# transparentes; o assistente só repassa isto ao app, que confirma com a pessoa antes de agir.
# ---------------------------------------------------------------------------------------------

import datetime as _dt  # noqa: E402
import unicodedata as _ud  # noqa: E402


def _fold(text: str) -> str:
    """Minúsculas e sem acento, mas **mantendo** a pontuação (as datas dependem de "/")."""
    sem_acento = "".join(c for c in _ud.normalize("NFKD", text) if not _ud.combining(c))
    return sem_acento.lower()


_MONTHS = {
    "janeiro": 1, "fevereiro": 2, "marco": 3, "abril": 4, "maio": 5, "junho": 6, "julho": 7,
    "agosto": 8, "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12,
    "mesmarco": 3,  # "março" com cedilha, marcado em _parse_dates
}
_MONTH_WORD = "|".join(_MONTHS)

# Números por extenso, como podem vir da fala. Só são trocados por algarismos onde a frase tem forma
# de data ("dez de novembro", "dois mil e vinte"): "uma dose" e "segunda dose" ficam como estão.
_UNITS = {
    "um": 1, "dois": 2, "duas": 2, "tres": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7,
    "oito": 8, "nove": 9,
}
_TEENS = {
    "dez": 10, "onze": 11, "doze": 12, "treze": 13, "catorze": 14, "quatorze": 14, "quinze": 15,
    "dezesseis": 16, "dezasseis": 16, "dezessete": 17, "dezoito": 18, "dezenove": 19,
}
_TENS = {
    "vinte": 20, "trinta": 30, "quarenta": 40, "cinquenta": 50, "sessenta": 60, "setenta": 70,
    "oitenta": 80, "noventa": 90,
}
_NUMBER_VALUES = {**_UNITS, **_TEENS, **_TENS, "primeiro": 1}
_NUMBER = (
    rf"(?:(?:{'|'.join(_TENS)})(?: e (?:{'|'.join(_UNITS)}))?"
    rf"|{'|'.join(_TEENS)}|{'|'.join(_UNITS)})"
)
_DAY_WORD = rf"(?:primeiro|{_NUMBER})"
# Entre o mês e o ano, a transcrição mistura separadores: "16/09 de 2002", "16 do 9. De 2002",
# "16/9 2002", "16/09 do ano de 2002".
_BEFORE_YEAR = r"(?:\s*[,.]?\s+(?:(?:d[eo]|no)\s+)?(?:ano\s+(?:de\s+)?)?|[/.-])"
# "2.002" e "1.998": o reconhecimento às vezes escreve o ano com ponto de milhar.
_DOTTED_YEAR = re.compile(r"(?<![\d/.])([12])\.(9\d\d|0\d\d)(?!\.?\d)")
# O ano também chega pela metade em algarismos: "2 mil e 2" e "2000 e 2".
_YEAR_WORDS = re.compile(
    rf"\b(dois mil|2 mil|2000(?= e )|mil novecentos)(?:(?: e)? ({_NUMBER}|\d{{1,2}}))?\b"
)
_DAY_BEFORE_MONTH = re.compile(rf"\b({_DAY_WORD})(?= de (?:{_MONTH_WORD})\b)")
_DAY_AFTER_DIA = re.compile(rf"(?<=\bdia )({_DAY_WORD})\b")
_DAY_AND_MONTH_NUMBER = re.compile(
    rf"\b({_DAY_WORD}|\d{{1,2}}) (d[eo]) ({_NUMBER}|\d{{1,2}})(?={_BEFORE_YEAR}(?:19|20)\d{{2}})"
)


def _to_number(words: str) -> int:
    if words.isdigit():
        return int(words)
    return sum(_NUMBER_VALUES[word] for word in words.split(" ") if word != "e")


def _year(match: re.Match[str]) -> str:
    century = 1900 if match[1] == "mil novecentos" else 2000
    return str(century + (_to_number(match[2]) if match[2] else 0))


def _spoken_numbers_to_digits(text: str) -> str:
    """Troca por algarismos os números por extenso que fazem parte de uma data."""
    text = re.sub(r"\b1o\b", "1", text)  # "1º" vira "1o" na decomposição dos acentos
    text = _DOTTED_YEAR.sub(r"\1\2", text)
    text = _YEAR_WORDS.sub(_year, text)
    text = _DAY_BEFORE_MONTH.sub(lambda m: str(_to_number(m[1])), text)
    text = _DAY_AND_MONTH_NUMBER.sub(lambda m: f"{_to_number(m[1])} {m[2]} {_to_number(m[3])}", text)
    return _DAY_AFTER_DIA.sub(lambda m: str(_to_number(m[1])), text)


# Datas completas em algarismos: "10/02/2026", "10 02 2026", "10 do 2 de 2026" e "10022026".
_FULL_DATES = (
    re.compile(r"(?<![\d/])(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})(?![\d/])"),
    re.compile(r"(?<![\d/.-])(\d{1,2}) (\d{1,2}) ((?:19|20)\d{2})(?!\d)"),
    re.compile(r"(?<![\d/.-])(\d{1,2}) d[eo] (\d{1,2}) d[eo] (\d{4})(?!\d)"),
    re.compile(r"(?<![\d/.-])(\d{2})(\d{2})((?:19|20)\d{2})(?![\d/])"),
    re.compile(
        r"(?<![\d/.-])(\d{1,2})(?:[/.-]| d[eo] )(\d{1,2})"
        + _BEFORE_YEAR
        + r"((?:19|20)\d{2})(?![\d/])"
    ),
)
_DATE_WORDS = re.compile(
    rf"(?<!\d)(\d{{1,2}})\s+de\s+({_MONTH_WORD})(?:\s+(?:d[eo]\s+)?((?:19|20)\d{{2}}))?(?![\w])"
)
_DATE_NO_YEAR = re.compile(r"(?<![\d/.-])(\d{1,2})/(\d{1,2})(?![\d/])")
# Depois de "5 de novembro", sinais de que havia um ano que não foi lido.
_UNREAD_YEAR = re.compile(r"\s+d[eo]\s+(?:\d|ano\b|mil\b|vinte\b)")

_PERIOD = r"(?:dias?|semanas?|mes(?:es)?|anos?)"
_AMOUNT = rf"(?:\d+|{_NUMBER}|uma|alguns|algumas|poucos|poucas)"
_WEEKDAY = r"(?:segunda|terca|quarta|quinta|sexta)"
# Expressões de tempo que citam uma data, mas que o assistente não sabe transformar num dia certo.
_VAGUE_DATE = re.compile(
    r"\b(?:"
    r"dia\s+\d+"
    r"|(?:semana|mes|ano)\s+(?:passad[oa]|retrasad[oa]|que\s+vem|seguinte)"
    r"|(?:proxim[ao]|ultim[ao]|nest[ae]|ness[ae])\s+(?:semana|mes|ano)"
    r"|fim\s+de\s+semana"
    rf"|(?:ha|faz)\s+{_AMOUNT}\s+{_PERIOD}"
    rf"|{_PERIOD}\s+atras"
    rf"|(?:daqui|dentro)\b.{{0,15}}?\b{_PERIOD}"
    rf"|em\s+{_AMOUNT}\s+{_PERIOD}"
    rf"|{_WEEKDAY}[\s-]feira|sabado|domingo"
    rf"|(?:na|nessa|nesta|essa|esta|proxima|ultima)\s+{_WEEKDAY}(?!\s+(?:dose|vez))"
    # Mês sem o dia. "Marco" sem cedilha também é nome de pessoa: só conta depois de "em" ou "de".
    r"|janeiro|fevereiro|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
    r"|(?:em|de)\s+marco|mesmarco"
    r")\b"
    r"|\d+\s*/\s*\d+|\d{1,2}\s+do\s+\d{1,2}\b"
)

# A ordem importa: "depois de amanhã" antes de "amanhã", "antes de ontem" antes de "ontem".
_RELATIVE = (
    ("depois de amanha", "day_after_tomorrow"),
    ("antes de ontem", "day_before_yesterday"),
    ("anteontem", "day_before_yesterday"),
    ("ontem", "yesterday"),
    ("hoje", "today"),
    ("amanha", "tomorrow"),
)


def _valid(year: int, month: int, day: int) -> bool:
    try:
        _dt.date(year, month, day)
    except ValueError:
        return False
    return True


def _blank(text: str, start: int, end: int) -> str:
    return text[:start] + " " * (end - start) + text[end:]


def _parse_dates(text: str) -> tuple[list[str], bool]:
    """Datas entendidas e se sobrou alguma citação de data que não foi entendida."""
    # "março" com cedilha é sempre o mês; a marca o separa do nome "Marco" depois de tirar o acento.
    marked = _ud.normalize("NFC", text).lower().replace("março", "mesmarco")
    rest = _spoken_numbers_to_digits(_fold(marked))
    found: list[tuple[int, str]] = []
    unclear = False

    for pattern in _FULL_DATES:
        for match in pattern.finditer(rest):
            day, month, year = (int(g) for g in match.groups())
            if _valid(year, month, day):
                found.append((match.start(), f"{year:04d}-{month:02d}-{day:02d}"))
            else:
                unclear = True
            rest = _blank(rest, match.start(), match.end())

    for match in _DATE_WORDS.finditer(rest):
        day, month = int(match.group(1)), _MONTHS[match.group(2)]
        year = int(match.group(3)) if match.group(3) else None
        if year is None and _UNREAD_YEAR.match(rest, match.end()):
            unclear = True
        if year is not None and _valid(year, month, day):
            found.append((match.start(), f"{year:04d}-{month:02d}-{day:02d}"))
        elif year is None and _valid(2000, month, day):
            found.append((match.start(), f"--{month:02d}-{day:02d}"))
        else:
            unclear = True
        rest = _blank(rest, match.start(), match.end())

    for match in _DATE_NO_YEAR.finditer(rest):
        day, month = int(match.group(1)), int(match.group(2))
        if _UNREAD_YEAR.match(rest, match.end()):
            unclear = True
        if _valid(2000, month, day):
            found.append((match.start(), f"--{month:02d}-{day:02d}"))
        else:
            unclear = True
        rest = _blank(rest, match.start(), match.end())

    unclear = unclear or _VAGUE_DATE.search(rest) is not None
    return [date for _, date in sorted(found)], unclear


def extract_dates(text: str) -> list[str]:
    """Datas citadas no texto, na ordem em que aparecem.

    Com ano, vêm em ``AAAA-MM-DD`` ("10/02/2026", "10 de fevereiro de 2026" ou, como na fala, "dez
    de fevereiro de dois mil e vinte e seis"). Sem ano ("20/10" ou "3 de março"), vêm em ``--MM-DD``
    (ISO 8601 truncado) e o app completa o ano. Datas que não existem (31/02) são descartadas.
    """
    return _parse_dates(text)[0]


def date_is_unclear(text: str) -> bool:
    """Verdadeiro quando a frase cita uma data que não foi entendida por inteiro: "dia 5", "em
    março", "semana passada", ano pela metade ou data que não existe. O app então pergunta a data em
    vez de supor que é hoje.
    """
    return _parse_dates(text)[1]


def extract_relative_day(text: str) -> str | None:
    """Dia relativo citado: ``today``, ``yesterday``, ``tomorrow``, ``day_before_yesterday`` ou
    ``day_after_tomorrow``."""
    normalizado = _fold(text)
    for word, key in _RELATIVE:
        if _boundary(word).search(normalizado):
            return key
    return None


# Palavras com inicial maiúscula que não são nome de pessoa.
_NOT_NAMES = frozenset(
    {
        *(m.capitalize() for m in _MONTHS),
        "Marco", "Março", "Hoje", "Ontem", "Amanhã", "Vacina", "Dose", "Eu", "Meu", "Minha", "Nasceu",
        "Nascido", "Nascida", "Dia", "Quero", "Preciso", "Pode", "Registrar", "Marcar", "Agendar",
        "Adicionar", "Cadastrar", "Incluir", "Criar", "Anotar", "Marca", "Agenda", "Adiciona",
        "Cadastra", "Inclui", "Registra", "Anota", "Cria", "Confirma", "Lança", "Tomei", "Aplicada",
        "Dar", "Coloca", "Cadastre", "Adicione", "Inclua", "Agende", "Registre", "Abrir", "Abre",
        "Ir", "Mostrar", "Mostra", "Levar", "Vai", "Me", "O", "A", "Os", "As", "Um", "Uma",
        "Covid", "Gripe", "Dengue", "Hpv", "Bcg", "Pix",
    }
)
_PERSON_WORD = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõçà]+"
_PERSON = re.compile(rf"\b({_PERSON_WORD}(?:\s+(?:(?:da|de|do|dos|das)\s+)?{_PERSON_WORD}){{0,2}})\b")
_AFTER_VERB = re.compile(
    r"\b(?:adicionar|adiciona|adicione|cadastrar|cadastra|cadastre|incluir|inclui|inclua|criar|cria)"
    r"\s+(?:(?:a|o|uma|um|minha|meu)\s+)*(?:(?:pessoa|membro|familiar|filha|filho|mae|pai|esposa|marido|"
    r"vovo|vovó|avo|avô|neta|neto|sobrinha|sobrinho|bebe|bebê|irma|irmao)\s+)?(?:chamad[oa]\s+)?"
    r"([a-zà-ú]{2,})",
    re.IGNORECASE,
)
_FILLER = frozenset({"na", "no", "nova", "novo", "uma", "um", "de", "da", "do", "mais", "outra", "outro", "ai", "aqui", "dose", "doses", "vacina", "vacinas"})
_NEXT_WORD = re.compile(r" +([a-zà-ÿ]+)", re.IGNORECASE)
_NAME_CONNECTORS = frozenset({"da", "de", "do", "dos", "das"})
MAX_NAME_WORDS = 3
# Palavras (sem acento) que encerram um nome ditado em minúsculas. Meses ficam fora de propósito:
# "Marco" e "Julio" são nomes; a data falada começa por um número, que já encerra o nome.
_END_OF_NAME = frozenset(
    {
        *_UNITS, *_TEENS, *_TENS, *_FILLER, "primeiro", "nascido", "nascida", "nasceu", "nascimento",
        "que", "tem", "com", "em", "para", "pra", "pro", "dia", "data", "hoje", "ontem", "anteontem",
        "amanha", "e", "o", "a", "os", "as", "minha", "meu", "familia", "filha", "filho", "como",
        "aniversario", "idade", "ano", "anos", "mes", "meses", "por", "favor", "la", "agora",
        "tambem", "ele", "ela",
    }
)


def _name_after_verb(text: str) -> str | None:
    """O nome ditado depois de "adicionar" ou "cadastrar", inclusive composto e em minúsculas."""
    found = _AFTER_VERB.search(text)
    if not found or normalize(found.group(1)) in _FILLER | VACCINE_ALIASES.keys():
        return None
    words = [found.group(1)]
    connector: list[str] = []
    position, count = found.end(), 1
    while count < MAX_NAME_WORDS and (match := _NEXT_WORD.match(text, position)):
        word, key, position = match.group(1), normalize(match.group(1)), match.end()
        if key in _NAME_CONNECTORS and not connector:
            connector = [word.lower()]  # só entra no nome se vier outra palavra de nome depois
            continue
        if key in _END_OF_NAME or key in _NAME_CONNECTORS or key in VACCINE_ALIASES:
            break
        words += [*connector, word]
        connector, count = [], count + 1
    return " ".join(w if w in _NAME_CONNECTORS else w[0].upper() + w[1:] for w in words)


def extract_names(text: str) -> list[str]:
    """Nomes próprios (com inicial maiúscula) citados no texto, fora a primeira palavra da frase e
    palavras que não são nome (meses, vacinas, verbos). Depois de "adicionar", "cadastrar" etc., lê
    também o nome ditado em minúsculas e completa o composto ("Maria eduarda"). É só um palpite: o
    app mostra o nome e a pessoa confirma ou corrige antes de qualquer coisa ser salva.
    """
    palavras = text.strip().split(maxsplit=1)
    resto = palavras[1] if len(palavras) == 2 else ""
    nomes = []
    for match in _PERSON.finditer(resto):
        candidato = match.group(1)
        if candidato.split()[0] in _NOT_NAMES or normalize(candidato) in VACCINE_ALIASES:
            continue
        nomes.append(candidato)
    ditado = _name_after_verb(text)
    if ditado:
        if not nomes:
            nomes.append(ditado)
        elif normalize(ditado).startswith(normalize(nomes[0]) + " "):
            nomes[0] = ditado
    return list(dict.fromkeys(nomes))[:3]


# Telas que o assistente sabe abrir (palavras normalizadas, da mais específica para a mais geral).
_SCREENS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("painel", ("painel", "grafico", "graficos", "estatistica", "estatisticas")),
    ("postos", ("posto", "postos", "mapa", "unidade de saude", "unidades de saude", "ubs")),
    ("historico", ("historico",)),
    ("apoiar", ("pix", "apoiar", "apoio", "doar", "doacao")),
    ("familia", ("familia", "pessoas", "membros")),
    ("conta", ("conta", "perfil", "configuracao", "configuracoes", "preferencias")),
    ("novidades", ("novidade", "novidades", "noticia", "noticias")),
    ("doses", ("dose", "doses", "inicio", "carteira", "vacinas", "calendario")),
)


def detect_screen(text: str) -> str | None:
    """Tela pedida por um comando como "abrir o painel": ``painel``, ``postos``, ``historico``,
    ``apoiar``, ``familia``, ``conta``, ``novidades`` ou ``doses``; ``None`` se nenhuma."""
    normalizado = normalize(text)
    for screen, words in _SCREENS:
        if any(_boundary(word).search(normalizado) for word in words):
            return screen
    return None
