"""DF-39-01 (CT-39-06), parte Turmas: filtro de Curso da Secretaria nas telas Turmas e Turmas
arquivadas (US-39), com o Curso Vinculado como valor inicial e a opção Todos; o Docente não vê o
filtro (US-39 E6). A Secretaria só abre as turmas do próprio curso (spec 004, FR-010 e Q9): as de
outro curso aparecem na lista sem link.

[US-39][US-07][RBN-CAD-14.1][FR-010][Q9]
"""

from django.urls import reverse

from sigtcc.apps.cadastro.choices import StatusTurma
from sigtcc.apps.cadastro.tests.apoio_acesso import criar_docente_ativo, criar_secretaria
from sigtcc.apps.cadastro.tests.apoio_turmas import EC, SI, TesteTurmas, criar_turma_de, curso

LISTA = reverse("cadastro:turmas")
ARQUIVADAS = reverse("cadastro:turmas_arquivadas")
FILTRO = 'name="curso"'


class FiltroDeCursoDaSecretariaTest(TesteTurmas):
    def setUp(self):
        super().setUp()
        self.da_si = criar_turma_de(criar_docente_ativo(), curso_nome=SI, identificador="SI_T01")
        self.da_ec = criar_turma_de(criar_docente_ativo(), curso_nome=EC, identificador="EC_T01")
        self.client.force_login(criar_secretaria(curso=curso(SI)))

    def link(self, turma):
        return f'href="{reverse("cadastro:turma", args=[turma.pk])}"'

    def test_valor_inicial_e_o_curso_vinculado(self):
        resposta = self.client.get(LISTA)
        self.assertContains(resposta, FILTRO)
        self.assertContains(
            resposta, f'<option value="{curso(SI).pk}" selected>{SI}</option>', html=True
        )
        self.assertContains(resposta, '<option value="todos">Todos</option>', html=True)
        self.assertContains(resposta, "SI_T01")
        self.assertNotContains(resposta, "EC_T01")

    def test_todos_mostra_os_tres_cursos_e_so_abre_o_proprio(self):
        resposta = self.client.get(LISTA, {"curso": "todos"})
        self.assertContains(resposta, "SI_T01")
        self.assertContains(resposta, "EC_T01")
        self.assertContains(resposta, self.link(self.da_si))
        self.assertNotContains(resposta, self.link(self.da_ec))

    def test_outro_curso_especifico(self):
        resposta = self.client.get(LISTA, {"curso": curso(EC).pk})
        self.assertContains(resposta, "EC_T01")
        self.assertNotContains(resposta, "SI_T01")

    def test_valor_invalido_volta_ao_curso_vinculado(self):
        resposta = self.client.get(LISTA, {"curso": "abc"})
        self.assertContains(resposta, "SI_T01")
        self.assertNotContains(resposta, "EC_T01")

    def test_turmas_arquivadas_tambem_filtram(self):
        for turma in (self.da_si, self.da_ec):
            turma.tur_status = StatusTurma.ARQUIVADA
            turma.save(update_fields=["tur_status"])
        resposta = self.client.get(ARQUIVADAS)
        self.assertContains(resposta, FILTRO)
        self.assertNotContains(resposta, "EC_T01")
        resposta = self.client.get(ARQUIVADAS, {"curso": "todos"})
        self.assertContains(resposta, "EC_T01")


class DocenteSemFiltroTest(TesteTurmas):
    def test_docente_nao_ve_o_filtro(self):
        professor = criar_docente_ativo()
        criar_turma_de(professor, curso_nome=SI, identificador="SI_T02")
        self.client.force_login(professor)
        for url in (LISTA, ARQUIVADAS):
            with self.subTest(url=url):
                self.assertNotContains(self.client.get(url), FILTRO)
        self.assertContains(self.client.get(LISTA, {"curso": "todos"}), "SI_T02")
