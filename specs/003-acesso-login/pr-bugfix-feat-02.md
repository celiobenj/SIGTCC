# [Feat-02] Corrigir defeitos da execução de testes (DF-12-01, DF-11-01)

**Origem:** `bugfix/feat-02-correcoes-testes` -> **Destino:** `develop` (merge `--no-ff`, PGCS 6.4)

**Spec:** `specs/003-acesso-login/` (spec.md, quickstart).

**Responsável:** Maria Luiza Guimarães

### 1. Resumo da Alteração

Correção dos 2 defeitos de Acesso e Login encontrados na execução dos testes (etapa 2F do guia
`docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md`). Sem tabela, coluna ou migração.

| Defeito | CT | Severidade | O que mudou |
|---|---|---|---|
| DF-12-01 | CT-12-10 | Baixa | A regra da senha aparece uma vez só (como erro) em Alterar senha e Redefinir senha |
| DF-11-01 | CT-11-01 | Baixa | Botão próprio de mostrar/ocultar a senha; o ícone nativo do navegador fica desligado |

**DF-12-01.** O parcial `includes/campo.html` mostrava a dica (`help_text`) e o erro do campo; na
Nova Senha, os dois são a mesma frase (REGRA_SENHA). Agora a dica some só quando repete um erro do
campo. Com outro erro (por exemplo, "Campo obrigatório"), a dica continua, porque ajuda a corrigir.
Vale para todas as telas que usam o parcial (inclusive a ativação). FR-004 e quickstart (passo n2).

**DF-11-01.** O "olho" vinha do navegador (só o Edge mostra o seu, e só enquanto se digita). Novo
widget `CampoSenha` (`sigtcc/apps/cadastro/widgets.py`), que estende o `PasswordInput`: o campo e um
botão com `aria-label` ("Mostrar senha"/"Ocultar senha"), `aria-pressed` e `aria-controls`. O botão
sai com `hidden` e o `sigtcc.js` o liga (sem JavaScript, fica o campo mascarado comum); ao enviar o
formulário, o campo volta a ser mascarado. O valor nunca volta ao HTML. Sem biblioteca nova. O
`sigtcc.css` desliga `::-ms-reveal` e `::-ms-clear`. Usado no login, na ativação, no Alterar senha,
no Redefinir senha e também no "Sua senha" da Gestão de Contas, que de outro modo ficaria sem
nenhum controle. Os textos do botão não existem nas US nem na matriz. FR-024 e quickstart (passo
b2).

**Commits**

| Commit | Título |
|---|---|
| `4a55e8a` | fix(feat-02): mostrar a regra da senha so uma vez com erro no campo |
| `53cef6a` | fix(feat-02): criar controle proprio de mostrar a senha |
| (este) | docs(feat-02): preparar o pr e o changelog da correcao dos testes |

### 2. Rastreabilidade com o Projeto

* **Feature Impactada:** Acesso e Login (spec 003), app `cadastro`
* **Histórias de Usuário Atendidas:** US-10 (ativação; RBN-CAD-06.3; FR-004), US-11 (login;
  FR-024) e US-12 (alterar e redefinir a senha; RBN-CAD-06.5; FR-012, FR-014)
* **Cartão no Trello:** (preencher)

### 3. Checklist Técnico da Equipe (Definition of Done)

- [x] O código foi aprovado na verificação completa do pre-commit (`pre-commit run --all-files`):
  isort, black e flake8 sem ocorrências.
- [x] Não há variáveis, imports ou trechos de código não utilizados (flake8 limpo).
- [x] Nenhuma migração criada ou alterada (`makemigrations --check`: "No changes detected").
- [x] Os arquivos `.env` e os diretórios `sigtcc/media/` e `staticfiles/` NÃO foram adicionados ao Git.
- [ ] A interface segue a paleta e os padrões de usabilidade da ISO/IEC 25010 (conferir na etapa
  2F.4: botão de olho nas telas de senha e a regra da senha uma vez só).
- [ ] Não há quebras de layout ou erros no console do navegador (conferir na etapa 2F.4, em 360,
  768 e 1280 px, no Chrome e no Edge).
- [x] Branch em dia com a `develop` (`3ed215b`; sem rebase necessário) em 07/12/2026.
- [x] `spec.md` e `quickstart.md` da spec 003 atualizados; o `tasks.md` não muda, porque as
  correções não geraram tarefas novas da feature.

**Testes automatizados:** `python manage.py test --noinput` em 07/12/2026: 1899 testes, 1880
passando, inclusive os 12 novos. As 19 falhas são do app `defesa` (`test_us30_agenda`,
`test_us30_ouvintes`, `test_us30_ocorrencias`, `test_us25_avaliacao`, `test_us26_assinatura`,
`test_minhas_bancas`, `test_visual_defesa` e `test_mensagens_documentos`), com a mesma lista na
`develop` (`3ed215b`) sem as mudanças deste PR: não vêm desta branch.

Testes novos (12):
- `test_us12_dica_sem_repeticao` (5): Alterar senha e Redefinir senha com a regra uma vez só; sem
  erro, a dica continua; no parcial, erro diferente mantém a dica e erro igual a esconde.
- `test_us11_mostrar_senha` (7): o widget tem o botão acessível, escondido sem JavaScript e sem o
  valor digitado; todos os campos de senha usam o widget; CSS desliga o ícone nativo e o script
  alterna; o botão aparece no login (1), na ativação (2), no Alterar senha (3) e no Redefinir senha
  (2).

### 4. Evidência da Validação Manual (Critérios de Aceite das USs)

- [ ] DF-12-01: CT-12-10 reexecutado, OK
- [ ] DF-11-01: CT-11-01 reexecutado, OK

Marcar cada item depois da conferência na tela (etapa 2F.4).

### 5. Revisão por Pares (Peer Review)

* **Revisor Designado:** Leandra Matos
* **Parecer do Revisor:**

[ ] Aprovado integralmente para merge

[ ] Solicitação de ajustes (detalhar nos comentários)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
