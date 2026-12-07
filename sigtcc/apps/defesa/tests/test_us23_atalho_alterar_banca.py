"""DF-23-01 (CT-23-05): o "Alterar banca" tem o atalho "O Membro Externo não está na lista?
Cadastrar", como o agendamento, e volta com o membro recém-cadastrado no campo em foco.

[US-23][RBN-DEF-02.3][RBN-DEF-02.4][FR-010][FR-011]
"""

from datetime import timedelta
from urllib.parse import urlencode

from django.urls import reverse
from django.utils import timezone

from sigtcc.apps.cadastro.choices import Titulacao
from sigtcc.apps.cadastro.models import MembrosExternos
from sigtcc.apps.cadastro.tests.apoio_turmas import TesteTurmas
from sigtcc.apps.defesa import mensagens
from sigtcc.apps.defesa.tests.apoio_defesa import agendar_sessao_de, docente, tcc_apto


class TesteAtalhoDoExternoNoAlterarBanca(TesteTurmas):
    """Regressão do DF-23-01. [US-23][RBN-DEF-02.3][FR-010]"""

    def setUp(self):
        super().setUp()
        self.tcc, self.professor, self.orientador = tcc_apto()
        self.av1, self.av2, self.suplente = docente(), docente(), docente()
        self.sessao = agendar_sessao_de(
            self.tcc,
            self.orientador,
            {
                "primeiro_avaliador": self.av1,
                "segundo_avaliador": self.av2,
                "suplente": self.suplente,
            },
            data=(timezone.now() + timedelta(days=10)).date(),
        )
        self.url_banca = reverse("defesa:alterar_banca", args=[self.sessao.pk])
        self.client.force_login(self.orientador)

    def cadastrar_externo(self, voltar):
        """Cadastro rápido do Membro Externo com a volta ao Alterar banca."""
        cadastro = f"{reverse('cadastro:contas_membro_novo')}?{urlencode({'voltar': voltar})}"
        resposta = self.client.post(
            cadastro,
            {
                "nome": "Rita Externa Souza",
                "email": "rita.souza@ufam.edu.br",
                "titulacao": Titulacao.DOUTOR,
                "instituicao": "UFAM",
                "voltar": voltar,
            },
        )
        membro = MembrosExternos.objects.get(mem__usu_nome="Rita Externa Souza")
        return resposta, membro

    def test_link_do_cadastro_rapido_presente(self):
        resposta = self.client.get(self.url_banca)
        self.assertContains(resposta, mensagens.LINK_CADASTRAR_EXTERNO)
        self.assertContains(resposta, "data-cadastrar-externo")
        volta = urlencode({"voltar": self.url_banca})
        self.assertContains(resposta, f"{reverse('cadastro:contas_membro_novo')}?{volta}")

    def test_volta_com_o_membro_no_campo_e_os_demais_mantidos(self):
        voltar = (
            f"{self.url_banca}?primeiro_avaliador={self.av1.pk}&segundo_avaliador={self.av2.pk}"
            "&justificativa=Avaliador+em+licenca&campo=suplente"
        )
        resposta, membro = self.cadastrar_externo(voltar)
        self.assertRedirects(
            resposta, f"{voltar}&membro={membro.pk}", fetch_redirect_response=False
        )
        form = self.client.get(resposta.url).context["form"]
        self.assertEqual(form["suplente"].value(), membro.pk)
        self.assertEqual(form["primeiro_avaliador"].value(), str(self.av1.pk))
        self.assertEqual(form["segundo_avaliador"].value(), str(self.av2.pk))
        self.assertEqual(form["justificativa"].value(), "Avaliador em licenca")
        self.assertIn(membro.mem, form.fields["suplente"].queryset)

    def test_sem_volta_mostra_a_banca_atual(self):
        form = self.client.get(self.url_banca).context["form"]
        self.assertEqual(form["primeiro_avaliador"].value(), self.av1.pk)
        self.assertEqual(form["suplente"].value(), self.suplente.pk)

    def test_membro_que_nao_e_externo_e_ignorado(self):
        outro = docente()
        url = f"{self.url_banca}?membro={outro.pk}&campo=suplente"
        self.assertEqual(self.client.get(url).context["form"]["suplente"].value(), self.suplente.pk)
