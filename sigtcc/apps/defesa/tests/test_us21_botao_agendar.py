"""DF-21-02 (CT-21-27): o botão "Agendar defesa" da tela Defesas só para quem agenda em algum
curso (RBN-DEF-01.3): Orientador com orientação ativa em Engenharia de Computação e Professor da
Disciplina em Sistemas de Informação e Licenciatura em Computação, em turma ativa. Não exige TCC
"Apto para Defesa" (a E2 da US-21 continua alcançável).

[US-21][RBN-DEF-01.3][FR-003]
"""

from django.urls import reverse

from sigtcc.apps.cadastro.choices import StatusTCC, StatusTurma
from sigtcc.apps.cadastro.models import TCCs, Turmas
from sigtcc.apps.cadastro.tests.apoio_turmas import EC, LC, SI, TesteTurmas, criar_turma_de
from sigtcc.apps.defesa.tests.apoio_defesa import docente, tcc_apto

DEFESAS = reverse("defesa:defesas")
FAB = '<a class="fab"'


class TesteBotaoAgendarDefesa(TesteTurmas):
    """Regressão do DF-21-02. [US-21][RBN-DEF-01.3][FR-003]"""

    def ve_o_botao(self, usuario):
        self.client.force_login(usuario)
        resposta = self.client.get(DEFESAS)
        self.assertEqual(resposta.status_code, 200)
        return FAB in resposta.content.decode()

    def test_orientador_de_engenharia_ve(self):
        _tcc, _professor, orientador = tcc_apto(EC)
        self.assertTrue(self.ve_o_botao(orientador))

    def test_orientador_de_engenharia_sem_tcc_apto_ve(self):
        tcc, _professor, orientador = tcc_apto(EC)
        TCCs.objects.filter(pk=tcc.pk).update(tcc_status=StatusTCC.EM_ANDAMENTO)
        self.assertTrue(self.ve_o_botao(orientador))

    def test_professor_da_disciplina_de_si_e_de_lic_ve(self):
        for curso in (SI, LC):
            with self.subTest(curso=curso):
                professor = docente(curso)
                criar_turma_de(professor, curso_nome=curso)
                self.assertTrue(self.ve_o_botao(professor))

    def test_orientador_de_si_e_de_lic_nao_ve(self):
        for curso in (SI, LC):
            with self.subTest(curso=curso):
                _tcc, _professor, orientador = tcc_apto(curso)
                self.assertFalse(self.ve_o_botao(orientador))

    def test_professor_da_disciplina_de_engenharia_sem_orientacao_nao_ve(self):
        _tcc, professor, _orientador = tcc_apto(EC)
        self.assertFalse(self.ve_o_botao(professor))

    def test_so_turma_arquivada_nao_ve(self):
        tcc, professor, orientador = tcc_apto(SI)
        Turmas.objects.filter(pk=tcc.tcc_tur_id).update(tur_status=StatusTurma.ARQUIVADA)
        self.assertFalse(self.ve_o_botao(professor))
        tcc_ec, _professor, orientador_ec = tcc_apto(EC)
        Turmas.objects.filter(pk=tcc_ec.tcc_tur_id).update(tur_status=StatusTurma.ARQUIVADA)
        self.assertFalse(self.ve_o_botao(orientador_ec))
