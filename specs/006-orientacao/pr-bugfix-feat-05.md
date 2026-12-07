# [Feat-05] Corrigir defeitos da execução de testes (DF-18-01, DF-18-02, DF-62-02, DF-17-01, DF-64-01, DF-45-01 a 04, DF-19-01, 02, DF-61-01, 02, DF-62-01)

**Origem:** `bugfix/feat-05-correcoes-testes` -> **Destino:** `develop` (merge `--no-ff`, PGCS 6.4)

**Spec:** `specs/006-orientacao/` (spec.md, quickstart). O guia de correções cita a spec 005, mas os
14 defeitos são da Orientação, Atas e Publicações (US-17, US-18, US-19 e US-45), que estão na spec
006.

**Nome da feature:** a branch, os commits e o título usam `feat-05`, como o guia e a planilha
EXEC 5. Pelo PGCS, Orientação, Atas e Publicações é a feature 06.

**Responsável:** Maria Luiza Guimarães

### 1. Resumo da Alteração

Correção dos 14 defeitos da planilha EXEC 5, em 5 grupos (etapa 2C do guia
`docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md`). Sem tabela, coluna ou migração. Duas
mudanças de comportamento foram decididas pela equipe e registradas na spec 006 e em
`docs/questoes-a-rever.md` para a PO confirmar (Q-162 e Q-163).

| Grupo | Defeito | CT | Severidade | O que mudou |
|---|---|---|---|---|
| A | DF-18-01, DF-18-02 | CT-18-03, 04 | Média | Alerta de 5 ou mais orientandos na tela Orientações, antes e depois do aceite, sem bloquear |
| B | DF-62-02 | — | Média | Comentário longo sem espaços fica dentro do card da ata |
| C | DF-17-01, DF-64-01 | CT-17-04, 64-03 | Baixa | "Enviar pedido" sem orientador mostra a M-14 junto à lista, com o campo destacado |
| D | DF-45-04 | CT-45-22 | Baixa | Mensagens (como a MO-25) aparecem no início da seção aberta, não fora da tela |
| E | DF-45-01 a 03, DF-19-01, 02, DF-61-01, 02, DF-62-01 | CT-45-12, 15, 20, CT-19-11, 14, CT-61-08, 11, CT-62-05 | Baixa | Contador vermelho no limite e mensagem de limite junto ao campo |

**Grupo A (DF-18-01, DF-18-02).** A US-18 E6 e a RBN-CAD-11.3 só previam o alerta na listagem de
docentes (Coordenador e Secretaria), que já existia. Decisão de Maria Luiza Guimarães (Q-162): a
tela Orientações do docente também avisa. Com 5 ou mais orientandos ativos (TCC 1 + TCC 2, a mesma
conta da listagem, por `services_contas.quantidade_de_orientandos`) e um pedido pendente, a seção
"Pedidos de orientação" mostra o alerta; ao aceitar o pedido que passa de 5, um aviso aparece depois
da MO-15. Textos provisórios na MO-28; FR-054 e cenário 18 da User Story 2.

**Grupo B (DF-62-02).** O texto do comentário é item flex do `.alerta` e, com `min-width: auto`,
não encolhia abaixo da maior palavra. A classe `.comentario` ganha `min-width: 0`,
`overflow-wrap: anywhere` e `white-space: pre-line` (mantém os parágrafos); Pauta e Metas recebem a
mesma quebra. Regras restritas à tela de atas.

**Grupo C (DF-17-01, DF-64-01).** O pedido e a troca usam a mesma rota, que gravava a M-14 só no
topo da página: a lista é um `<select>` sem formulário Django e nunca recebia o destaque de erro.
Agora a view volta com `erro=docente`, e a seção mostra o campo com `.campo.com-erro`, `.msg-erro`,
`aria-invalid` e `aria-describedby`, como o `includes/campo.html`. Caso de borda na spec 006.

