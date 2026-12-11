"""Hotfix v1.0.1 (relatório de usabilidade de 11/12/2026): o que é verificável no servidor.

UX-07 (aria-describedby e erro no login), UX-08 (ids únicos em Meu TCC), UX-11 (painel do aluno),
UX-12 (link da videochamada), UX-14 (ordem de validação do Primeiro acesso, dicas de formato) e
UX-15 (filtro da aba Alunos só com Status do TCC). Nenhum texto de mensagem muda.

[UX-07][UX-08][UX-11][UX-12][UX-14][UX-15][US-10][US-11][US-29]
"""

import re

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from sigtcc.apps.cadastro.choices import DescricaoTurma, StatusConta, StatusTCC, TipoEntrega
from sigtcc.apps.cadastro.forms import PrimeiroAcessoAlunoForm
from sigtcc.apps.cadastro.tests.apoio_acesso import criar_docente_ativo
from sigtcc.apps.cadastro.tests.apoio_tcc import cadastrar_entrega
from sigtcc.apps.cadastro.tests.apoio_turmas import (
    EC,
    TesteTurmas,
    criar_turma_de,
    matricular_aluno,
)
from sigtcc.apps.defesa.templatetags.defesa_tags import link_se_url


def _ids(html):
    return re.findall(r'\bid="([^"]+)"', html)


class TesteAcessibilidadeDosFormularios(TestCase):
    """UX-07: todo id citado em aria-describedby existe; erro no login destaca os campos."""

    def test_aria_describedby_aponta_para_ids_existentes(self):
        for rota in ("cadastro:primeiro_acesso_aluno", "cadastro:primeiro_acesso_email"):
            with self.subTest(rota=rota):
                html = self.client.get(reverse(rota)).content.decode()
                ids = set(_ids(html))
                citados = {
                    alvo
                    for lista in re.findall(r'aria-describedby="([^"]+)"', html)
                    for alvo in lista.split()
                }
                self.assertTrue(citados, "a tela deveria ter dicas associadas aos campos")
                self.assertTrue(citados <= ids, citados - ids)

    def test_erro_no_login_destaca_os_campos(self):
        resposta = self.client.post(reverse("cadastro:entrar"), {"credencial": "", "senha": ""})
        html = resposta.content.decode()
        self.assertEqual(html.count('class="campo com-erro"'), 2)
        self.assertEqual(html.count('aria-hidden="true">error</span>'), 1)

    def test_icones_decorativos_com_aria_hidden(self):
        html = self.client.get(reverse("cadastro:entrar")).content.decode()
        self.assertNotRegex(html, r'<span class="ms"(?![^>]*aria-hidden)')


class TesteDicasDeFormato(TestCase):
    """UX-14: dicas de formato antes de enviar, sem mudar as mensagens de erro."""

    def test_primeiro_acesso_aluno_tem_dicas(self):
        html = self.client.get(reverse("cadastro:primeiro_acesso_aluno")).content.decode()
        self.assertIn("10 dígitos numéricos, sem pontos ou espaços", html)
        self.assertIn("nome@uea.edu.br", html)
        self.assertIn('aria-hidden="true">*</span>', html)

    def test_primeiro_acesso_email_e_esqueci_senha_citam_as_24_horas(self):
        for rota in ("cadastro:primeiro_acesso_email", "cadastro:esqueci_senha"):
            html = self.client.get(reverse(rota)).content.decode()
            self.assertIn("link válido por 24 horas", html)

    def test_ordem_de_validacao_segue_a_ordem_dos_campos(self):
        """US-10, passo 6: com mais de um erro, só o do primeiro campo com problema aparece."""
        formulario = PrimeiroAcessoAlunoForm({"matricula": "1234567890", "email": "nao-eh-email"})
        self.assertFalse(formulario.is_valid())
        self.assertEqual(list(formulario.errors), ["matricula"])
        formulario = PrimeiroAcessoAlunoForm({"matricula": "123", "email": "nao-eh-email"})
        self.assertFalse(formulario.is_valid())
        self.assertEqual(list(formulario.errors), ["matricula"])


