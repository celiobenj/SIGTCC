# [Feat-07] Corrigir defeitos da execução de testes (DF-23-01, DF-21-01, DF-21-02, DF-40-01)

**Origem:** `bugfix/feat-07-correcoes-testes` -> **Destino:** `develop` (merge `--no-ff`, PGCS 6.4)

**Spec:** `specs/007-agendamento-banca/` (spec.md, quickstart).

**Responsável:** Maria Luiza Guimarães

### 1. Resumo da Alteração

Correção dos 4 defeitos do Agendamento e Banca encontrados na execução dos testes (etapa 2D do guia
`docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md`). Sem tabela, coluna ou migração. Nenhuma
mudança contraria a spec 007: a spec e o quickstart ganharam o detalhe de cada correção.

| Defeito | CT | Severidade | O que mudou |
|---|---|---|---|
| DF-23-01 | CT-23-05 | Média | "Alterar banca" ganha o atalho "O Membro Externo não está na lista? Cadastrar", como o agendamento |
| DF-21-01 | CT-21-21 | Baixa | Turma arquivada com o formulário Agendar aberto: o envio mostra a MT25, não "Nenhum TCC disponível" |
| DF-21-02 | CT-21-27 | Baixa | Botão "Agendar defesa" da tela Defesas só para quem agenda no curso |
| DF-40-01 | CT-40-03 | Baixa | Atalhos de período da tela Defesas preenchem Data Inicial e Data Final |

**DF-23-01.** O link existia só em `form_agendar.html`. O `form_alterar_banca.html` passa a ter o
mesmo link (o `banca.js`, já carregado, leva os campos preenchidos e o campo em foco ao cadastro
rápido). Na volta, a view usa o mesmo `_iniciais` do agendamento (o `membro` é conferido entre os
Membros Externos disponíveis, nunca aceito às cegas), e o `AlterarBancaForm` põe esses valores por
cima da banca atual. A Justificativa também volta preenchida. FR-010 e quickstart (passo i2).

**DF-21-01.** No envio, a lista de TCCs elegíveis é montada de novo e exclui os de turma arquivada;
a view parava em "Nenhum TCC disponível para agendamento" (ou na recusa do campo TCC, se houvesse
outros TCCs) antes de chegar ao tratamento de `TurmaArquivada`. Agora o envio confere antes se o
TCC escolhido é de turma arquivada e volta à tela de origem com "Esta turma está arquivada e só pode
ser consultada." (MT25), sem gravar. Só para quem agenda o TCC (`pode_agendar`), para não revelar
nada a outro docente. Caso de borda na spec e passo h2 do quickstart.

**DF-21-02.** O botão usava `tem_perfil(usuario, "orientador", "professor_disciplina")`, sem olhar o
curso. A nova `permissoes_defesa.agenda_em_algum_curso` aplica a regra do `pode_agendar`
(RBN-DEF-01.3) em turma ativa: orientação ativa em Engenharia de Computação, ou Professor da
Disciplina em Sistemas de Informação e Licenciatura em Computação. Não exige TCC "Apto para Defesa",
para a E2 da US-21 ("Nenhum TCC disponível para agendamento") continuar alcançável. FR-003 e
quickstart (passo a2). Observação: no `popular_demo`, Tânia é docente de Lic. Comp. sem turma (o
guia a chama de orientadora); ela também não vê o botão.

**DF-40-01.** O `FiltroPeriodoForm` só convertia o atalho em filtro, sem preencher as datas; os
Relatórios faziam isso num passo próprio. O `FiltroDefesasForm` (tela Defesas e agenda em PDF)
ganha a mesma regra dos Relatórios: atalho por datas preenche Data Inicial e Data Final com
`services_defesa.intervalo_do_atalho`; o campo oculto `atalho_anterior` descarta as datas quando o
atalho muda; o Período Letivo continua sem datas (FR-025); datas digitadas valem como intervalo. A
tela de Ouvintes e os Relatórios não mudam. FR-025 e quickstart (passo m2).

**Commits**

| Commit | Título |
|---|---|
| `36c6911` | fix(feat-07): incluir o cadastro rapido do externo no alterar banca |
| `0b0137c` | fix(feat-07): avisar turma arquivada no envio do agendamento |
| `80c0600` | fix(feat-07): mostrar agendar defesa so para quem agenda no curso |
| `3cb3a01` | fix(feat-07): preencher as datas pelos atalhos de periodo nas defesas |
| (este) | docs(feat-07): preparar o pr e o changelog da correcao dos testes |

