"""DF-40-01 (CT-40-03): na tela Defesas, os atalhos Esta Semana, Este Mês e Próximos 30 Dias
preenchem Data Inicial e Data Final, como nos Relatórios; o Período Letivo continua sem datas
(FR-025); trocar de atalho descarta as datas do anterior. Relógio parado em 18/11/2026.

[US-40][RBN-DEF-01.5][FR-025]
"""

from datetime import date

from sigtcc.apps.cadastro.tests.apoio_acesso import criar_secretaria
from sigtcc.apps.cadastro.tests.apoio_turmas import EC, curso
from sigtcc.apps.defesa.tests.test_us40_lista_filtros_historico import TesteDefesasBase


class TesteAtalhoPreencheAsDatas(TesteDefesasBase):
    """Regressão do DF-40-01. [US-40][RBN-DEF-01.5][FR-025]"""

    def setUp(self):
        super().setUp()
        self.secretaria = criar_secretaria(curso=curso(EC))

    def datas(self, **filtros):
        resposta, sessoes = self.listadas(self.secretaria, **filtros)
        form = resposta.context["form"]
        return form["data_inicial"].value(), form["data_final"].value(), resposta, sessoes

    def test_atalhos_preenchem_as_datas(self):
        casos = {
            "esta_semana": ("2026-11-16", "2026-11-22"),
            "este_mes": ("2026-11-01", "2026-11-30"),
            "proximos_30_dias": ("2026-11-18", "2026-12-18"),
        }
        for atalho, esperado in casos.items():
            with self.subTest(atalho=atalho):
                inicial, final, resposta, _sessoes = self.datas(atalho=atalho)
                self.assertEqual((inicial, final), esperado)
                self.assertContains(resposta, f'value="{esperado[0]}"')
                self.assertContains(resposta, f'name="atalho_anterior" value="{atalho}"')

    def test_periodo_letivo_continua_sem_datas(self):
        inicial, final, _resposta, _sessoes = self.datas(atalho="periodo_letivo")
        self.assertFalse(inicial)
        self.assertFalse(final)

    def test_troca_de_atalho_descarta_as_datas_do_anterior(self):
        dentro, *_ = self.sessao(dia=date(2026, 11, 28))
        inicial, final, _resposta, sessoes = self.datas(
            atalho="este_mes",
            atalho_anterior="esta_semana",
            data_inicial="2026-11-16",
            data_final="2026-11-22",
        )
        self.assertEqual((inicial, final), ("2026-11-01", "2026-11-30"))
        self.assertIn(dentro, sessoes)

    def test_volta_ao_periodo_letivo_limpa_as_datas(self):
        inicial, final, _resposta, _sessoes = self.datas(
            atalho="periodo_letivo",
            atalho_anterior="este_mes",
            data_inicial="2026-11-01",
            data_final="2026-11-30",
        )
        self.assertFalse(inicial)
        self.assertFalse(final)

    def test_datas_digitadas_valem_como_intervalo(self):
        fora, *_ = self.sessao(dia=date(2026, 11, 28))
        inicial, final, _resposta, sessoes = self.datas(
            atalho="esta_semana",
            atalho_anterior="esta_semana",
            data_inicial="2026-11-10",
            data_final="2026-11-20",
        )
        self.assertEqual((inicial, final), ("2026-11-10", "2026-11-20"))
        self.assertNotIn(fora, sessoes)
