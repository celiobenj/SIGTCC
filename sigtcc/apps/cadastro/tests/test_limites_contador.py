"""Regressão do grupo E (DF-45-01 a 03, DF-19-01 e 02, DF-61-01 e 02, DF-62-01; CT-45-12, 15, 20,
CT-19-11, 14, CT-61-08, 11 e CT-62-05): contador "Caracteres restantes: N" e aviso de limite.

Decisão da equipe (Q-163; spec 006, FR-055): o campo mantém o maxlength, mostra o contador e, ao
chegar a 0, o contador fica em vermelho e a mensagem de limite aparece junto ao campo. O contador e
o aviso são do static/js/contador.js (conferência na tela na etapa 2C.4); aqui se confere o que o
servidor entrega (maxlength, data-contador, data-limite-msg com as constantes de mensagens.py e o
script) e que o servidor continua recusando o texto acima do limite com a mesma mensagem.

[US-19][US-45][RBN-CAD-10.3][RBN-CAD-11.1][RBN-CAD-11.2][FR-021][FR-024][FR-028][FR-055]
"""

from pathlib import Path

from django.contrib.staticfiles import finders
from django.utils.html import escape

from sigtcc.apps.cadastro import mensagens
from sigtcc.apps.cadastro.models import (
    ComentariosEncontro,
    CoorientadoresExternos,
    EncontroOrientacao,
)
from sigtcc.apps.cadastro.tests.apoio_orientacao import registrar_ata
from sigtcc.apps.cadastro.tests.test_us19_atas import AtasTestBase, dados
from sigtcc.apps.cadastro.tests.test_us45_coorientadores import CoorientadoresTestBase

SCRIPT = "js/contador.js"


def atributos(limite, mensagem):
    """Atributos que ligam o contador e o aviso a um campo."""
    return [f'maxlength="{limite}"', "data-contador", f'data-limite-msg="{escape(mensagem)}"']


class ContadorDasAtasTest(AtasTestBase):
    """Pauta e Metas (registro e edição) e Comentário. [US-19 E4][FR-055]"""

    def assertCampo(self, resposta, limite, mensagem):
        for atributo in atributos(limite, mensagem):
            self.assertContains(resposta, atributo)
        self.assertContains(resposta, SCRIPT)

    def test_registro_da_ata(self):
        self.como(self.aluno.alu)
        resposta = self.client.get(self.url("registrar_ata_aluno", self.turma.pk))
        self.assertCampo(resposta, 2000, mensagens.MO19_PAUTA)
        self.assertCampo(resposta, 2000, mensagens.MO19_METAS)

    def test_edicao_da_ata(self):
        ata = registrar_ata(self.tcc)
        self.como(self.orientador)
        resposta = self.client.get(self.url("editar_ata_docente", self.tcc.pk, ata.pk))
        self.assertCampo(resposta, 2000, mensagens.MO19_PAUTA)
        self.assertCampo(resposta, 2000, mensagens.MO19_METAS)

    def test_comentario(self):
        ata = registrar_ata(self.tcc)
        self.como(self.orientador)
        resposta = self.client.get(self.url("comentar_ata", self.tcc.pk, ata.pk))
        self.assertCampo(resposta, 1000, mensagens.MO19_COMENTARIO)

    def test_servidor_recusa_edicao_acima_do_limite(self):
        """CT-61-08 e CT-61-11: o POST acima do limite não grava e mostra a mesma MO-19."""
        ata = registrar_ata(self.tcc)
        self.como(self.orientador)
        url = self.url("editar_ata_docente", self.tcc.pk, ata.pk)
        resposta = self.client.post(url, dados(metas="x" * 2001))
        self.assertContains(resposta, mensagens.MO19_METAS)
        ata.refresh_from_db()
        self.assertNotEqual(ata.enc_metas, "x" * 2001)
        self.assertEqual(EncontroOrientacao.objects.count(), 1)

    def test_servidor_recusa_comentario_acima_do_limite(self):
        ata = registrar_ata(self.tcc)
        self.como(self.orientador)
        resposta = self.client.post(
            self.url("comentar_ata", self.tcc.pk, ata.pk), {"texto": "x" * 1001}
        )
        self.assertContains(resposta, mensagens.MO19_COMENTARIO)
        self.assertFalse(ComentariosEncontro.objects.exists())


class ContadorDoExternoTest(CoorientadoresTestBase):
    """Nome (150), E-mail (100) e Instituição (150) do coorientador externo. [US-45 E4][FR-055]"""

    def test_campos_com_contador_e_aviso(self):
        resposta = self.client.get(self.url("registrar_coorientador"))
        for limite, mensagem in (
            (150, mensagens.NOME_INVALIDO),
            (100, mensagens.MO29_EMAIL_LIMITE),
            (150, mensagens.INSTITUICAO_INVALIDA),
        ):
            for atributo in atributos(limite, mensagem):
                with self.subTest(mensagem=mensagem, atributo=atributo):
                    self.assertContains(resposta, atributo)
        self.assertContains(resposta, SCRIPT)

    def test_servidor_recusa_nome_acima_do_limite_sem_a_m14(self):
        """CT-45-12: a mensagem do limite, e não "campo obrigatório" junto."""
        resposta = self.externo(nome="A" * 151, follow=False)
        self.assertContains(resposta, mensagens.NOME_INVALIDO)
        self.assertNotContains(resposta, mensagens.M14_CAMPO_OBRIGATORIO)
        self.assertFalse(CoorientadoresExternos.objects.exists())

    def test_servidor_recusa_email_acima_do_limite(self):
        """CT-45-15."""
        email = "a" * 94 + "@uea.br"  # 101 caracteres
        self.assertEqual(len(email), 101)
        resposta = self.externo(email=email, follow=False)
        self.assertContains(resposta, mensagens.MO29_EMAIL_LIMITE)
        self.assertFalse(CoorientadoresExternos.objects.exists())

    def test_servidor_recusa_instituicao_acima_do_limite(self):
        """CT-45-20."""
        resposta = self.externo(instituicao="U" * 151, follow=False)
        self.assertContains(resposta, mensagens.INSTITUICAO_INVALIDA)
        self.assertFalse(CoorientadoresExternos.objects.exists())

    def test_no_limite_exato_grava(self):
        resposta = self.externo(nome="A" * 150, instituicao="U" * 150)
        self.assertNotContains(resposta, mensagens.NOME_INVALIDO)
        self.assertTrue(CoorientadoresExternos.objects.exists())


class ScriptDoContadorTest(AtasTestBase):
    """O contador.js lê o limite do maxlength e a mensagem do data-limite-msg. [FR-055]"""

    def test_script(self):
        script = Path(finders.find(SCRIPT)).read_text(encoding="utf-8")
        for trecho in ("maxlength", "data-limite-msg", "esgotado", "aria-live"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, script)
