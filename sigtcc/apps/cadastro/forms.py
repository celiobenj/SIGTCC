"""Formulários do app cadastro (research A9).

[US-10][US-11][US-12][US-38][FR-003][Q12]
"""

import re

from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from sigtcc.apps.cadastro import mensagens, services
from sigtcc.apps.cadastro.choices import Titulacao
from sigtcc.apps.cadastro.mensagens import M14_CAMPO_OBRIGATORIO
from sigtcc.apps.cadastro.validators import RegraSenhaSigtcc
from sigtcc.apps.cadastro.widgets import CampoSenha  # DF-11-01 [US-11][FR-024]

MATRICULA = re.compile(r"\d{10}")
DOMINIO_UEA = "@uea.edu.br"


class FormularioPrimeiroErro(forms.Form):
    """Formulário que mostra só o erro do primeiro campo com problema (spec Q12).

    Os campos são validados na ordem declarada; dentro de um campo, a ordem é formato,
    existência e status (cada formulário filho segue essa ordem no seu clean_<campo>). Campo
    obrigatório vazio usa a M-14. Uso opcional nas outras features (contrato §1).
    [FR-003][Q12][M-14]
    """

    # Sem o atributo "required" no HTML: o navegador não bloqueia o envio e a mensagem exibida é
    # a da spec (M-14 ou o texto da US), não a do navegador.
    use_required_attribute = False

    def __init__(self, *args, **kwargs):
        """Usa a M-14 como mensagem de campo obrigatório. [FR-003][M-14]"""
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.error_messages["required"] = M14_CAMPO_OBRIGATORIO

    def full_clean(self):
        """Valida e mantém, em errors, só o primeiro campo com erro, na ordem dos campos.

        [FR-003][Q12]
        """
        super().full_clean()
        if not self._errors:
            return
        for nome in self.fields:
            if nome in self._errors:
                primeiro = self._errors[nome].data[:1]
                self._errors.clear()
                self._errors[nome] = self.error_class(primeiro, renderer=self.renderer)
                return
        # Erro geral do formulário (sem campo): mantém só o primeiro.
        geral = self._errors.get(forms.forms.NON_FIELD_ERRORS)
        self._errors.clear()
        if geral:
            self._errors[forms.forms.NON_FIELD_ERRORS] = self.error_class(
                geral.data[:1], error_class="nonfield", renderer=self.renderer
            )

    def primeiro_erro(self):
        """Texto do único erro que sobrou, ou "" se o formulário é válido.

        [FR-003][Q12]
        """
        for lista in self.errors.values():
            return lista[0]
        return ""


class FormularioLogin(forms.Form):
    """Credencial, senha (mascarada) e o next oculto. A ordem das verificações e as mensagens
    ficam em services.autenticar (FR-008); este formulário só desenha a tela.
    [US-11][RBN-CAD-06.4][FR-007]
    """

    use_required_attribute = False

    credencial = forms.CharField(
        label="Credencial",
        max_length=100,
        required=False,
        help_text="Matrícula (Aluno) ou e-mail",
        widget=forms.TextInput(attrs={"autocomplete": "username", "autofocus": True}),
    )
    senha = forms.CharField(
        label="Senha",
        required=False,
        widget=CampoSenha(attrs={"autocomplete": "current-password"}),
    )
    next = forms.CharField(required=False, widget=forms.HiddenInput)


def _email_no_formato(email):
    """E-mail no formato nome@domínio, com até 100 caracteres (FR-001). [US-10][RBN-CAD-06.2]"""
    if not email or len(email) > 100:
        return False
    try:
        validate_email(email)
    except ValidationError:
        return False
    return True


def email_institucional(email):
    """E-mail no formato nome@uea.edu.br, com até 100 caracteres. [US-10][RBN-CAD-06.1]"""
    return _email_no_formato(email) and email.lower().endswith(DOMINIO_UEA)


class PrimeiroAcessoAlunoForm(FormularioPrimeiroErro):
    """Primeiro acesso do Aluno: Matrícula e E-mail Institucional (FR-001, FR-003; Q12).

    Matrícula: formato, existência (com turma) e status, nessa ordem. E-mail: formato e domínio
    e, no Aluno ainda sem e-mail, unicidade (Q15). Só o primeiro erro aparece.
    [US-10][RBN-CAD-06.1][FR-001][FR-003][Q2][Q12][Q15]
    """

    matricula = forms.CharField(
        label="Matrícula",
        help_text="10 dígitos numéricos, sem pontos ou espaços",
        widget=forms.TextInput(attrs={"inputmode": "numeric", "maxlength": 10}),
    )
    email = forms.CharField(
        label="E-mail Institucional",
        help_text="Informe seu e-mail institucional (ex.: nome@uea.edu.br)",
        widget=forms.EmailInput(attrs={"maxlength": 100, "autocomplete": "email"}),
    )

    conta = None

    def clean_matricula(self):
        """Formato, existência (com turma) e status, nessa ordem (Q12). [US-10][RBN-CAD-06.1]"""
        matricula = self.cleaned_data["matricula"].strip()
        if not MATRICULA.fullmatch(matricula):
            raise ValidationError(mensagens.MATRICULA_FORMATO)
        conta = services.conta_do_aluno_para_primeiro_acesso(matricula)
        if conta is None:
            raise ValidationError(mensagens.DADOS_NAO_ENCONTRADOS)
        recusa = services.recusa_por_status(conta)
        if recusa:
            raise ValidationError(recusa)
        self.conta = conta
        return matricula

    def clean_email(self):
        """Formato e domínio; unicidade só no Aluno ainda sem e-mail (Q15). [US-10][RBN-CAD-06.1]"""
        email = self.cleaned_data["email"].strip()
        if not email_institucional(email):
            raise ValidationError(mensagens.EMAIL_INSTITUCIONAL)
        if (
            self.conta is not None
            and not self.conta.usu_email
            and services.email_em_uso(email, exceto=self.conta)
        ):
            raise ValidationError(mensagens.EMAIL_DE_OUTRA_CONTA_ALUNO)
        return email


