"""DF-11-01 (CT-11-01): controle próprio de mostrar/ocultar a senha (widget CampoSenha), igual em
todos os navegadores, no login, na ativação, no Alterar senha, no Redefinir senha e no "Sua senha"
da Gestão de Contas; o ícone nativo do navegador (::-ms-reveal) fica desligado.

[US-10][US-11][US-12][RBN-CAD-06.3][FR-004][FR-012][FR-024]
"""

from pathlib import Path

from django.conf import settings
from django.core import mail
from django.test import SimpleTestCase
from django.urls import reverse

from sigtcc.apps.cadastro import forms, forms_contas
from sigtcc.apps.cadastro.tests.apoio_acesso import (
    TesteAcesso,
    caminho_do_link,
    criar_aluno_com_turma,
    criar_docente_ativo,
)
from sigtcc.apps.cadastro.widgets import CampoSenha

BOTAO = "data-mostrar-senha"
ESTATICOS = Path(settings.BASE_DIR) / "sigtcc" / "static"


class TesteWidgetCampoSenha(SimpleTestCase):
    """O widget e os formulários que o usam. [FR-024]"""

    def test_botao_acessivel_e_escondido_sem_javascript(self):
        html = CampoSenha().render("senha", "segredo", attrs={"id": "id_senha"})
        self.assertIn('type="password"', html)
        self.assertNotIn("segredo", html)  # o valor nunca volta ao HTML
        self.assertIn('<button type="button"', html)
        self.assertIn('aria-label="Mostrar senha"', html)
        self.assertIn('aria-pressed="false"', html)
        self.assertIn('aria-controls="id_senha"', html)
        self.assertIn(" hidden", html)

    def test_todos_os_campos_de_senha_usam_o_widget(self):
        campos = {
            forms.FormularioLogin: ["senha"],
            forms.AtivacaoForm: ["senha", "confirmacao"],
            forms.NovaSenhaForm: ["senha", "confirmacao"],
        }
        for classe, nomes in campos.items():
            for nome in nomes:
                with self.subTest(form=classe.__name__, campo=nome):
                    self.assertIsInstance(classe.base_fields[nome].widget, CampoSenha)
        for nome in ("senha_atual", "nova_senha", "confirmacao"):
            with self.subTest(form="AlterarSenhaForm", campo=nome):
                self.assertIsInstance(forms.AlterarSenhaForm.base_fields[nome].widget, CampoSenha)
        self.assertIsInstance(forms_contas.campo_sua_senha().widget, CampoSenha)

    def test_icone_nativo_desligado_e_script_alterna(self):
        css = (ESTATICOS / "css" / "sigtcc.css").read_text(encoding="utf-8")
        self.assertIn("::-ms-reveal", css)
        script = (ESTATICOS / "js" / "sigtcc.js").read_text(encoding="utf-8")
        self.assertIn("[data-mostrar-senha]", script)
        self.assertIn("aria-pressed", script)
        self.assertIn("Ocultar senha", script)


class TesteBotaoNasTelas(TesteAcesso):
    """O botão aparece nas quatro telas de senha. [US-10][US-11][US-12]"""

    def test_login(self):
        self.assertContains(self.client.get(reverse("cadastro:entrar")), BOTAO, count=1)

    def test_ativacao(self):
        criar_aluno_com_turma(matricula="2026000001", email="aluno@uea.edu.br")
        with self.captureOnCommitCallbacks(execute=True):
            self.client.post(
                reverse("cadastro:primeiro_acesso_aluno"),
                {"matricula": "2026000001", "email": "aluno@uea.edu.br"},
            )
        resposta = self.client.get(caminho_do_link(mail.outbox[-1]), follow=True)
        self.assertContains(resposta, BOTAO, count=2)

    def test_alterar_senha(self):
        self.client.force_login(criar_docente_ativo(email="prof@uea.edu.br"))
        self.assertContains(self.client.get(reverse("cadastro:alterar_senha")), BOTAO, count=3)

    def test_redefinir_senha(self):
        criar_docente_ativo(email="prof@uea.edu.br")
        with self.captureOnCommitCallbacks(execute=True):
            self.client.post(reverse("cadastro:esqueci_senha"), {"email": "prof@uea.edu.br"})
        resposta = self.client.get(caminho_do_link(mail.outbox[-1]), follow=True)
        self.assertContains(resposta, BOTAO, count=2)
