"""Widgets compartilhados do SIGTCC.

CampoSenha (DF-11-01, CT-11-01): campo de senha com um controle próprio de mostrar/ocultar, igual
em todos os navegadores. O ícone nativo do navegador fica desligado no sigtcc.css (::-ms-reveal).

[US-10][US-11][US-12][RBN-CAD-06.3][FR-004][FR-012][FR-024]
"""

from django import forms
from django.utils.html import format_html

# Textos do botão (sem texto na US; o sigtcc.js troca um pelo outro). [FR-024]
MOSTRAR_SENHA = "Mostrar senha"
OCULTAR_SENHA = "Ocultar senha"


class CampoSenha(forms.PasswordInput):
    """PasswordInput com o botão de mostrar/ocultar ao lado (aria-label, aria-pressed e
    aria-controls). O botão sai com `hidden` e só aparece quando o sigtcc.js o liga: sem
    JavaScript, fica o campo mascarado comum. O valor digitado nunca volta ao HTML
    (render_value=False, padrão do PasswordInput).
    [US-10][US-11][US-12][RBN-CAD-06.3][FR-024]
    """

    def render(self, name, value, attrs=None, renderer=None):
        """Campo e botão dentro de .senha-caixa. [FR-024]"""
        campo = super().render(name, value, attrs, renderer)
        id_do_campo = (attrs or {}).get("id") or self.attrs.get("id", "")
        return format_html(
            '<div class="senha-caixa">{}<button type="button" class="iconbtn senha-alternar"'
            ' data-mostrar-senha aria-controls="{}" aria-label="{}" aria-pressed="false" hidden>'
            '<span class="ms" aria-hidden="true">visibility</span></button></div>',
            campo,
            id_do_campo,
            MOSTRAR_SENHA,
        )
