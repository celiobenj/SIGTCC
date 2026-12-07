# [Feat-04] Corrigir defeitos da execução de testes (DF-54-01, DF-06-01)

**Origem:** `bugfix/feat-04-correcoes-testes` -> **Destino:** `develop` (merge `--no-ff`, PGCS 6.4)

**Spec:** `specs/002-gestao-contas/` (spec.md, contracts, quickstart)

**Responsável:** Julia Cohen

### 1. Resumo da Alteração

Análise dos dois defeitos da execução de testes de sistema atribuídos à feat-04 (Gestão de
Contas). Nenhum dos dois pediu mudança de código: os dois comportamentos já seguem a spec 002 e a
US-06. O PR acrescenta os testes de regressão que faltavam, para os dois casos ficarem cobertos.
Sem mudança de comportamento, sem tabela, coluna ou migração.

| Defeito | CT | Conclusão | O que entra |
|---|---|---|---|
| DF-54-01 (Alta) | CT-54-10 | Não reproduzido | Teste da troca de e-mail da Secretaria pelo Coordenador |
| DF-06-01 (Média) | CT-06-17 | Não é defeito (triagem aprovada por Leandra Matos) | Teste da validade dos membros externos no cancelamento |

**DF-54-01 (CT-54-10).** O relato: o Coordenador de LC altera o E-mail Institucional da
Secretaria de LC com "Sua senha" errada, e o sistema grava e mostra "Dados atualizados".

- No código, a Secretaria usa a mesma conferência de Docente e Membro Externo: o `SecretariaForm`
  herda "Sua senha" de `_ComEmailDoGestor`, a view `secretaria_editar` usa `edicao=True`, e
  `services_contas.alterar_secretaria` chama `_conferir_email_e_senha` quando o e-mail muda, antes
  de gravar. Essa conferência existe desde a v0.2.0.
- Reproduzido com os dados do `popular_demo`, em banco separado e com login pelo formulário
  (Sérgio Dantas, Coordenador de LC; e-mail novo `ct5410@uea.edu.br`; senha `Errada@123`): a tela
  mostra "Senha incorreta" (MC-11) e o e-mail continua o antigo.
- Hipótese: com a senha certa, a mensagem é a MC-12, "Dados atualizados. Enviamos um link de
  confirmação para o novo e-mail", e os outros campos são gravados na hora. O campo "Sua senha"
  tem `autocomplete="current-password"`, e o navegador pode ter preenchido a senha salva do
  Coordenador.

**DF-06-01 (CT-06-17).** O relato: ao cancelar a sessão, os membros externos da banca ficam com
validades diferentes. Isso é o que a US-06 pede:

- fluxo C: com duas ou mais bancas, vale a defesa mais distante mais 7 dias;
- fluxo D: a sessão Realizada continua contando;
- fluxo F: a sessão Cancelada é ignorada e, sem outra sessão válida, a conta expira 7 dias depois
  do cancelamento.

Essa regra está em `services_contas._validade_pelas_bancas`. O `cancelar()` de
`defesa/services_defesa.py` chama `recalcular_validade` para cada membro da banca.

**Commits**

| Commit | Título |
|---|---|
| `74a90ab` | docs(feat-04): adicionar guia de correcao dos testes |
| `d7b3b64` | test(feat-04): cobrir a troca de e-mail da secretaria pelo gestor |
| `f3c9520` | test(feat-04): cobrir a validade dos membros no cancelamento |
| (este) | docs(feat-04): preparar o pr e o changelog da correcao dos testes |

### 2. Rastreabilidade com o Projeto

* **Feature Impactada:** Feature 04 – Gestão de Contas (spec 002)
* **Histórias de Usuário Atendidas:** US-03 (alteração da Secretaria, A5; RBN-CAD-02.2; FR-008)
  e US-06 (validade do Membro Externo, fluxos C, D e F; RBN-CAD-03.3)
* **Cartão no Trello:** (preencher)

### 3. Checklist Técnico da Equipe (Definition of Done)

- [x] Lint aprovado: `pre-commit` (isort, black `--line-length 100`, flake8 `--max-line-length 100`)
  nos arquivos alterados, sem ocorrências.
- [x] Não há variáveis, imports ou trechos de código não utilizados (flake8 limpo).
- [x] Nenhuma migração criada ou alterada.
- [x] Os arquivos `.env` e os diretórios `sigtcc/media/` e `staticfiles/` NÃO foram adicionados ao Git.
- [x] Sem mudança de interface (só testes e documentação).
- [ ] Rodar a etapa 2A.5 do guia antes do push: rebase na `develop`, `python manage.py test`,
  `pre-commit run --all-files` e `makemigrations --check`.

**Testes automatizados:** `python manage.py test sigtcc.apps.cadastro --noinput` em 07/12/2026:
1145 testes, todos passando, antes do teste do DF-06-01; os 28 testes de `test_us06_validade.py`
passam com o teste novo. Testes novos:
- `test_us03_secretarias.TrocaDeEmailDaSecretariaTest` (4): senha errada com e-mail novo não grava
  e mostra "Senha incorreta"; senha certa grava os outros campos e envia o link de confirmação
  (MC-12); sem trocar o e-mail, a senha não é pedida; o formulário de alteração tem "Sua senha".
- `test_us06_validade.CancelamentoPelaDefesaTest` (1): cancelamento pelo serviço da Defesa em
  10/12/2026; o membro só na sessão cancelada fica com a validade 17/12/2026 (cancelamento + 7), e
  o membro também numa sessão de 15/01/2027 fica com 22/01/2027 (essa data + 7).

### 4. Evidência da Validação Manual (Critérios de Aceite das USs)

- [x] DF-54-01: CT-54-10 reexecutado com os dados do `popular_demo` (banco separado), OK: "Senha
  incorreta" e o e-mail não muda. Falta refazer na tela, digitando a senha sem deixar o navegador
  preencher (etapa 2A.4).
- [x] DF-06-01: CT-06-17 reexecutado pelo teste automatizado, OK: as validades seguem a US-06,
  fluxos C e F. O CT-06-17 deve ser revisto com essa regra.

**Planilha de defeitos:** DF-54-01 "Não reproduzido"; DF-06-01 "Não é defeito".

### 5. Revisão por Pares (Peer Review)

* **Revisor Designado:** Leandra Matos
* **Parecer do Revisor:**

[ ] Aprovado integralmente para merge

[ ] Solicitação de ajustes (detalhar nos comentários)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