class PrimeiroAcessoEmailForm(FormularioPrimeiroErro):
    """Primeiro acesso de Docente, Secretaria ou Membro Externo: E-mail (FR-001, FR-003; Q8).

    [US-10][RBN-CAD-06.2][FR-001][FR-003][Q8][Q12]
    """

    email = forms.CharField(
        label="E-mail",
        help_text="Você receberá um link válido por 24 horas se o e-mail estiver cadastrado.",
        widget=forms.EmailInput(attrs={"maxlength": 100, "autocomplete": "email"}),
    )

    conta = None

    def clean_email(self):
        """Formato (M-10), existência e status, nessa ordem (Q12). [US-10][RBN-CAD-06.2]"""
        email = self.cleaned_data["email"].strip()
        if not _email_no_formato(email):
            raise ValidationError(mensagens.M10_EMAIL_INVALIDO)
        conta = services.conta_por_email_para_primeiro_acesso(email)
        if conta is None:
            raise ValidationError(mensagens.DADOS_NAO_ENCONTRADOS)
        recusa = services.recusa_por_status(conta)
        if recusa:
            raise ValidationError(recusa)
        self.conta = conta
        return email


class AtivacaoForm(FormularioPrimeiroErro):
    """Senha e Confirmação de Senha, mascaradas (FR-004). [US-10][RBN-CAD-06.3][Q17]"""

    senha = forms.CharField(
        label="Senha",
        help_text=mensagens.REGRA_SENHA,
        widget=CampoSenha(attrs={"autocomplete": "new-password"}),
    )
    confirmacao = forms.CharField(
        label="Confirmação de Senha",
        widget=CampoSenha(attrs={"autocomplete": "new-password"}),
    )

    def clean_senha(self):
        """Regra de senha (FR-004). [US-10][RBN-CAD-06.3]"""
        senha = self.cleaned_data["senha"]
        RegraSenhaSigtcc().validate(senha)
        return senha

    def clean(self):
        """Confirmação idêntica à senha (FR-004). [US-10][RBN-CAD-06.3]"""
        dados = super().clean()
        senha, confirmacao = dados.get("senha"), dados.get("confirmacao")
        if senha and confirmacao is not None and senha != confirmacao:
            self.add_error("confirmacao", mensagens.SENHAS_NAO_CONFEREM)
        return dados


class AlterarSenhaForm(FormularioPrimeiroErro):
    """Senha Atual, Nova Senha e Confirmação da Nova Senha, mascaradas (FR-012).

    A senha atual é conferida no campo (ordem dos campos, Q12) e de novo no serviço, com a conta
    travada. [US-12][RBN-CAD-06.5][FR-012]
    """

    senha_atual = forms.CharField(
        label="Senha Atual",
        widget=CampoSenha(attrs={"autocomplete": "current-password"}),
    )
    nova_senha = forms.CharField(
        label="Nova Senha",
        help_text=mensagens.REGRA_SENHA,
        widget=CampoSenha(attrs={"autocomplete": "new-password"}),
    )
    confirmacao = forms.CharField(
        label="Confirmação da Nova Senha",
        widget=CampoSenha(attrs={"autocomplete": "new-password"}),
    )

    def __init__(self, usuario, *args, **kwargs):
        """Guarda o usuário para conferir a senha atual. [US-12][RBN-CAD-06.5]"""
        super().__init__(*args, **kwargs)
        self.usuario = usuario

    def clean_senha_atual(self):
        """Senha atual correta (FR-012). [US-12][RBN-CAD-06.5]"""
        senha = self.cleaned_data["senha_atual"]
        if not services.senha_atual_confere(self.usuario, senha):
            raise ValidationError(mensagens.SENHA_ATUAL_INCORRETA)
        return senha

    def clean_nova_senha(self):
        """Regra de senha na nova senha (FR-012). [US-12][RBN-CAD-06.5]"""
        senha = self.cleaned_data["nova_senha"]
        RegraSenhaSigtcc().validate(senha)
        return senha

    def clean(self):
        """Confirmação idêntica à nova senha (FR-012). [US-12][RBN-CAD-06.5]"""
        dados = super().clean()
        nova, confirmacao = dados.get("nova_senha"), dados.get("confirmacao")
        if nova and confirmacao is not None and nova != confirmacao:
            self.add_error("confirmacao", mensagens.SENHAS_NAO_CONFEREM)
        return dados