**Grupo D (DF-45-04).** O guia dizia que a MO-25 não era usada, mas ela é exibida desde 24/10. A
causa era outra: depois de salvar, o `secao.js` rolava a aba Meu TCC até a seção Orientação, e a
mensagem ficava no topo, fora da tela (confirmado por quem executou o CT-45-22). As mensagens
ganham `data-mensagem`, e o `secao.js` as leva para o início da seção antes de rolar. Vale também
para as outras mensagens de quem volta às seções Orientação, Atas e Publicação.

**Grupo E (limites de caracteres).** O `maxlength` impedia digitar além do limite, então o cenário
"informa 1.001 caracteres e salva → mensagem" da US nunca acontecia na tela. Decisão de Julia Cohen
(Q-163): o campo mantém o `maxlength`, mostra "Caracteres restantes: N" e, no 0, o contador fica
vermelho e a mensagem de limite aparece junto ao campo; o servidor continua recusando com a mesma
mensagem.

- Um só componente: o `static/js/contador.js` existente lê o limite do `maxlength` e a mensagem do
  `data-limite-msg`, preenchido pelo formulário com as constantes de `mensagens.py`, e anuncia o
  aviso com `aria-live="polite"`. Campos sem `data-limite-msg` (Resumo da US-13, Ocorrências da
  defesa) mantêm só o contador.
- Campos: Pauta e Metas (2.000, registro e edição) e Comentário (1.000), com a MO-19; Nome (150),
  E-mail (100) e Instituição (150) do coorientador externo, com as mensagens da spec 002 e a MO-29
  (nova, provisória) no E-mail.
- Correção no servidor: com mais de 150 caracteres, o Nome do externo mostrava a mensagem padrão
  do Django somada à M-14 ("campo obrigatório"). Agora mostra só a mensagem do limite.
- A US-19 e a US-45 foram ajustadas na cópia de `docs/fonte/` (o ajuste no Drive é da PO, Q-163).
  As "US-61" e "US-62" do guia não existem na v3.4: os CT-61 e CT-62 são da edição e do comentário
  da ata, na US-19.

**Commits**

| Commit | Título |
|---|---|
| `fe7de2f` | fix(feat-05): alertar docente com 5 ou mais orientandos ao aceitar |
| `34032ab` | fix(feat-05): quebrar comentario longo no card da ata |
| `6a111cd` | fix(feat-05): destacar orientador obrigatorio no pedido |
| `f946740` | fix(feat-05): mostrar mensagens na secao aberta do meu tcc |
| `72526f7` | docs(feat-05): registrar contador e aviso de limite dos campos |
| `aead787` | fix(feat-05): avisar limite de caracteres junto ao campo |
| (este) | docs(feat-05): preparar o pr e o changelog da correcao dos testes |

### 2. Rastreabilidade com o Projeto

* **Feature Impactada:** Orientação, Atas e Publicações (spec 006), app `cadastro`
* **Histórias de Usuário Atendidas:** US-17 (pedido e troca de orientador; RBN-CAD-10.1,
  RBN-CAD-10.6; FR-001), US-18 (alerta de orientandos; RBN-CAD-11.3; FR-054), US-19 (atas e
  comentários; RBN-CAD-11.1, RBN-CAD-11.2; FR-021, FR-024, FR-055) e US-45 (coorientador externo;
  RBN-CAD-10.3; FR-028, FR-055)
* **Questões para a PO:** Q-162 (alerta na tela Orientações, MO-28) e Q-163 (contador e aviso de
  limite, MO-29; ajuste da US-19 e da US-45 no Drive)
* **Cartão no Trello:** (preencher)

### 3. Checklist Técnico da Equipe (Definition of Done)

- [x] O código foi aprovado na verificação completa do pre-commit (`pre-commit run --all-files`):
  isort, black e flake8 sem ocorrências.
