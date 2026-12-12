"""Dados dos gráficos (spec 010; FR-072 a FR-075; research R9): sem HTML, com os números de CSS e
SVG já como `str` com ponto, porque o `pt-br` escreveria `33,3` e quebraria `width` e `points`.
A tabela é a fonte de verdade; o gráfico só reapresenta os mesmos números.

[US-31][US-47][US-32][US-33][RBN-REL-01.1][RBN-REL-01.2][RBN-REL-02.1][RBN-REL-02.3]
[RBN-REL-02.4]
"""

from dataclasses import replace

from .estrutura import Grafico

LARGURA_SVG = 640
ALTURA_SVG = 240
MARGEM_SVG = 36


def com_titulo(grafico, titulo):
    """O mesmo gráfico com título acima, ou None quando não há gráfico. [UX-03]"""
    return replace(grafico, titulo=titulo) if grafico else None


def _numero(valor):
    """Número com ponto, para CSS e SVG. [research R9]"""
    return f"{valor:.2f}"


def barras(itens, cor="azul"):
    """Barras horizontais, da maior para a menor, com o valor escrito. `itens`: (rótulo, valor).
    [FR-072][FR-074]
    """
    ordenados = sorted(itens, key=lambda item: (-item[1], item[0]))
    maior = max((valor for _, valor in ordenados), default=0) or 1
    dados = [
        {"rotulo": rotulo, "valor": valor, "largura": _numero(valor * 100 / maior), "cor": cor}
        for rotulo, valor in ordenados
    ]
    resumo = "; ".join(f"{rotulo}: {valor}" for rotulo, valor in ordenados)
    return Grafico("barras", dados, resumo)


def empilhado(linhas, legenda):
    """Barra 100% empilhada. `linhas`: (rótulo, valores na ordem da `legenda`); `legenda`:
    (rótulo, cor). Sem total, a linha fica sem barra. [FR-072][FR-075]
    """
    dados = []
    resumos = []
    for rotulo, valores in linhas:
        total = sum(valores)
        partes = []
        descricao = []
        for (nome, cor), valor in zip(legenda, valores):
            percentual = valor * 100 / total if total else 0
            partes.append(
                {"rotulo": nome, "valor": valor, "largura": _numero(percentual), "cor": cor}
            )
            descricao.append(f"{percentual:.0f}% {nome}")
        dados.append({"rotulo": rotulo, "total": total, "partes": partes if total else []})
        resumos.append(f"{rotulo}: {', '.join(descricao)}" if total else f"{rotulo}: sem alunos")
    conteudo = {"linhas": dados, "legenda": [{"rotulo": n, "cor": c} for n, c in legenda]}
    return Grafico("empilhado", conteudo, "; ".join(resumos))


def linhas(rotulos, series):
    """Linhas por período em SVG, com o valor escrito em cada ponto. `series`: dicionários com
    rotulo, valores, cor e tracejada. [FR-072][FR-074]
    """
    maior = max((valor for serie in series for valor in serie["valores"]), default=0) or 1
    util_x = LARGURA_SVG - 2 * MARGEM_SVG
    util_y = ALTURA_SVG - 2 * MARGEM_SVG
    passo = util_x / (len(rotulos) - 1) if len(rotulos) > 1 else 0

    def x(indice):
        return MARGEM_SVG + indice * passo if len(rotulos) > 1 else LARGURA_SVG / 2

    def y(valor):
        return ALTURA_SVG - MARGEM_SVG - valor * util_y / maior

    prontas = []
    for serie in series:
        pontos = [
            {"x": _numero(x(indice)), "y": _numero(y(valor)), "valor": valor}
            for indice, valor in enumerate(serie["valores"])
        ]
        prontas.append(
            {
                "rotulo": serie["rotulo"],
                "cor": serie["cor"],
                "tracejada": serie.get("tracejada", False),
                "pontos": pontos,
                "caminho": " ".join(f"{ponto['x']},{ponto['y']}" for ponto in pontos),
            }
        )
    eixo = [
        {"rotulo": rotulo, "x": _numero(x(indice)), "y": _numero(ALTURA_SVG - MARGEM_SVG / 3)}
        for indice, rotulo in enumerate(rotulos)
    ]
    conteudo = {
        "series": prontas,
        "eixo": eixo,
        "caixa": f"0 0 {LARGURA_SVG} {ALTURA_SVG}",
    }
    resumo = "; ".join(
        f"{serie['rotulo']}: " + ", ".join(str(valor) for valor in serie["valores"])
        for serie in series
    )
    return Grafico("linhas", conteudo, resumo)


# ---------------------------------------------------------------------------------------------
# Hotfix v1.0.1 (UX-03): pizza, colunas e barras agrupadas, em SVG puro. Sem biblioteca; o valor
# vem sempre escrito, para a cor não ser a única pista, e cada série tem escala própria.
# ---------------------------------------------------------------------------------------------

COR_HEX = {
    "azul": "#1967d2",
    "verde": "#137333",
    "vermelho": "#c5221f",
    "teal": "#129eaf",
    "roxo": "#9334e6",
    "cinza": "#595d62",
    "amarelo": "#b06000",
}