class TesteLinkDaVideochamada(SimpleTestCase):
    """UX-12: endereço http(s) vira link em nova aba; o resto sai como texto escapado."""

    def test_url_vira_link(self):
        html = str(link_se_url("https://meet.google.com/demo"))
        self.assertIn('href="https://meet.google.com/demo"', html)
        self.assertIn('target="_blank"', html)
        self.assertIn('rel="noopener noreferrer"', html)

    def test_rotulo_personalizado(self):
        self.assertIn(">Acessar sala</a>", str(link_se_url("https://x.com/a", "Acessar sala")))

    def test_texto_e_esquemas_perigosos_nao_viram_link(self):
        for valor in ("Sala 3", "javascript:alert(1)", "https://a.com/ b", "<b>x</b>"):
            self.assertNotIn("<a ", str(link_se_url(valor)))
        self.assertEqual(str(link_se_url("<b>x</b>")), "<b>x</b>")


class TesteTelasDoAluno(TesteTurmas):
    """UX-08, UX-11 e UX-15 sobre uma turma de TCC 2 com a entrega Versão Final."""

    def setUp(self):
        super().setUp()
        self.professor = criar_docente_ativo()
        self.turma = criar_turma_de(
            self.professor, descricao=DescricaoTurma.TCC_2, curso_nome=EC, identificador="ECP08_T01"
        )
        cadastrar_entrega(self.turma, tipo=TipoEntrega.VERSAO_FINAL)
        self.aluno = matricular_aluno(
            self.turma, status_tcc=StatusTCC.EM_ANDAMENTO, status_conta=StatusConta.ATIVA
        )
        self.pendente = matricular_aluno(
            self.turma,
            status_tcc=StatusTCC.SEM_PROPOSTA,
            status_conta=StatusConta.AGUARDANDO_ATIVACAO,
        )

    def test_meu_tcc_sem_ids_duplicados(self):
        """UX-08: o Link da Proposta e o Link da Versão Final têm ids diferentes."""
        self.client.force_login(self.aluno.alu)
        html = self.client.get(reverse("cadastro:meu_tcc", args=[self.turma.pk])).content.decode()
        ids = _ids(html)
        duplicados = {i for i in ids if ids.count(i) > 1}
        self.assertFalse(duplicados, duplicados)
        # O formulário da Versão Final usa prefixo de id próprio (UX-08).
        from sigtcc.apps.cadastro.views_tcc import _form_versao_final

        self.assertEqual(_form_versao_final(None)["link"].id_for_label, "id_vf_link")

    def test_meu_tcc_secoes_com_titulos_semanticos(self):
        self.client.force_login(self.aluno.alu)
        html = self.client.get(reverse("cadastro:meu_tcc", args=[self.turma.pk])).content.decode()
        self.assertNotIn('<div class="sec-tit', html)
        self.assertIn('<h3 class="sec-tit c-azul">Orientação</h3>', html)

    def test_painel_do_aluno_tem_trilha_e_um_botao_fechar(self):
        self.client.force_login(self.professor)
        url = reverse("cadastro:painel_aluno", args=[self.turma.pk, self.aluno.pk])
        html = self.client.get(url).content.decode()
        self.assertIn('aria-label="Você está em"', html)
        self.assertEqual(html.count("Fechar</a>"), 1)
        self.assertNotIn("arrow_back", html)

    def test_filtro_da_aba_alunos_so_com_status_do_tcc(self):
        """UX-15: as opções são os Status do TCC; Status da Conta não entra."""
        self.client.force_login(self.professor)
        resposta = self.client.get(reverse("cadastro:turma", args=[self.turma.pk]))
        opcoes = set(re.findall(r'<option value="([^"]*)">', resposta.content.decode()))
        self.assertEqual(
            opcoes - {""}, {StatusTCC.EM_ANDAMENTO.value, StatusTCC.SEM_PROPOSTA.value}
        )
        self.assertNotIn("Aguardando Ativação", opcoes)
        self.assertContains(resposta, "Importar alunos")
        self.assertContains(resposta, "data-busca-aluno")
