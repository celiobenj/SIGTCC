"""Formulários da Gestão de Contas (spec 002). Só forms.Form, nunca ModelForm: o serviço grava com
update_fields explícito (research C20).

[US-03][US-05][FR-002][FR-003][FR-004][FR-012][FR-032][RBN-CAD-01.1][RBN-CAD-03.1]
"""

import unicodedata

from django import forms
from django.core.exceptions import ValidationError

from sigtcc.apps.cadastro import mensagens, services
from sigtcc.apps.cadastro.choices import Titulacao
from sigtcc.apps.cadastro.forms import _email_no_formato, email_institucional
from sigtcc.apps.cadastro.forms_turmas import letra_latina, normalizar_texto
from sigtcc.apps.cadastro.models import Cursos
from sigtcc.apps.cadastro.widgets import CampoSenha  # DF-11-01 [FR-024]

LIMITE_NOME = 150
LIMITE_EMAIL = 100
LIMITE_INSTITUICAO = 150


# =============================================================================================
# Validadores (FR-002, FR-012, FR-032)
# =============================================================================================


def validar_nome_completo(valor):
    """Só letras (com acentos) e espaços, até 150 caracteres (US-03 E4, US-05 E4).

    [US-03][US-05][RBN-CAD-01.1][RBN-CAD-03.1][FR-002]
    """
    texto = normalizar_texto(valor)
    if not texto or len(texto) > LIMITE_NOME or not all(c == " " or letra_latina(c) for c in texto):
        raise ValidationError(mensagens.NOME_INVALIDO)
    return texto


def validar_email_institucional(valor):
    """Formato nome@uea.edu.br, até 100 caracteres; devolve o e-mail normalizado (spec 003, Q13).

    [US-03][RBN-CAD-01.1][RBN-CAD-02.1][FR-012]
    """
    email = services.normalizar_email(valor)
    if not email or not email_institucional(email):
        raise ValidationError(mensagens.EMAIL_INSTITUCIONAL_CONTAS)
    return email


def validar_email_qualquer(valor):
    """Formato nome@domínio, de qualquer domínio, até 100 caracteres; devolve normalizado.

    [US-05][RBN-CAD-03.1][FR-032]
    """
    email = services.normalizar_email(valor)
    if not email or not _email_no_formato(email):
        raise ValidationError(mensagens.EMAIL_VALIDO)
    return email


def _caractere_de_instituicao(caractere):
    """Letra latina, número, espaço ou pontuação. [US-05][RBN-CAD-03.1]"""
    return (
        caractere == " "
        or letra_latina(caractere)
        or caractere.isdigit()
        or unicodedata.category(caractere).startswith("P")
    )


def validar_instituicao(valor):
    """Letras, números, espaços e pontuação, até 150 caracteres (US-05 E5).

    [US-05][RBN-CAD-03.1][FR-032]
    """
    texto = normalizar_texto(valor)
    if (
        not texto
        or len(texto) > LIMITE_INSTITUICAO
        or not all(map(_caractere_de_instituicao, texto))
    ):
        raise ValidationError(mensagens.INSTITUICAO_INVALIDA)
    return texto


# =============================================================================================
# Campos e base
# =============================================================================================


def campo_nome():
    """Nome Completo. [FR-002]"""
    return forms.CharField(
        label="Nome Completo",
        max_length=None,
        widget=forms.TextInput(attrs={"maxlength": LIMITE_NOME}),
    )


def campo_email_institucional():
    """E-mail Institucional (@uea.edu.br). [FR-012]"""
    return forms.CharField(
        label="E-mail Institucional",
        widget=forms.EmailInput(attrs={"maxlength": LIMITE_EMAIL}),
    )


def campo_email():
    """E-mail de qualquer domínio (Membro Externo). [FR-032]"""
    return forms.CharField(
        label="E-mail", widget=forms.EmailInput(attrs={"maxlength": LIMITE_EMAIL})
    )


def campo_titulacao():
    """Titulação em lista suspensa; valor fora: "Selecione uma opção válida". [FR-004]"""
    return forms.ChoiceField(
        label="Titulação",
        choices=[("", "Selecione")] + list(Titulacao.choices),
        error_messages={"invalid_choice": mensagens.OPCAO_INVALIDA},
    )


def campo_curso(rotulo, required=True):
    """Curso do NUCOMP em lista suspensa; valor fora: "Selecione uma opção válida". [FR-004]"""
    return forms.ModelChoiceField(
        label=rotulo,
        queryset=Cursos.objects.order_by("cur_nome"),
        empty_label="Selecione",
        required=required,
        error_messages={"invalid_choice": mensagens.OPCAO_INVALIDA},
    )


def campo_instituicao():
    """Instituição de Origem. [FR-032]"""
    return forms.CharField(
        label="Instituição de Origem",
        widget=forms.TextInput(attrs={"maxlength": LIMITE_INSTITUICAO}),
    )


def campo_sua_senha():
    """Campo "Sua senha": senha de quem altera, exigida só com e-mail novo (research C7).

    Nunca devolve o valor ao HTML (sem render_value). Com o mostrar/ocultar do CampoSenha
    (DF-11-01), já que o ícone nativo do navegador fica desligado.
    [US-03][US-05][RBN-CAD-01.2][RBN-CAD-03.2][FR-008][FR-024]
    """
    return forms.CharField(
        label=mensagens.SUA_SENHA,
        required=False,
        strip=False,
        widget=CampoSenha(attrs={"autocomplete": "current-password"}),
    )