class EsqueciSenhaForm(FormularioPrimeiroErro):
    """E-mail cadastrado para "Esqueci minha senha" (FR-013). [US-12][RBN-CAD-06.7][M-10]"""

    email = forms.CharField(
        label="E-mail cadastrado",
        help_text="Você receberá um link válido por 24 horas se o e-mail estiver cadastrado.",
        widget=forms.EmailInput(attrs={"maxlength": 100, "autocomplete": "email"}),
    )

    def clean_email(self):
        """Formato do e-mail (M-10). [US-12][RBN-CAD-06.7][FR-013]"""
        email = self.cleaned_data["email"].strip()
        if not _email_no_formato(email):
            raise ValidationError(mensagens.M10_EMAIL_INVALIDO)
        return email


class NovaSenhaForm(AtivacaoForm):
    """Nova Senha e Confirmação pelo link de redefinição, com a regra de FR-004 (FR-014).

    [US-12][RBN-CAD-06.7][FR-014]
    """

    def __init__(self, *args, **kwargs):
        """Rótulos dos campos da redefinição. [US-12][RBN-CAD-06.7]"""
        super().__init__(*args, **kwargs)
        self.fields["senha"].label = "Nova Senha"
        self.fields["confirmacao"].label = "Confirmação da Nova Senha"


class _PerfilBase(FormularioPrimeiroErro):
    """Base dos formulários de "Meu perfil": e-mail e assinatura, quando o papel permite.

    [US-38][RBN-CAD-13.1][FR-019][FR-020][FR-021]
    """

    # Aluno exige o domínio @uea.edu.br no e-mail (M-11).
    so_email_institucional = False
    tipo_assinatura = None

    def __init__(self, usuario, *args, **kwargs):
        """Guarda o usuário para a unicidade do e-mail. [US-38][RBN-CAD-13.1]"""
        super().__init__(*args, **kwargs)
        self.usuario = usuario

    def clean_email(self):
        """Formato (M-10), domínio no Aluno (M-11) e unicidade (M-05). [US-38][RBN-CAD-13.1]"""
        email = self.cleaned_data["email"].strip()
        if not _email_no_formato(email):
            raise ValidationError(mensagens.M10_EMAIL_INVALIDO)
        if self.so_email_institucional and not email.lower().endswith(DOMINIO_UEA):
            raise ValidationError(mensagens.M11_EMAIL_INSTITUCIONAL)
        mesmo = email.lower() == (self.usuario.usu_email or "").lower()
        if not mesmo and services.email_em_uso(email, exceto=self.usuario):
            raise ValidationError(mensagens.M05_EMAIL_EM_USO)
        return email

    def clean_assinatura(self):
        """PNG ou JPG com até 2 MB, pelos bytes (M-04). [US-38][RBN-CAD-13.1][FR-020]"""
        arquivo = self.cleaned_data.get("assinatura")
        if not arquivo:
            return None
        self.tipo_assinatura = services.tipo_da_assinatura(arquivo)
        if self.tipo_assinatura is None:
            raise ValidationError(mensagens.M04_ASSINATURA_FORMATO)
        return arquivo


def _campo_assinatura():
    """Imagem de Assinatura: PNG ou JPG com até 2 MB (FR-020). [US-38][RBN-CAD-13.1]"""
    return forms.FileField(
        label="Imagem de Assinatura",
        required=False,
        help_text="PNG ou JPG, com até 2 MB",
        widget=forms.FileInput(attrs={"accept": ".png,.jpg,.jpeg"}),
    )


class PerfilAlunoForm(_PerfilBase):
    """Aluno edita só o E-mail Institucional (FR-019). [US-38][RBN-CAD-13.1]"""

    so_email_institucional = True

    email = forms.CharField(
        label="E-mail Institucional",
        widget=forms.EmailInput(attrs={"maxlength": 100, "autocomplete": "email"}),
    )


class PerfilDocenteForm(_PerfilBase):
    """Docente (inclusive Coordenador de Curso) edita só a Imagem de Assinatura (FR-019).

    [US-38][RBN-CAD-13.1]
    """

    assinatura = _campo_assinatura()


class PerfilMembroExternoForm(_PerfilBase):
    """Membro Externo edita E-mail, Titulação, Instituição de Origem e Imagem de Assinatura.

    [US-38][RBN-CAD-13.1][FR-019]
    """

    email = forms.CharField(
        label="E-mail",
        widget=forms.EmailInput(attrs={"maxlength": 100, "autocomplete": "email"}),
    )
    titulacao = forms.ChoiceField(label="Titulação", choices=Titulacao.choices)
    instituicao = forms.CharField(label="Instituição de Origem", max_length=150)
    assinatura = _campo_assinatura()
