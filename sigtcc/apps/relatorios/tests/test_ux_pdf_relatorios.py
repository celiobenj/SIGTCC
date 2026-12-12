"""Hotfix v1.0.1, UX-05: PDF dos relatórios com o cabeçalho institucional do modelo da Ata Final
(logos da UEA e da EST, três linhas centralizadas) e rodapé "Página X de Y"; CSV e XLSX seguem
sem cabeçalho. UX-01: a fusão de colunas de Artigos vale só para a tela.

[UX-05][UX-01][US-31][US-47][US-88][RBN-REL-02.2]
"""

import base64
from unittest import mock

from django.template.loader import render_to_string
from django.urls import reverse

from sigtcc.apps.cadastro.models import Cursos
from sigtcc.apps.relatorios import exportacao
from sigtcc.apps.relatorios.estrutura import Celula
from sigtcc.apps.relatorios.graficos_pdf import graficos_para_pdf
from sigtcc.apps.relatorios.tests.apoio_relatorios import TesteRelatorios, cenario_hostil


class TestePdfDosRelatorios(TesteRelatorios):
    """[UX-05]"""

    def setUp(self):
        super().setUp()
        self.coordenador = cenario_hostil()
        self.client.force_login(self.coordenador)

    def capturar(self, id, consulta):
        """Contexto e HTML que o PDF recebe, sem gerar o binário."""
        with mock.patch.object(exportacao.pdf, "gerar_pdf", return_value=b"%PDF-") as gerar:
            resposta = self.client.get(reverse("relatorios:exportar", args=[id, "pdf"]) + consulta)
        self.assertEqual(resposta.status_code, 200)
        template, contexto = gerar.call_args.args
        return contexto, render_to_string(template, contexto)

    def test_curso_especifico_no_cabecalho(self):
        curso = Cursos.objects.get(cur_nome=self.coordenador.docentes.doc_cur.cur_nome)
        contexto, html = self.capturar("producao-tccs", f"?curso={curso.pk}")
        self.assertEqual(
            contexto["cabecalho_linhas"],
            [
                "Universidade do Estado do Amazonas - UEA",
                "Escola Superior de Tecnologia - EST",
                f"Curso de {curso.cur_nome}",
            ],
        )
        self.assertIn("static/img/logo_uea.png", html)
        self.assertIn("static/img/logo_est.png", html)

    def test_todos_vira_nucomp(self):
        contexto, html = self.capturar("producao-tccs", "?curso=todos")
        self.assertEqual(contexto["cabecalho_linhas"][2], "Núcleo de Computação - NUCOMP")
        self.assertIn("Núcleo de Computação - NUCOMP", html)

    def test_titulo_filtros_geracao_e_rodape_paginado(self):
        _, html = self.capturar("producao-tccs", "?curso=todos")
        self.assertIn("<h1>Produção de TCCs</h1>", html)
        self.assertIn("Filtros:", html)
        self.assertIn("Gerado em", html)
        self.assertIn("<pdf:pagenumber/>", html)
        self.assertIn("<pdf:pagecount/>", html)

    def test_pdf_do_relatorio_tem_cartoes_e_barras(self):
        _, html = self.capturar("producao-tccs", "?curso=todos")
        self.assertIn('class="kpi"', html)
        self.assertNotIn("1px solid #555555", html)

    def test_celulas_quebram_link_longo(self):
        """Link ou DOI longo quebra dentro da célula, sem passar da borda da tabela."""
        _, html = self.capturar("artigos", "?curso=todos")
        self.assertIn("td.quebra { -pdf-word-wrap: CJK; }", html)
        self.assertNotIn(
            "text-align: left; -pdf-word-wrap",
            html,
        )
        # Só texto longo sem espaço quebra; palavras comuns não são partidas.
        longa = "https://doi.org/10.5753/" + "1234567890" * 3
        self.assertTrue(Celula(longa).sem_quebra_natural)
        self.assertFalse(Celula("Engenharia de Computação").sem_quebra_natural)
        self.assertFalse(Celula("Computação").sem_quebra_natural)

    def test_pdf_real_e_csv_sem_cabecalho_institucional(self):
        pdf = self.client.get(
            reverse("relatorios:exportar", args=["producao-tccs", "pdf"]) + "?curso=todos"
        )
        self.assertTrue(pdf.content.startswith(b"%PDF"))
        csv = self.client.get(
            reverse("relatorios:exportar", args=["producao-tccs", "csv"]) + "?curso=todos"
        )
        self.assertNotIn("Universidade do Estado do Amazonas", csv.content.decode("utf-8-sig"))


class TesteFusaoDeColunasDeArtigos(TesteRelatorios):
    """[UX-01][US-88]"""

    def test_tela_funde_e_arquivos_mantem_as_8_colunas(self):
        self.client.force_login(cenario_hostil())
        resposta = self.client.get(
            reverse("relatorios:relatorio", args=["artigos"]) + "?curso=todos"
        )
        relatorio = resposta.context["relatorio"]
        self.assertEqual(len(relatorio.colunas), 8)
        self.assertEqual(len(relatorio.grupos_tela), 6)
        html = resposta.content.decode()
        self.assertIn("Aluno e Orientador", html)
        self.assertNotIn('<th scope="col">Orientador</th>', html)
        csv = self.client.get(
            reverse("relatorios:exportar", args=["artigos", "csv"]) + "?curso=todos"
        )
        cabecalho = csv.content.decode("utf-8-sig").splitlines()
        self.assertTrue(
            any("Orientador;Veículo;Estrato Qualis/CAPES" in linha for linha in cabecalho)
        )


class TesteGraficosNoPdf(TesteRelatorios):
    """O PDF traz os mesmos gráficos do dashboard, desenhados em SVG. [UX-05]"""

    def test_converte_cada_tipo_de_grafico_em_svg(self):
        from types import SimpleNamespace

        from sigtcc.apps.relatorios import graficos

        itens = [("A", 3, "azul"), ("B", 1, "verde")]
        todos = [
            graficos.com_titulo(graficos.barras([("A", 3), ("B", 1)]), "Barras"),
            graficos.com_titulo(graficos.pizza(itens), "Pizza"),
            graficos.com_titulo(graficos.colunas(["X", "Y"], [4, 2]), "Colunas"),
            graficos.com_titulo(
                graficos.agrupado(
                    ["Ana Maria Souza"], [{"rotulo": "S", "valores": [2], "cor": "azul"}]
                ),
                "Agrupado",
            ),
        ]
        relatorio = SimpleNamespace(todos_os_graficos=lambda: todos)
        prontos = graficos_para_pdf(relatorio)
        self.assertEqual([g["titulo"] for g in prontos], ["Barras", "Pizza", "Colunas", "Agrupado"])
        # Cada gráfico vira uma imagem SVG embutida, com tamanho em pontos.
        for pronto in prontos:
            self.assertTrue(pronto["uri"].startswith("data:image/svg+xml;base64,"))
            self.assertGreater(pronto["largura"], 0)
            self.assertGreater(pronto["altura"], 0)
        svg = base64.b64decode(prontos[1]["uri"].split(",", 1)[1]).decode()
        self.assertIn("A: 3 (75,0%)", svg)