class FormularioContas(forms.Form):
    """Base dos formulários da Gestão de Contas: obrigatório vazio mostra "Campo obrigatório"
    (US-03 E5, US-05 E3) e o navegador não bloqueia o envio (mensagem sempre a da US).
    [US-03][US-05][FR-003][Q9]
    """

    use_required_attribute = False

    def __init__(self, *args, **kwargs):
        """Usa a M-14 ("Campo obrigatório") como mensagem de campo obrigatório. [FR-003]"""
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.error_messages["required"] = mensagens.M14_CAMPO_OBRIGATORIO


# =============================================================================================
# Docente e Secretaria (US-03; FR-012, FR-013, FR-016, FR-020, FR-022)
# =============================================================================================


class _ComEmailDoGestor(FormularioContas):
    """Base dos formulários de alteração: "Sua senha" exigida pelo serviço só com e-mail novo
    (FR-008). Na criação, o campo não aparece. [US-03][US-05][FR-008][research C7]
    """

    def __init__(self, *args, edicao=False, email_so_leitura=False, **kwargs):
        """edicao: inclui "Sua senha"; email_so_leitura: campo E-mail só para leitura (Q30).

        [US-03][US-05][FR-008]
        """
        super().__init__(*args, **kwargs)
        if edicao:
            self.fields["sua_senha"] = campo_sua_senha()
        if email_so_leitura:
            self.fields["email"].disabled = True


class DocenteForm(_ComEmailDoGestor):
    """Cadastro e alteração de Docente (US-03): Nome Completo, E-mail Institucional, Titulação,
    Curso de Lotação, caixa "Coordenador de Curso" e Curso Coordenado, obrigatório só com a caixa
    marcada e ignorado sem ela (A1 a A3).
    [US-03][RBN-CAD-01.1][RBN-CAD-01.2][FR-012][FR-013][FR-016]
    """

    nome = campo_nome()
    email = campo_email_institucional()
    titulacao = campo_titulacao()
    curso_lotacao = campo_curso("Curso de Lotação")
    coordenador = forms.BooleanField(label=mensagens.COORDENADOR_DE_CURSO, required=False)
    curso_coordenado = campo_curso("Curso Coordenado", required=False)

    def clean_nome(self):
        """Só letras e espaços, até 150 (FR-002).

        [US-03][RBN-CAD-01.1][RBN-CAD-01.2][FR-012][FR-013][FR-016]
        """
        return validar_nome_completo(self.cleaned_data["nome"])

    def clean_email(self):
        """nome@uea.edu.br, até 100 (FR-012).

        [US-03][RBN-CAD-01.1][RBN-CAD-01.2][FR-012][FR-013][FR-016]
        """
        return validar_email_institucional(self.cleaned_data["email"])

    def clean(self):
        """Curso Coordenado obrigatório só com "Coordenador de Curso" marcado; sem a caixa, o
        valor é descartado (US-03 A2, E5, cenários 4 e 14). [FR-013]
        """
        dados = super().clean()
        if dados.get("coordenador"):
            if not dados.get("curso_coordenado") and "curso_coordenado" not in self.errors:
                self.add_error("curso_coordenado", mensagens.M14_CAMPO_OBRIGATORIO)
        else:
            dados["curso_coordenado"] = None
            self.errors.pop("curso_coordenado", None)
        return dados


class SecretariaForm(_ComEmailDoGestor):
    """Cadastro e alteração da Secretaria (US-03 A4 e A5): Nome Completo, E-mail Institucional e
    Curso Vinculado. [US-03][RBN-CAD-02.1][RBN-CAD-02.2][FR-020][FR-022]
    """

    nome = campo_nome()
    email = campo_email_institucional()
    curso_vinculado = campo_curso("Curso Vinculado")

    def clean_nome(self):
        """Só letras e espaços, até 150 (FR-002).

        [US-03][RBN-CAD-02.1][RBN-CAD-02.2][FR-020][FR-022]
        """
        return validar_nome_completo(self.cleaned_data["nome"])

    def clean_email(self):
        """nome@uea.edu.br, até 100 (FR-012). [US-03][RBN-CAD-02.1][RBN-CAD-02.2][FR-020][FR-022]"""
        return validar_email_institucional(self.cleaned_data["email"])


class MembroForm(_ComEmailDoGestor):
    """Cadastro e alteração de Membro Externo (US-05): Nome Completo, E-mail de qualquer domínio,
    Titulação e Instituição de Origem; "voltar" leva de volta à banca (atalho, FR-034).
    [US-05][RBN-CAD-03.1][RBN-CAD-03.2][FR-032][FR-034][FR-035]
    """

    nome = campo_nome()
    email = campo_email()
    titulacao = campo_titulacao()
    instituicao = campo_instituicao()
    voltar = forms.CharField(required=False, widget=forms.HiddenInput)

    def clean_nome(self):
        """Só letras e espaços, até 150 (FR-002).

        [US-05][RBN-CAD-03.1][RBN-CAD-03.2][FR-032][FR-034][FR-035]
        """
        return validar_nome_completo(self.cleaned_data["nome"])

    def clean_email(self):
        """nome@domínio, de qualquer domínio, até 100 (FR-032).

        [US-05][RBN-CAD-03.1][RBN-CAD-03.2][FR-032][FR-034][FR-035]
        """
        return validar_email_qualquer(self.cleaned_data["email"])

    def clean_instituicao(self):
        """Letras, números, espaços e pontuação, até 150 (FR-032).

        [US-05][RBN-CAD-03.1][RBN-CAD-03.2][FR-032][FR-034][FR-035]
        """
        return validar_instituicao(self.cleaned_data["instituicao"])
