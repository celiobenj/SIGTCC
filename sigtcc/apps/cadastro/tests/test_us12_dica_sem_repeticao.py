"""DF-12-01 (CT-12-10): em Alterar senha e Redefinir senha, com Nova Senha inválida, a regra "A
senha deve ter de 8 a 64 caracteres, com ao menos 1 letra e 1 número" aparece uma vez só, como
erro; a dica em cinza some quando repete o erro do campo (includes/campo.html).

[US-12][RBN-CAD-06.3][RBN-CAD-06.5][FR-004][FR-012][FR-014]
"""

from django import forms
from django.core import mail
from django.template.loader import render_to_string
from django.test import SimpleTestCase
from django.urls import reverse

from sigtcc.apps.cadastro import mensagens
from sigtcc.apps.cadastro.tests.apoio_acesso import (
    SENHA,
    TesteAcesso,
    caminho_do_link,
    criar_docente_ativo,
)

DICA = f'<div class="dica">{mensagens.REGRA_SENHA}</div>'


class TesteDicaDaSenhaSemRepeticao(TesteAcesso):
    """Regressão do DF-12-01 nas duas telas. [US-12][FR-012][FR-014]"""

    def setUp(self):
        super().setUp()
        self.usuario = criar_docente_ativo(email="prof@uea.edu.br")

    def test_alterar_senha_invalida_mostra_a_regra_uma_vez(self):
        self.client.force_login(self.usuario)
        dados = {"senha_atual": SENHA, "nova_senha": "12345678", "confirmacao": "12345678"}
        resposta = self.client.post(reverse("cadastro:alterar_senha"), dados)
        self.assertContains(resposta, mensagens.REGRA_SENHA, count=1)
        self.assertContains(resposta, '<div class="msg-erro" role="alert">')
        self.assertNotContains(resposta, DICA, html=True)

    def test_redefinir_senha_invalida_mostra_a_regra_uma_vez(self):
        with self.captureOnCommitCallbacks(execute=True):
            self.client.post(reverse("cadastro:esqueci_senha"), {"email": "prof@uea.edu.br"})
        self.client.get(caminho_do_link(mail.outbox[0]))
        dados = {"senha": "abcdefgh", "confirmacao": "abcdefgh"}
        resposta = self.client.post(reverse("cadastro:nova_senha"), dados)
        self.assertContains(resposta, mensagens.REGRA_SENHA, count=1)
        self.assertNotContains(resposta, DICA, html=True)

    def test_sem_erro_a_dica_continua(self):
        self.client.force_login(self.usuario)
        resposta = self.client.get(reverse("cadastro:alterar_senha"))
        self.assertContains(resposta, DICA, html=True)


class _FormDeDica(forms.Form):
    """Campo com dica, para testar o parcial sozinho."""

    nome = forms.CharField(label="Nome", help_text="Dica do campo")


class TesteParcialDeCampo(SimpleTestCase):
    """O parcial esconde só a dica que repete o erro. [FR-024][US-12]"""

    def renderizar(self, dados, erro=None):
        form = _FormDeDica(dados)
        form.is_valid()
        if erro:
            form.add_error("nome", erro)
        return render_to_string("includes/campo.html", {"campo": form["nome"]})

    def test_erro_diferente_mantem_a_dica(self):
        html = self.renderizar({"nome": ""})
        self.assertIn('<div class="dica">Dica do campo</div>', html)
        self.assertIn('class="msg-erro"', html)

    def test_erro_igual_a_dica_esconde_a_dica(self):
        html = self.renderizar({"nome": "x"}, erro="Dica do campo")
        self.assertNotIn('class="dica"', html)
        self.assertEqual(html.count("Dica do campo"), 1)
