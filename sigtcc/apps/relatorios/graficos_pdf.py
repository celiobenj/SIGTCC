"""Os gráficos do dashboard desenhados para o PDF. O xhtml2pdf não executa o CSS do dashboard, então
cada gráfico vira um SVG simples (formas e texto, sem CSS), embutido como imagem. A geometria vem
dos mesmos dados da tela (`Grafico.dados`): o PDF só reapresenta os mesmos números, com as mesmas
formas (pizza, colunas, barras agrupadas, barras horizontais e barra empilhada).

[US-31][US-47][US-32][US-33][RBN-REL-01.1][RBN-REL-02.1][UX-03][UX-05]
"""

import base64
import math
from xml.sax.saxutils import escape

from .graficos import COR_HEX

COR_TEXTO = "#202124"
COR_TEXTO2 = "#5f6368"
COR_TRILHO = "#f1f3f4"
LARGURA_BARRAS = 640
ESCALA = 1.35


def _hex(cor):
    """Cor em hexadecimal, a partir do nome (azul, teal...) ou do próprio hexadecimal."""
    return COR_HEX.get(cor, cor)


def _curto(texto, limite=34):
    """Rótulo longo cortado com reticências, porque o SVG não quebra linha. O texto inteiro segue
    no resumo do gráfico."""
    texto = str(texto)
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


def _texto(x, y, conteudo, tamanho=10, cor=COR_TEXTO2, ancora="middle", negrito=False):
    peso = ' font-weight="bold"' if negrito else ""
    return (
        f'<text x="{x}" y="{y}" font-size="{tamanho}" fill="{cor}" text-anchor="{ancora}"'
        f"{peso}>{escape(str(conteudo))}</text>"
    )


def _legenda(itens, largura_item=110):
    """Linha de legenda (quadrado de cor e rótulo) no topo do gráfico. Devolve (svg, altura)."""
    partes = []
    for indice, (rotulo, cor) in enumerate(itens):
        x = indice * largura_item
        partes.append(f'<rect x="{x}" y="2" width="10" height="10" fill="{_hex(cor)}" rx="2"/>')
        partes.append(_texto(x + 15, 11, rotulo, 10, COR_TEXTO2, "start"))
    return "".join(partes), 22


def _svg(largura, altura, corpo):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}">{corpo}</svg>'
    )


def _colunas(dados):
    _, _, largura, altura = (float(n) for n in dados["caixa"].split())
    corpo = []
    for barra in dados["barras"]:
        if float(barra["altura"]) > 0:
            corpo.append(
                f'<rect x="{barra["x"]}" y="{barra["y"]}" width="{barra["largura"]}" '
                f'height="{barra["altura"]}" fill="{dados["cor"]}" rx="2"/>'
            )
        corpo.append(
            _texto(barra["centro"], barra["y_valor"], barra["valor"], 11, COR_TEXTO, negrito=True)
        )
        corpo.append(_texto(barra["centro"], barra["y_rotulo"], barra["rotulo"], 10))
    return _svg(largura, altura, "".join(corpo)), largura, altura


def _agrupado(dados):
    _, _, largura, altura = (float(n) for n in dados["caixa"].split())
    legenda, topo = _legenda([(i["rotulo"], i["cor"]) for i in dados["legenda"]])
    corpo = [legenda, f'<g transform="translate(0 {topo})">']
    for grupo in dados["grupos"]:
        for barra in grupo["barras"]:
            if float(barra["altura"]) > 0:
                corpo.append(
                    f'<rect x="{barra["x"]}" y="{barra["y"]}" width="{barra["largura"]}" '
                    f'height="{barra["altura"]}" fill="{barra["cor"]}" rx="2"/>'
                )
            corpo.append(
                _texto(
                    barra["centro"], barra["y_valor"], barra["valor"], 10, COR_TEXTO, negrito=True
                )
            )
        for linha in grupo["linhas"]:
            corpo.append(_texto(grupo["centro"], linha["y"], linha["texto"], 10))
    corpo.append("</g>")
    altura += topo
    return _svg(largura, altura, "".join(corpo)), largura, altura


def _arco(cx, cy, raio, inicio, fim):
    """Caminho de um arco de círculo entre dois ângulos (graus, 0 = topo, sentido horário)."""

    def ponto(angulo):
        rad = math.radians(angulo - 90)
        return cx + raio * math.cos(rad), cy + raio * math.sin(rad)

    x1, y1 = ponto(inicio)
    x2, y2 = ponto(fim)
    grande = 1 if fim - inicio > 180 else 0
    return f"M {x1:.2f} {y1:.2f} A {raio} {raio} 0 {grande} 1 {x2:.2f} {y2:.2f}"


