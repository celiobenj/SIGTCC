"""Regressão do DF-45-04 (CT-45-22): a MO-25 do coorientador externo reaproveitado era gravada,
mas ficava no topo da página enquanto o secao.js rolava a aba Meu TCC até a seção Orientação.

Agora as mensagens levam data-mensagem e o secao.js as coloca no início da seção antes de rolar.
O movimento é JavaScript (conferência manual da etapa 2C.4); aqui se confere o que o servidor
entrega: a volta à seção, a MO-25 marcada e o script carregado.

[US-45][RBN-CAD-10.3][FR-028][FR-042][Q13]
"""

from pathlib import Path

from django.contrib.staticfiles import finders

from sigtcc.apps.cadastro import mensagens
from sigtcc.apps.cadastro.tests.apoio_orientacao import criar_externo
from sigtcc.apps.cadastro.tests.test_us45_coorientadores import CoorientadoresTestBase

MO25_MARCADA = (
    '<div class="alerta info" role="status" data-mensagem>'
    '<span class="ms" aria-hidden="true">info</span>'
    f'<span class="texto">{mensagens.MO25_EXTERNO_REAPROVEITADO}</span></div>'
)


class MO25VisivelTest(CoorientadoresTestBase):
    """E-mail de coorientador externo já cadastrado em outro TCC (Q13)."""

    def setUp(self):
        super().setUp()
        criar_externo(nome="Nome Original", email="pesq@ufam.edu.br", instituicao="UFAM")

    def test_volta_a_secao_com_a_mo25_marcada(self):
        resposta = self.externo(nome="Outro Nome", email="pesq@ufam.edu.br")
        url, _ = resposta.redirect_chain[-1]
        self.assertIn("secao=orientacao", url)
        self.assertContains(resposta, MO25_MARCADA, count=1, html=True)
        self.assertContains(resposta, "js/secao.js")

    def test_secao_js_leva_as_mensagens_para_a_secao(self):
        script = Path(finders.find("js/secao.js")).read_text(encoding="utf-8")
        self.assertIn("[data-mensagem]", script)
        self.assertIn("insertBefore", script)
