"""Hotfix v1.0.1, UX-04 e UX-11: Relatórios como subitens do menu lateral por perfil, tela
/relatorios/ com cartões e item ativo do menu por prefixo de rota.

[UX-04][UX-11][US-31][US-47][US-48][RBN-REL-01.1]
"""

from django.test import SimpleTestCase
from django.urls import reverse

from sigtcc.apps.cadastro.contexto import _ativo
from sigtcc.apps.cadastro.tests.apoio_contas import coordenador_de, docente_de, secretaria_de
from sigtcc.apps.cadastro.tests.apoio_turmas import EC, criar_turma_de
from sigtcc.apps.relatorios.tests.apoio_relatorios import TesteRelatorios


class TesteMenuDeRelatorios(TesteRelatorios):
    """Subitens de Gestão > Relatórios por perfil. [UX-04]"""

    def subitens(self, usuario):
        self.client.force_login(usuario)
        resposta = self.client.get(reverse("relatorios:lista"))
        self.assertEqual(resposta.status_code, 200)
        item = next(i for i in resposta.context["menu_itens"] if i["rotulo"] == "Relatórios")
        return resposta, [s["rotulo"] for s in item["subitens"]]

    def test_coordenador_ve_10_subitens(self):
        _, nomes = self.subitens(coordenador_de(EC))
        self.assertEqual(len(nomes), 10)
        self.assertIn("Painel de atividades por docente", nomes)

    def test_secretaria_ve_6_subitens(self):
        _, nomes = self.subitens(secretaria_de(EC))
        self.assertEqual(len(nomes), 6)
        self.assertNotIn("Produção de TCCs", nomes)

    def test_professor_da_disciplina_ve_5_subitens(self):
        docente = docente_de(EC)
        criar_turma_de(docente)
        _, nomes = self.subitens(docente)
        self.assertEqual(len(nomes), 5)

    def test_docente_comum_ve_1_subitem(self):
        _, nomes = self.subitens(docente_de(EC))
        self.assertEqual(nomes, ["Painel de atividades por docente"])

    def test_tela_sem_selecao_tem_titulo_literal_e_cartoes_sem_segunda_coluna(self):
        resposta, nomes = self.subitens(coordenador_de(EC))
        html = resposta.content.decode()
        self.assertIn("Selecione um relatório na lista", html)
        self.assertNotIn('class="rel-menu"', html)
        self.assertEqual(html.count('class="rel-card"'), len(nomes))

    def test_subitem_ativo_por_prefixo_e_grupo_aberto(self):
        self.client.force_login(coordenador_de(EC))
        resposta = self.client.get(
            reverse("relatorios:relatorio", args=["artigos"]) + "?curso=todos"
        )
        html = resposta.content.decode()
        self.assertIn('<details class="dr-grupo" open>', html)
        self.assertIn(
            'class="dr-subitem ativo" href="/relatorios/artigos/" aria-current="page"', html
        )
        self.assertNotIn('class="rel-menu"', html)

    def test_grupo_recolhido_fora_de_relatorios(self):
        self.client.force_login(coordenador_de(EC))
        html = self.client.get(reverse("cadastro:contas_docentes")).content.decode()
        self.assertIn('<details class="dr-grupo">', html)


class TesteItemAtivoPorPrefixo(SimpleTestCase):
    """O item pai continua destacado nas rotas filhas. [UX-11]"""

    def test_rotas_filhas(self):
        self.assertTrue(_ativo("/defesas/2/avaliacao/", "/defesas/"))
        self.assertTrue(_ativo("/cadastros/membros-externos/novo/", "/cadastros/membros-externos/"))
        self.assertTrue(_ativo("/turmas/3/meu-tcc/", "/minhas-turmas/", ("/turmas/",)))
        self.assertTrue(_ativo("/relatorios/artigos/", "/relatorios/"))

    def test_rotas_de_outro_item(self):
        self.assertFalse(_ativo("/minhas-bancas/", "/defesas/"))
        self.assertFalse(_ativo("/orientacoes/", "/defesas/"))