def _pizza(dados):
    largura, altura, cx, cy, raio, espessura = 430, 160, 80, 80, 52, 26
    corpo = [
        f'<circle cx="{cx}" cy="{cy}" r="{raio}" fill="none" stroke="{COR_TRILHO}" '
        f'stroke-width="{espessura}"/>'
    ]
    acumulado = 0.0
    for fatia in dados["fatias"]:
        parte = float(fatia["tamanho"])
        if parte >= 99.99:
            corpo.append(
                f'<circle cx="{cx}" cy="{cy}" r="{raio}" fill="none" stroke="{fatia["cor"]}" '
                f'stroke-width="{espessura}"/>'
            )
        else:
            inicio, fim = acumulado * 3.6, (acumulado + parte) * 3.6
            corpo.append(
                f'<path d="{_arco(cx, cy, raio, inicio, fim)}" fill="none" stroke="{fatia["cor"]}" '
                f'stroke-width="{espessura}"/>'
            )
        acumulado += parte
    for indice, item in enumerate(dados["legenda"]):
        y = 40 + indice * 22
        corpo.append(
            f'<rect x="165" y="{y - 9}" width="11" height="11" fill="{_hex(item["cor"])}" rx="2"/>'
        )
        texto = f'{_curto(item["rotulo"], 30)}: {item["valor"]} ({item["percentual"]}%)'
        corpo.append(_texto(183, y, texto, 10, COR_TEXTO, "start"))
    altura = max(altura, 40 + len(dados["legenda"]) * 22 + 10)
    return _svg(largura, altura, "".join(corpo)), largura, altura


def _linha_de_barras(y, rotulo, partes, valor, largura_trilho=330, x_trilho=190):
    """Uma linha de barra horizontal: rótulo, trilho com o preenchimento e o valor à direita."""
    corpo = [
        _texto(0, y + 11, _curto(rotulo), 10, COR_TEXTO, "start"),
        f'<rect x="{x_trilho}" y="{y}" width="{largura_trilho}" height="15" '
        f'fill="{COR_TRILHO}" rx="3"/>',
    ]
    deslocamento = 0.0
    for largura_pct, cor in partes:
        largura = largura_trilho * float(largura_pct) / 100
        if largura > 0:
            corpo.append(
                f'<rect x="{x_trilho + deslocamento:.2f}" y="{y}" width="{largura:.2f}" '
                f'height="15" fill="{_hex(cor)}"/>'
            )
        deslocamento += largura
    corpo.append(
        _texto(x_trilho + largura_trilho + 10, y + 11, valor, 10, COR_TEXTO, "start", True)
    )
    return "".join(corpo)


def _barras(dados):
    corpo = [
        _linha_de_barras(
            indice * 24 + 4, item["rotulo"], [(item["largura"], item["cor"])], item["valor"]
        )
        for indice, item in enumerate(dados)
    ]
    altura = len(dados) * 24 + 8
    return _svg(LARGURA_BARRAS, altura, "".join(corpo)), LARGURA_BARRAS, altura


def _empilhado(dados):
    legenda, topo = _legenda([(i["rotulo"], i["cor"]) for i in dados["legenda"]], 150)
    corpo = [legenda]
    for indice, linha in enumerate(dados["linhas"]):
        partes = [(parte["largura"], parte["cor"]) for parte in linha["partes"]]
        corpo.append(
            _linha_de_barras(topo + indice * 24 + 4, linha["rotulo"], partes, linha["total"])
        )
    altura = topo + len(dados["linhas"]) * 24 + 8
    return _svg(LARGURA_BARRAS, altura, "".join(corpo)), LARGURA_BARRAS, altura


_DESENHOS = {
    "colunas": _colunas,
    "agrupado": _agrupado,
    "pizza": _pizza,
    "barras": _barras,
    "empilhado": _empilhado,
}


def graficos_para_pdf(relatorio):
    """Gráficos do dashboard prontos para o PDF: `{titulo, uri, largura, altura}` com a imagem SVG
    embutida (data URI) e o tamanho em pontos. Tipo sem desenho é ignorado. [UX-03][UX-05]
    """
    prontos = []
    for grafico in relatorio.todos_os_graficos():
        desenhar = _DESENHOS.get(grafico.tipo)
        if desenhar is None:
            continue
        svg, largura, altura = desenhar(grafico.dados)
        fator = 1 if grafico.tipo == "barras" or grafico.tipo == "empilhado" else ESCALA
        prontos.append(
            {
                "titulo": grafico.titulo,
                "uri": "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode(),
                "largura": round(largura * fator),
                "altura": round(altura * fator),
            }
        )
    return prontos