def _percentual(valor, total):
    """Percentual com uma casa e vírgula, para o texto da legenda. [UX-03]"""
    return f"{valor * 100 / total:.1f}".replace(".", ",") if total else "0,0"


def pizza(itens):
    """Pizza de partes de um todo. `itens`: (rótulo, valor, cor); só valores positivos viram fatia,
    mas todos entram na legenda. Sem total, devolve None. [UX-03]
    """
    total = sum(valor for _, valor, _ in itens)
    if not total:
        return None
    acumulado = 0.0
    fatias = []
    legenda = []
    for rotulo, valor, cor in itens:
        parte = valor * 100 / total
        legenda.append(
            {"rotulo": rotulo, "valor": valor, "percentual": _percentual(valor, total), "cor": cor}
        )
        if valor:
            fatias.append(
                {
                    "cor": COR_HEX[cor],
                    "tamanho": _numero(parte),
                    "resto": _numero(100 - parte),
                    "inicio": _numero(25 - acumulado),
                }
            )
        acumulado += parte
    resumo = "; ".join(
        f"{item['rotulo']}: {item['valor']} ({item['percentual']}%)" for item in legenda
    )
    return Grafico("pizza", {"fatias": fatias, "legenda": legenda, "total": total}, resumo)


def colunas(rotulos, valores, cor="azul"):
    """Colunas verticais de uma série, escala própria de 0 ao maior valor, valor acima da coluna.
    [UX-03]
    """
    if not rotulos:
        return None
    largura, altura, base, topo = 320, 190, 160, 24
    maior = max(valores) or 1
    passo = (largura - 20) / len(rotulos)
    largura_coluna = min(48.0, passo * 0.6)
    barras = []
    for indice, (rotulo, valor) in enumerate(zip(rotulos, valores)):
        centro = 10 + passo * (indice + 0.5)
        altura_barra = (base - topo) * valor / maior
        barras.append(
            {
                "rotulo": rotulo,
                "valor": valor,
                "x": _numero(centro - largura_coluna / 2),
                "y": _numero(base - altura_barra),
                "largura": _numero(largura_coluna),
                "altura": _numero(altura_barra),
                "centro": _numero(centro),
                "y_valor": _numero(base - altura_barra - 6),
                "y_rotulo": _numero(base + 16),
            }
        )
    resumo = "; ".join(f"{rotulo}: {valor}" for rotulo, valor in zip(rotulos, valores))
    conteudo = {
        "caixa": f"0 0 {largura} {altura}",
        "largura": int(largura),
        "barras": barras,
        "cor": COR_HEX[cor],
    }
    return Grafico("colunas", conteudo, resumo)


def _linhas_do_rotulo(rotulo):
    """Rótulo em até duas linhas (primeiro nome e sobrenome final) quando é longo, para os nomes
    de categorias vizinhas não se encostarem. O texto completo segue no resumo. [UX-03]
    """
    palavras = str(rotulo).split()
    if len(rotulo) <= 14 or len(palavras) < 2:
        return [str(rotulo)]
    return [palavras[0], palavras[-1]]


def agrupado(rotulos, series):
    """Barras lado a lado por categoria (deslocamento fixo, sem rótulos sobrepostos), escala própria
    de 0 ao maior valor. `series`: dicionários com rotulo, valores e cor. [UX-03]
    """
    if not rotulos or not series:
        return None
    largura_bar, folga, base, topo = 24, 4, 160, 24
    maior = max((valor for serie in series for valor in serie["valores"]), default=0) or 1
    largura_grupo = len(series) * largura_bar + (len(series) - 1) * folga
    passo = max(largura_grupo + 28, 84)
    largura_total = max(320, 20 + passo * len(rotulos))
    grupos = []
    for indice, rotulo in enumerate(rotulos):
        inicio = 10 + passo * indice + 14
        barras = []
        for posicao, serie in enumerate(series):
            valor = serie["valores"][indice]
            altura_barra = (base - topo) * valor / maior
            x = inicio + posicao * (largura_bar + folga)
            barras.append(
                {
                    "valor": valor,
                    "cor": COR_HEX[serie["cor"]],
                    "x": _numero(x),
                    "y": _numero(base - altura_barra),
                    "largura": largura_bar,
                    "altura": _numero(altura_barra),
                    "centro": _numero(x + largura_bar / 2),
                    "y_valor": _numero(base - altura_barra - 5),
                }
            )
        grupos.append(
            {
                "rotulo": rotulo,
                "barras": barras,
                "centro": _numero(inicio + largura_grupo / 2),
                "y_rotulo": base + 16,
                "linhas": [
                    {"texto": texto, "y": base + 16 + 13 * posicao}
                    for posicao, texto in enumerate(_linhas_do_rotulo(rotulo))
                ],
            }
        )
    resumo = "; ".join(
        f"{rotulo}: "
        + ", ".join(f"{serie['rotulo']} {serie['valores'][indice]}" for serie in series)
        for indice, rotulo in enumerate(rotulos)
    )
    conteudo = {
        "caixa": f"0 0 {largura_total} 200",
        "largura": int(largura_total),
        "grupos": grupos,
        "legenda": [{"rotulo": s["rotulo"], "cor": s["cor"]} for s in series],
    }
    return Grafico("agrupado", conteudo, resumo)