### 2. Rastreabilidade com o Projeto

* **Feature Impactada:** Agendamento e Banca (spec 007), app `defesa`
* **Histórias de Usuário Atendidas:** US-21 (agendamento; RBN-DEF-01.1, RBN-DEF-01.3,
  RBN-CAD-04.5; FR-003), US-23 (banca; RBN-DEF-02.3, RBN-DEF-02.4; FR-010, FR-011) e US-40 (lista e
  filtros; RBN-DEF-01.5; FR-025)
* **Cartão no Trello:** (preencher)

### 3. Checklist Técnico da Equipe (Definition of Done)

- [x] O código foi aprovado na verificação completa do pre-commit (`pre-commit run --all-files`):
  isort, black e flake8 sem ocorrências.
- [x] Não há variáveis, imports ou trechos de código não utilizados (flake8 limpo).
- [x] Nenhuma migração criada ou alterada (`makemigrations --check`: "No changes detected").
- [x] Os arquivos `.env` e os diretórios `sigtcc/media/` e `staticfiles/` NÃO foram adicionados ao Git.
- [ ] A interface segue a paleta e os padrões de usabilidade da ISO/IEC 25010 (conferir na etapa
  2D.4: link do cadastro rápido no "Alterar banca", mensagem MT25, botão e datas dos atalhos).
- [ ] Não há quebras de layout ou erros no console do navegador (conferir na etapa 2D.4, em 360,
  768 e 1280 px).
- [x] Branch em dia com a `develop` (`3ed215b`; sem rebase necessário) em 07/12/2026.
- [x] `spec.md` e `quickstart.md` da spec 007 atualizados; o `tasks.md` não muda, porque as
  correções não geraram tarefas novas da feature.

**Testes automatizados:** `python manage.py test --noinput` em 07/12/2026: 1905 testes, 1886
passando, inclusive os 18 novos. As 19 falhas são do app `defesa` (`test_us30_agenda`,
`test_us30_ouvintes`, `test_us30_ocorrencias`, `test_us25_avaliacao`, `test_us26_assinatura`,
`test_minhas_bancas`, `test_visual_defesa` e `test_mensagens_documentos`), com a mesma lista na
`develop` (`3ed215b`) sem as mudanças deste PR: não vêm desta branch. Parecem depender da data
(sessões de teste em datas fixas já passadas) e ficam para a equipe decidir.

Testes novos (18):
- `test_us23_atalho_alterar_banca` (4): link presente com a volta ao "Alterar banca"; volta com o
  membro no Suplente e os avaliadores e a Justificativa mantidos; sem volta, a banca atual; membro
  que não é externo é ignorado.
- `test_us21_turma_arquivada_no_envio` (3): MT25 sem outro TCC e com outro TCC elegível, sem gravar;
  quem não agenda o TCC não vê a MT25.
- `test_us21_botao_agendar` (6): Orientador de Eng. Comp. vê (também sem TCC Apto); Professor da
  Disciplina de SI e de LIC vê; Orientador de SI e de LIC não vê; Professor de Eng. Comp. sem
  orientação não vê; só turma arquivada não vê.
- `test_us40_atalho_preenche_datas` (5): os três atalhos preenchem as datas; Período Letivo sem
  datas; troca de atalho descarta as datas; volta ao Período Letivo limpa as datas; datas digitadas
  valem como intervalo.

### 4. Evidência da Validação Manual (Critérios de Aceite das USs)

- [ ] DF-23-01: CT-23-05 reexecutado, OK
- [ ] DF-21-01: CT-21-21 reexecutado, OK
- [ ] DF-21-02: CT-21-27 reexecutado, OK
- [ ] DF-40-01: CT-40-03 reexecutado, OK

Marcar cada item depois da conferência na tela (etapa 2D.4).

### 5. Revisão por Pares (Peer Review)

* **Revisor Designado:** Leandra Matos
* **Parecer do Revisor:**

[ ] Aprovado integralmente para merge

[ ] Solicitação de ajustes (detalhar nos comentários)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
