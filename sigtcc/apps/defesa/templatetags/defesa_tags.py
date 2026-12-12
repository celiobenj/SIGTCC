"""Filtros de exibição das sessões de defesa: janela de 1 hora e Local ou Link, sem consulta
nova (os dados vêm de services_defesa.listar_defesas). Só formatação, sem regra de negócio.

[US-21][US-40][RBN-DEF-01.1][RBN-DEF-01.4]
"""

from datetime import datetime

from django import template
from django.core.exceptions import ObjectDoesNotExist
from django.utils.html import format_html

from sigtcc.apps.defesa.choices import FormatoSessao, StatusSessao
from sigtcc.apps.defesa.services_defesa import DURACAO_DA_SESSAO

register = template.Library()


@register.filter
def horario(sessao):
    """ "HH:MM–HH:MM" com a reserva de 1 hora (RBN-DEF-01.1). [US-21][US-40][RBN-DEF-01.4]"""
    inicio = datetime.combine(sessao.def_data, sessao.def_h_inicio)
    return f"{inicio:%H:%M}–{inicio + DURACAO_DA_SESSAO:%H:%M}"


@register.filter
def lugar(sessao):
    """Local (Presencial) ou Link da Videochamada (Remota). [US-21][US-40][RBN-DEF-01.4]"""
    # Sem o registro de detalhe (ainda não gravado) devolve vazio em vez de quebrar a tela.
    try:
        if sessao.def_formato == FormatoSessao.PRESENCIAL:
            return sessao.defesaspresenciais.dep_local
        return sessao.defesasremotas.der_link
    except ObjectDoesNotExist:
        return ""


@register.filter
def link_se_url(valor, rotulo=""):
    """Endereço http(s) vira link que abre em nova aba; qualquer outro texto sai como está
    (escapado). `rotulo` troca o texto do link (ex.: "Acessar sala"). [UX-12][US-21][US-40]
    """
    texto = str(valor or "")
    if texto.startswith(("https://", "http://")) and not any(c.isspace() for c in texto):
        return format_html(
            '<a href="{}" target="_blank" rel="noopener noreferrer">{}</a>', texto, rotulo or texto
        )
    return texto


# corStatus do protótipo de 17/10: Status da sessão → classe de cor do .chip (azul = marcada,
# amarelo = em curso, verde = realizada, vermelho = cancelada). Só aparência.
_COR_STATUS_SESSAO = {
    StatusSessao.AGENDADA: "azul",
    StatusSessao.REAGENDADA: "azul",
    StatusSessao.EM_ANDAMENTO: "amarelo",
    StatusSessao.REALIZADA: "verde",
    StatusSessao.CANCELADA: "vermelho",
}


@register.filter
def cor_status_sessao(status):
    """Classe de cor do chip do Status da sessão (chipStatus do protótipo); vazio se desconhecido.

    [US-24][US-40][RBN-DEF-01.2]
    """
    return _COR_STATUS_SESSAO.get(status, "")
