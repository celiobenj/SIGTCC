"""DF-21-01 (CT-21-21): a turma arquivada com o formulário Agendar aberto. O envio não grava e
mostra a MT25 ("Esta turma está arquivada e só pode ser consultada."), não a E2.

[US-21][RBN-DEF-01.1][RBN-CAD-04.5][FR-001][FR-006]
"""

from datetime import timedelta

from django.urls import reverse
from django.utils import timezone

from sigtcc.apps.cadastro import mensagens as mensagens_cadastro
from sigtcc.apps.cadastro.choices import StatusTurma
from sigtcc.apps.cadastro.models import Turmas
from sigtcc.apps.cadastro.tests.apoio_turmas import TesteTurmas
from sigtcc.apps.defesa import mensagens
from sigtcc.apps.defesa.choices import FormatoSessao
from sigtcc.apps.defesa.models import Defesas
from sigtcc.apps.defesa.tests.apoio_defesa import docente, tcc_apto

AGENDAR = reverse("defesa:agendar")


class TesteTurmaArquivadaNoEnvioDoAgendar(TesteTurmas):
    """Regressão do DF-21-01. [US-21][RBN-CAD-04.5]"""

    def setUp(self):
        super().setUp()
        self.tcc, self.professor, self.orientador = tcc_apto()
        self.av1, self.av2 = docente(), docente()
        self.client.force_login(self.orientador)

    def arquivar(self, tcc):
        Turmas.objects.filter(pk=tcc.tcc_tur_id).update(tur_status=StatusTurma.ARQUIVADA)

    def enviar(self, tcc, usuario=None):
        if usuario is not None:
            self.client.force_login(usuario)
        data = (timezone.now() + timedelta(days=10)).date().isoformat()
        return self.client.post(
            AGENDAR,
            {
                "tcc": tcc.pk,
                "data": data,
                "h_inicio": "14:00",
                "formato": FormatoSessao.PRESENCIAL,
                "local": "Laboratório LSI",
                "primeiro_avaliador": self.av1.pk,
                "segundo_avaliador": self.av2.pk,
            },
            follow=True,
        )

    def test_sem_outro_tcc_mostra_a_mt25(self):
        self.client.get(AGENDAR)  # formulário aberto antes do arquivamento
        self.arquivar(self.tcc)
        resposta = self.enviar(self.tcc)
        self.assertContains(resposta, mensagens_cadastro.MT25_TURMA_ARQUIVADA)
        self.assertNotContains(resposta, mensagens.NENHUM_TCC_DISPONIVEL)
        self.assertFalse(Defesas.objects.exists())

    def test_com_outro_tcc_elegivel_mostra_a_mt25(self):
        tcc_ativo, _professor, _orientador = tcc_apto(orientador=self.orientador)
        self.arquivar(self.tcc)
        resposta = self.enviar(self.tcc)
        self.assertContains(resposta, mensagens_cadastro.MT25_TURMA_ARQUIVADA)
        self.assertFalse(Defesas.objects.exists())
        self.assertTrue(
            Turmas.objects.filter(pk=tcc_ativo.tcc_tur_id, tur_status=StatusTurma.ATIVA).exists()
        )

    def test_quem_nao_agenda_o_tcc_nao_ve_a_mt25(self):
        self.arquivar(self.tcc)
        resposta = self.enviar(self.tcc, usuario=docente())
        self.assertNotContains(resposta, mensagens_cadastro.MT25_TURMA_ARQUIVADA)
        self.assertFalse(Defesas.objects.exists())