- [x] Não há variáveis, imports ou trechos de código não utilizados (flake8 limpo).
- [x] Nenhuma migração criada ou alterada (`makemigrations --check`: "No changes detected").
- [x] Os arquivos `.env` e os diretórios `sigtcc/media/` e `staticfiles/` NÃO foram adicionados ao Git.
- [ ] A interface segue a paleta e os padrões de usabilidade da ISO/IEC 25010 (conferir na etapa
  2C.4: alerta amarelo, campo com erro, contador vermelho e mensagens dentro da seção).
- [ ] Não há quebras de layout ou erros no console do navegador (conferir na etapa 2C.4, em 360,
  768 e 1280 px).
- [x] Branch em dia com a `develop` (`3ed215b`; rebase sem mudanças) em 07/12/2026.
- [x] `spec.md` e `quickstart.md` da spec 006 atualizados; o `tasks.md` não muda, porque as
  correções não geraram tarefas novas da feature.

**Testes automatizados:** `python manage.py test --noinput` em 07/12/2026, depois do rebase: 1914
testes, 1895 passando. Todo o app `cadastro` passa, inclusive os testes novos. As 19 falhas são do
app `defesa` (`test_us30_agenda`, `test_us30_ouvintes`, `test_us30_ocorrencias`,
`test_us25_avaliacao`, `test_us26_assinatura`, `test_minhas_bancas`, `test_visual_defesa` e
`test_mensagens_documentos`) e são as mesmas na `develop` (`3ed215b`) sem as mudanças deste PR:
não vêm desta branch. Ficam para a equipe decidir (a etapa 2D mexe nesse app).

Testes novos (27):
- `test_us18_alerta_orientandos` (6): 4 orientandos sem alerta; 5 com alerta antes do aceite;
  aceite do 6º gravado com o aviso; sem pedido pendente, sem alerta; orientação encerrada não
  conta; convite de coorientação não avisa.
- `test_us17_orientador_obrigatorio` (8, pedido e troca): sem docente não grava, mostra a M-14 só
  junto ao campo e volta à seção; sem envio, sem erro; com docente, envia.
- `test_us45_mo25_visivel` (2): a MO-25 volta à seção marcada com `data-mensagem` e o `secao.js`
  move as mensagens.
- `test_limites_contador` (11): `maxlength`, `data-contador` e `data-limite-msg` em Pauta e Metas
  (registro e edição), Comentário e nos três campos do externo; servidor recusa acima do limite
  com a mesma mensagem (Metas na edição, Comentário, Nome sem a M-14, E-mail, Instituição); o
  limite exato grava; o script lê `maxlength` e `data-limite-msg`.
- Ajustado: `test_mensagens_orientacao` passa a conferir a MO-01 a MO-29.

### 4. Evidência da Validação Manual (Critérios de Aceite das USs)

- [ ] DF-18-01: CT-18-03 reexecutado, OK
- [ ] DF-18-02: CT-18-04 reexecutado, OK
- [ ] DF-62-02: comentário longo sem espaços reexecutado, OK (360, 768 e 1280 px)
- [ ] DF-17-01: CT-17-04 reexecutado, OK
- [ ] DF-64-01: CT-64-03 reexecutado, OK
- [ ] DF-45-01: CT-45-12 reexecutado, OK
- [ ] DF-45-02: CT-45-15 reexecutado, OK
- [ ] DF-45-03: CT-45-20 reexecutado, OK
- [ ] DF-45-04: CT-45-22 reexecutado, OK
- [ ] DF-19-01: CT-19-11 reexecutado, OK
- [ ] DF-19-02: CT-19-14 reexecutado, OK
- [ ] DF-61-01: CT-61-08 reexecutado, OK
- [ ] DF-61-02: CT-61-11 reexecutado, OK
- [ ] DF-62-01: CT-62-05 reexecutado, OK

Os CTs do grupo E seguem o novo resultado esperado da seção "Mudanças nas US" do guia. Marcar
cada item depois da conferência na tela (etapa 2C.4).

### 5. Revisão por Pares (Peer Review)

* **Revisor Designado:** Célio Benjamim
* **Parecer do Revisor:**

[ ] Aprovado integralmente para merge

[ ] Solicitação de ajustes (detalhar nos comentários)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
