"""Regressão do DF-18-01 e do DF-18-02 (CT-18-03 e CT-18-04): alerta de mais de 5 orientandos
na tela Orientações, ao aceitar um novo pedido (spec 006, Clarifications de 2026-12-07; Q-162).

O alerta não bloqueia o aceite (RBN-CAD-11.3; US-18 E6) e usa a mesma conta da listagem de
docentes: orientações 'Ativa' em turmas de TCC 1 e de TCC 2 (services_contas.LIMITE_ORIENTANDOS).

[US-18][RBN-CAD-11.3][RBN-CAD-10.2][FR-009][FR-010][FR-054]
"""

from django.urls import reverse

from sigtcc.apps.cadastro import mensagens
from sigtcc.apps.cadastro.choices import StatusConta, StatusOrientacao, StatusTCC
from sigtcc.apps.cadastro.models import Orientacoes
from sigtcc.apps.cadastro.services_contas import LIMITE_ORIENTANDOS
from sigtcc.apps.cadastro.tests.apoio_acesso import criar_docente_ativo
from sigtcc.apps.cadastro.tests.apoio_orientacao import (
    criar_convite,
    criar_pedido,
    vincular_orientador,
)
from sigtcc.apps.cadastro.tests.apoio_turmas import (
    SI,
    TesteTurmas,
    criar_turma_de,
    matricular_aluno,
    tcc_de,
)


class AlertaDeOrientandosTest(TesteTurmas):
    """Docente com N orientandos ativos e um pedido de orientação pendente."""

    def setUp(self):
        super().setUp()
        professor = criar_docente_ativo()
        self.turma = criar_turma_de(professor, curso_nome=SI)
        self.docente = criar_docente_ativo()
        self.client.force_login(self.docente)

    def _tcc(self):
        aluno = matricular_aluno(
            self.turma, status_tcc=StatusTCC.EM_ANDAMENTO, status_conta=StatusConta.ATIVA
        )
        return tcc_de(aluno, self.turma)

    def _orientandos(self, quantidade):
        for _ in range(quantidade):
            vincular_orientador(self._tcc(), self.docente)

    def _alerta(self, total):
        return mensagens.MO28_ALERTA_ORIENTANDOS.format(total=total, limite=LIMITE_ORIENTANDOS)

    def _aviso_aceite(self, total):
        return mensagens.MO28_ACEITE_ACIMA_DO_LIMITE.format(total=total, limite=LIMITE_ORIENTANDOS)

    def _aceitar(self, pedido):
        url = reverse("cadastro:aceitar_solicitacao", args=[pedido.pk])
        return self.client.post(url, follow=True)

    def test_com_4_orientandos_sem_alerta(self):
        """4 orientandos: aceitar leva a 5, dentro da recomendação; nenhum alerta."""
        self._orientandos(4)
        pedido = criar_pedido(self._tcc(), self.docente)
        tela = self.client.get(reverse("cadastro:orientacoes"))
        self.assertNotContains(tela, 'class="alerta aviso"')
        resposta = self._aceitar(pedido)
        self.assertContains(resposta, mensagens.MO15_PEDIDO_ACEITO)
        self.assertNotContains(resposta, self._aviso_aceite(5))

    def test_com_5_orientandos_alerta_antes_de_aceitar(self):
        """CT-18-03: 5 orientandos e um pedido pendente: a seção de pedidos mostra o alerta."""
        self._orientandos(5)
        criar_pedido(self._tcc(), self.docente)
        tela = self.client.get(reverse("cadastro:orientacoes"))
        self.assertContains(tela, 'class="alerta aviso"', count=1)
        self.assertContains(tela, self._alerta(5))

    def test_com_5_orientandos_aceite_nao_bloqueado_e_avisa(self):
        """CT-18-04: o aceite do 6º grava o vínculo e avisa que passou da recomendação."""
        self._orientandos(5)
        tcc = self._tcc()
        pedido = criar_pedido(tcc, self.docente)
        resposta = self._aceitar(pedido)
        self.assertContains(resposta, mensagens.MO15_PEDIDO_ACEITO)
        self.assertContains(resposta, self._aviso_aceite(6))
        self.assertTrue(
            Orientacoes.objects.filter(
                ori_tcc=tcc, ori_doc_id=self.docente.pk, ori_status=StatusOrientacao.ATIVA
            ).exists()
        )

    def test_sem_pedido_pendente_sem_alerta(self):
        """Sem pedido para decidir, a seção não mostra o alerta (só a MO-24)."""
        self._orientandos(6)
        tela = self.client.get(reverse("cadastro:orientacoes"))
        self.assertNotContains(tela, 'class="alerta aviso"')
        self.assertContains(tela, mensagens.MO24_SEM_PEDIDOS)

    def test_orientacao_encerrada_nao_conta(self):
        """Só as orientações 'Ativa' entram na conta, como na listagem de docentes."""
        self._orientandos(5)
        Orientacoes.objects.filter(ori_doc_id=self.docente.pk).order_by("pk").first().delete()
        criar_pedido(self._tcc(), self.docente)
        tela = self.client.get(reverse("cadastro:orientacoes"))
        self.assertNotContains(tela, 'class="alerta aviso"')

    def test_convite_de_coorientacao_nao_avisa(self):
        """Coorientação não conta como orientando: aceitar convite não mostra o aviso."""
        self._orientandos(6)
        tcc = self._tcc()
        vincular_orientador(tcc, criar_docente_ativo())
        convite = criar_convite(tcc, self.docente)
        resposta = self._aceitar(convite)
        self.assertContains(resposta, mensagens.CONVITE_ACEITO)
        self.assertNotContains(resposta, self._aviso_aceite(6))
        self.assertNotContains(resposta, self._aviso_aceite(7))
