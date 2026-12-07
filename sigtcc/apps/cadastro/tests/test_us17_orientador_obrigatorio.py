"""Regressão do DF-17-01 e do DF-64-01 (CT-17-04 e CT-64-03): enviar o pedido de orientação ou o
de troca sem escolher o orientador não grava e mostra a M-14 junto ao campo, com o destaque de
campo com erro das outras telas (includes/campo.html: .campo.com-erro e .msg-erro).

[US-17][RBN-CAD-10.1][RBN-CAD-10.6][FR-001][FR-005]
"""

from django.urls import reverse

from sigtcc.apps.cadastro import mensagens
from sigtcc.apps.cadastro.models import SolicitacoesOrientacao
from sigtcc.apps.cadastro.tests.apoio_acesso import criar_docente_ativo
from sigtcc.apps.cadastro.tests.apoio_orientacao import vincular_orientador
from sigtcc.apps.cadastro.tests.test_us17_pedido_orientacao import PedidoOrientacaoTestBase

ERRO_NO_CAMPO = (
    '<div class="msg-erro" id="erro-docente" role="alert">'
    f"{mensagens.M14_CAMPO_OBRIGATORIO}</div>"
)


class OrientadorObrigatorioTest(PedidoOrientacaoTestBase):
    """Pedido de orientação (CT-17-04)."""

    def enviar_sem_docente(self):
        url = reverse("cadastro:enviar_pedido_orientacao", args=[self.turma.pk])
        return self.client.post(url, {"docente": ""}, follow=True)

    def test_sem_docente_nao_grava_e_destaca_o_campo(self):
        resposta = self.enviar_sem_docente()
        self.assertFalse(SolicitacoesOrientacao.objects.filter(sol_tcc=self.tcc).exists())
        self.assertContains(resposta, 'class="campo com-erro"', count=1)
        self.assertContains(resposta, ERRO_NO_CAMPO, count=1, html=True)
        self.assertContains(resposta, 'aria-invalid="true"', count=1)
        # A M-14 aparece só junto ao campo, não também no topo da página.
        self.assertContains(resposta, mensagens.M14_CAMPO_OBRIGATORIO, count=1)

    def test_volta_a_secao_orientacao(self):
        resposta = self.enviar_sem_docente()
        url, _ = resposta.redirect_chain[-1]
        self.assertIn("secao=orientacao", url)

    def test_abrir_a_secao_sem_envio_nao_mostra_erro(self):
        resposta = self.secao()
        self.assertNotContains(resposta, "com-erro")
        self.assertNotContains(resposta, mensagens.M14_CAMPO_OBRIGATORIO)

    def test_com_docente_continua_enviando(self):
        resposta = self.enviar()
        self.assertTrue(SolicitacoesOrientacao.objects.filter(sol_tcc=self.tcc).exists())
        self.assertNotContains(resposta, "com-erro")


class TrocaOrientadorObrigatorioTest(OrientadorObrigatorioTest):
    """Pedido de troca de orientador (CT-64-03), na mesma rota e na mesma lista."""

    def setUp(self):
        super().setUp()
        vincular_orientador(self.tcc, criar_docente_ativo())
