# Passo a passo completo — correção dos defeitos da execução de testes

**Responsável:** Julia Cohen · **Base:** `develop` (v0.3.1, commit `9529436`)
**Fonte:** aba Defeitos das planilhas EXEC 1 a 10, exceto a 8 (lidas em 07/12/2026). As planilhas 4, 7, 9 e 10 não têm defeitos.
**Total:** 27 defeitos em 6 branches de correção.

Siga de cima para baixo. Todos os comandos e prompts já estão preenchidos: é só copiar e colar. A Etapa 1 é a preparação, as Etapas 2A a 2F são uma por branch e a Etapa 3 é o fechamento.

- Blocos marcados **Terminal** vão no terminal do VS Code.
- Blocos marcados **Claude Code** vão no chat do Claude Code.

---

## Visão geral

| Ordem | Branch | Defeitos | Spec / app | Revisor |
|---|---|---|---|---|
| 2A | `bugfix/feat-04-correcoes-testes` | DF-54-01 (Alta), DF-06-01 (se confirmado) | 002 / `cadastro` | Leandra |
| 2B | `bugfix/feat-03-correcoes-testes` | DF-73-01 (Alta), DF-74-01 (Alta), DF-72-01, DF-08-01, DF-39-01 (Turmas) | 004 / `cadastro` | Célio |
| 2C | `bugfix/feat-05-correcoes-testes` | 14 da planilha 5 (grupos A a E) | 005 / `cadastro` | Maria Luiza |
| 2D | `bugfix/feat-07-correcoes-testes` | DF-23-01, DF-21-01, DF-21-02, DF-40-01 | 007 / `defesa` | Leandra ou Célio |
| 2E | `bugfix/feat-10-correcoes-testes` | DF-39-01 (Relatórios) | 010 / `relatorios` | Leandra |
| 2F | `bugfix/feat-02-correcoes-testes` | DF-12-01, DF-11-01 | 003 / `cadastro` | Leandra |

Regras que valem para todos os commits:
- **Um commit por defeito ou grupo.** Cada commit inclui o teste de regressão e a correção, e os testes têm que passar.
- **Mensagem:** `fix(feat-XX): descricao no imperativo`, com até 72 caracteres e sem ponto final.
- **Corpo:** `Corrige DF-XX-XX (CT-XX-XX).`
- **Spec:** se a correção mudar um texto ou uma regra da spec, o mesmo commit atualiza o `spec.md` e o `quickstart.md`.

---

## Etapa 1 — Preparação (uma vez só)

### 1.1 Triagem com quem abriu os defeitos

Mande no grupo e espere as respostas antes da branch correspondente:

| Defeito | Com quem | Pergunta | Se não for defeito |
|---|---|---|---|
| DF-06-01 | Leandra | Na US-06, fluxos C, D e F, a validade do Marcos usa a outra sessão válida + 7 dias. Bate com o que você viu? | Status "Não é defeito"; revisar o CT-06-17 |
| DF-08-01 | Célio | O Curso da matrícula manual recebe o código (EST08MCPD) ou o nome? | Corrigir só a parte do status "Aguardando Ativação" |
| DF-11-01 | Leandra | Alguma US ou o protótipo exige o botão de mostrar senha? | Vira sugestão para a PO em `docs/questoes-a-rever.md` |
| Grupo E (planilha 5) | Maria Luiza | Avisar a decisão: manter o bloqueio e mostrar "Caracteres restantes: N" com a mensagem da US no limite | — |

Para conferir o DF-06-01 no banco local:

**Terminal**
```
python manage.py shell -c "from sigtcc.apps.defesa.models import Defesas; print(list(Defesas.objects.filter(bancadefesa__ban_usu__usu_nome__startswith='Marcos').values_list('def_id','def_status','def_data')))"
```

### 1.2 Ambiente

**Terminal**
```
cd SIGTCC
source venv/bin/activate          # Windows: venv\Scripts\activate
git status                        # tem que estar limpo
git checkout develop
git pull
pip install -r requirements.txt -r requirements-dev.txt
python manage.py migrate
python manage.py test
```

### 1.3 Guia no repositório

Copie este arquivo para `docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md`. Ele entra no primeiro commit da branch 2A, para o Claude Code poder consultá-lo.

---

## Etapa 2A — feat-04 Gestão de Contas (spec 002, app `cadastro`)

**Branch:** `bugfix/feat-04-correcoes-testes` · **Defeitos:** DF-54-01, DF-06-01 · **Revisor:** Leandra Matos

### 2A.1 Criar a branch

**Terminal**
```
git checkout develop
git pull
git checkout -b bugfix/feat-04-correcoes-testes
```

### 2A.2 Dar o contexto ao Claude Code

**Claude Code**
```
Vamos corrigir defeitos encontrados na execução dos testes de sistema, na
branch bugfix/feat-04-correcoes-testes (já criada; não troque de branch).
Spec de referência: specs/002-*/ (spec.md, contracts, quickstart) e as US
em docs/fonte/. O guia está em docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md.
Para cada defeito que eu mandar:
1. Localize o código e me explique a causa antes de alterar.
2. Escreva um teste de regressão em sigtcc/apps/cadastro/tests/ que reproduz o
   defeito e falha.
3. Corrija seguindo a spec, a constituição e os padrões já usados no app
   (mensagens em mensagens.py, permissões em permissoes*.py, serviços em
   services*.py, comentários com as tags [US-xx][RBN-...]). Não crie
   tabelas nem colunas.
4. Rode os testes do app e o pre-commit nos arquivos alterados.
5. Mostre o git status e faça um commit fix(feat-04) com "Corrige
   DF-XX-XX (CT-XX-XX)." no corpo. Não faça push.
Pare e me pergunte se a correção divergir da spec ou das US.
```

Antes do primeiro defeito, coloque o guia no repositório (salve este arquivo em `docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md`):

**Terminal**
```
git add docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md
git commit -m "docs(feat-04): adicionar guia de correcao dos testes"
```

### 2A.3 Corrigir os defeitos

Cole um prompt de cada vez. Depois de cada um: leia a causa que o Claude Code explicar, responda **"pode corrigir"**, confira o `git status` e aprove o commit.

#### DF-54-01 (Alta)
```
DF-54-01 (CT-54-10): como Coordenador de LC, em Cadastros > Secretarias >
Alterar na Secretaria de LC, informar E-mail Institucional novo
(ct5410@uea.edu.br) e Sua senha errada (Errada@123) grava e mostra "Dados
atualizados", quando deveria mostrar "Senha incorreta" e não gravar. Veja o
SecretariaForm e a base _ComEmailDoGestor em forms_contas.py e o serviço de
alteração em services_contas.py; compare com o fluxo de Docente e Membro
Externo, que fazem a conferência. O teste deve cobrir: senha errada com
e-mail novo (não grava, mensagem exata da US-54), senha certa (grava) e
alteração sem trocar o e-mail (como a US manda).
```

#### DF-06-01 (Média, só se a triagem confirmar)
```
DF-06-01 (CT-06-17): ao cancelar a sessão, os membros externos da banca
ficam com validades diferentes. Antes de alterar, compare o comportamento
com a US-06 (fluxos C, D, F e G) e com _validade_pelas_bancas e
recalcular_validade em services_contas.py, chamados por cancelar() em
defesa/services_defesa.py. Escreva o teste com dois membros: um só na sessão
cancelada (validade = cancelamento + 7) e outro também numa sessão válida
(validade = data dessa sessão + 7). Se o código já faz isso, não altere
nada e me diga.
```

### 2A.4 Conferir na tela

**Terminal**
```
python manage.py popular_demo --local --senha "Senha123teste" --confirmar
python manage.py runserver
```

Abra http://127.0.0.1:8000 e refaça: CT-54-10 (Coordenador de LC alterando a Secretaria de LC) e CT-06-17 (cancelar sessão e ver as validades dos membros externos). Confira em 360, 768 e 1280 px (Cmd+Option+I → Cmd+Shift+M) e o console sem erros. Pare o servidor com Ctrl+C.

### 2A.5 Verificar e enviar

**Terminal**
```
git checkout develop
git pull
git checkout bugfix/feat-04-correcoes-testes
git rebase develop
python manage.py test
pre-commit run --all-files
python manage.py makemigrations --check
git ls-files | grep -E "\.env$"
git push -u origin bugfix/feat-04-correcoes-testes
```

O `grep` não pode mostrar nada. Se o rebase der conflito, peça no Claude Code: "Resolva os conflitos do rebase mantendo as duas mudanças, rode os testes e me mostre o git status."

### 2A.6 Preparar o PR

**Claude Code**
```
@agent-revisor-pgcs confira a branch e prepare o PR
```

**Claude Code**
```
Prepare o pr com o título "[Feat-04] Corrigir defeitos da execução de testes (DF-54-01, DF-06-01)", no modelo do PGCS 6.3, com
revisor Leandra Matos. Na seção de evidência, um item por defeito: "DF-XX-XX:
CT-XX-XX reexecutado, OK". Atualize a seção [Não lançado] do CHANGELOG.md
com um item "Corrigido" por defeito. Faça um commit docs(feat-04). Não
faça push.
```

**Terminal**
```
git push
```

### 2A.7 Abrir o PR no GitHub

- **Base:** `develop` · **Compare:** `bugfix/feat-04-correcoes-testes`.
- **Título:** `[Feat-04] Corrigir defeitos da execução de testes (DF-54-01, DF-06-01)`.
- **Descrição:** o resto do arquivo de PR que o revisor preparou.
- **Reviewer:** Leandra Matos.
- Confira a aba Commits e mande o link no grupo.
- Depois da aprovação: "Create a merge commit" e apague a branch.

---

## Etapa 2B — feat-03 Turmas e Alunos (spec 004, app `cadastro`)

**Branch:** `bugfix/feat-03-correcoes-testes` · **Defeitos:** DF-73-01, DF-74-01, DF-72-01, DF-08-01, DF-39-01 · **Revisor:** Célio Benjamim

### 2B.1 Criar a branch

**Terminal**
```
git checkout develop
git pull
git checkout -b bugfix/feat-03-correcoes-testes
```

### 2B.2 Dar o contexto ao Claude Code

**Claude Code**
```
Vamos corrigir defeitos encontrados na execução dos testes de sistema, na
branch bugfix/feat-03-correcoes-testes (já criada; não troque de branch).
Spec de referência: specs/004-*/ (spec.md, contracts, quickstart) e as US
em docs/fonte/. O guia está em docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md.
Para cada defeito que eu mandar:
1. Localize o código e me explique a causa antes de alterar.
2. Escreva um teste de regressão em sigtcc/apps/cadastro/tests/ que reproduz o
   defeito e falha.
3. Corrija seguindo a spec, a constituição e os padrões já usados no app
   (mensagens em mensagens.py, permissões em permissoes*.py, serviços em
   services*.py, comentários com as tags [US-xx][RBN-...]). Não crie
   tabelas nem colunas.
4. Rode os testes do app e o pre-commit nos arquivos alterados.
5. Mostre o git status e faça um commit fix(feat-03) com "Corrige
   DF-XX-XX (CT-XX-XX)." no corpo. Não faça push.
Pare e me pergunte se a correção divergir da spec ou das US.
```

### 2B.3 Corrigir os defeitos

Cole um prompt de cada vez. Depois de cada um: leia a causa que o Claude Code explicar, responda **"pode corrigir"**, confira o `git status` e aprove o commit.

#### DF-73-01 (Alta)
```
DF-73-01 (CT-73-11): na ficha da aluna 2022000003 (Camila, Apto para
Defesa, sessão ativa em ECP-TCC2-2026.2-A), o botão Transferir aparece. Com
sessão de defesa ativa (Agendada, Reagendada ou Em Andamento), o botão não
deve aparecer, e o POST direto deve ser recusado com a mensagem da US-73.
Veja pode_transferir em cadastro/permissoes.py e reutilize a consulta de
sessão ativa que a feat-07 já tem (não duplique a lista de status). Teste:
botão oculto, POST recusado, aluno sem sessão continua podendo ser
transferido.
```

#### DF-74-01 (Alta)
```
DF-74-01 (CT-74-11): a mesma regra para "Encerrar participação" (alunos
2022000019 e 2022000026 em ECP-TCC1-2026.2). Use a mesma consulta de sessão
ativa do DF-73-01 e a mensagem da US-74.
```

#### DF-72-01 (Média)
```
DF-72-01 (CT-72-08 e CT-72-09): na edição do aluno, trocar o Curso para um
código de outro curso da turma (EST31MSII) ou desconhecido (EST99XXXX) grava
"Dados do aluno atualizados." sem os alertas de curso divergente e de código
não reconhecido da US-72. A matrícula já mostra esses alertas: reutilize a
mesma validação na edição. Teste os dois alertas e o caso sem divergência.
```

#### DF-08-01 (Média, conforme a triagem)
```
DF-08-01 (CT-08-01), parte 2: depois de matricular 2026080101 pela matrícula
manual, o Status da Conta "Aguardando Ativação" não aparece no card da turma
nem no detalhe do aluno, como pede a US-08. Mostre o status nas duas telas,
com o mesmo estilo dos outros status.
```
Se a triagem disser que o Curso deve aceitar o nome, acrescente: "Inclua também a parte 1: o campo Curso deve aceitar o nome do curso, como diz a US-08."

#### DF-39-01, parte Turmas (Média)
```
DF-39-01 (CT-39-06), parte Turmas: a Secretaria de SI não tem filtro Curso
na tela Turmas, previsto na US-39 (as telas Defesas, Ouvintes, Docentes e
Secretarias já têm). Inclua o filtro Curso com o curso vinculado como valor
inicial e a opção Todos, reutilizando o mesmo componente das outras telas.
Teste: valor inicial, opção Todos e Docente sem o filtro.
```

### 2B.4 Conferir na tela

**Terminal**
```
python manage.py popular_demo --local --senha "Senha123teste" --confirmar
python manage.py runserver
```

Abra http://127.0.0.1:8000 e refaça: CT-73-11, CT-74-11, CT-72-08, CT-72-09, CT-08-01 e CT-39-06 (tela Turmas com a Secretaria de SI). Confira em 360, 768 e 1280 px (Cmd+Option+I → Cmd+Shift+M) e o console sem erros. Pare o servidor com Ctrl+C.

### 2B.5 Verificar e enviar

**Terminal**
```
git checkout develop
git pull
git checkout bugfix/feat-03-correcoes-testes
git rebase develop
python manage.py test
pre-commit run --all-files
python manage.py makemigrations --check
git ls-files | grep -E "\.env$"
git push -u origin bugfix/feat-03-correcoes-testes
```

O `grep` não pode mostrar nada. Se o rebase der conflito, peça no Claude Code: "Resolva os conflitos do rebase mantendo as duas mudanças, rode os testes e me mostre o git status."

### 2B.6 Preparar o PR

**Claude Code**
```
@agent-revisor-pgcs confira a branch e prepare o PR
```

**Claude Code**
```
Prepare o pr com o título "[Feat-03] Corrigir defeitos da execução de testes (DF-73-01, DF-74-01, DF-72-01, DF-08-01, DF-39-01)", no modelo do PGCS 6.3, com
revisor Célio Benjamim. Na seção de evidência, um item por defeito: "DF-XX-XX:
CT-XX-XX reexecutado, OK". Atualize a seção [Não lançado] do CHANGELOG.md
com um item "Corrigido" por defeito. Faça um commit docs(feat-03). Não
faça push.
```

**Terminal**
```
git push
```

### 2B.7 Abrir o PR no GitHub

- **Base:** `develop` · **Compare:** `bugfix/feat-03-correcoes-testes`.
- **Título:** `[Feat-03] Corrigir defeitos da execução de testes (DF-73-01, DF-74-01, DF-72-01, DF-08-01, DF-39-01)`.
- **Descrição:** o resto do arquivo de PR que o revisor preparou.
- **Reviewer:** Célio Benjamim.
- Confira a aba Commits e mande o link no grupo.
- Depois da aprovação: "Create a merge commit" e apague a branch.

---

## Etapa 2C — feat-05 Fluxo do TCC (spec 005, app `cadastro`)

**Branch:** `bugfix/feat-05-correcoes-testes` · **Defeitos:** DF-18-01, DF-18-02, DF-62-02, DF-17-01, DF-64-01, DF-45-01 a 04, DF-19-01, 02, DF-61-01, 02, DF-62-01 · **Revisor:** Maria Luiza Nobre

### 2C.1 Criar a branch

**Terminal**
```
git checkout develop
git pull
git checkout -b bugfix/feat-05-correcoes-testes
```

### 2C.2 Dar o contexto ao Claude Code

**Claude Code**
```
Vamos corrigir defeitos encontrados na execução dos testes de sistema, na
branch bugfix/feat-05-correcoes-testes (já criada; não troque de branch).
Spec de referência: specs/005-*/ (spec.md, contracts, quickstart) e as US
em docs/fonte/. O guia está em docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md.
Para cada defeito que eu mandar:
1. Localize o código e me explique a causa antes de alterar.
2. Escreva um teste de regressão em sigtcc/apps/cadastro/tests/ que reproduz o
   defeito e falha.
3. Corrija seguindo a spec, a constituição e os padrões já usados no app
   (mensagens em mensagens.py, permissões em permissoes*.py, serviços em
   services*.py, comentários com as tags [US-xx][RBN-...]). Não crie
   tabelas nem colunas.
4. Rode os testes do app e o pre-commit nos arquivos alterados.
5. Mostre o git status e faça um commit fix(feat-05) com "Corrige
   DF-XX-XX (CT-XX-XX)." no corpo. Não faça push.
Pare e me pergunte se a correção divergir da spec ou das US.
```

### 2C.3 Corrigir os defeitos

Cole um prompt de cada vez. Depois de cada um: leia a causa que o Claude Code explicar, responda **"pode corrigir"**, confira o `git status` e aprove o commit.

Um commit por grupo; no corpo, liste todos os IDs do grupo.

#### Grupo A: DF-18-01 e DF-18-02 (Média)
```
DF-18-01 e DF-18-02 (CT-18-03 e CT-18-04): o docente com mais de 5
orientandos não recebe o alerta visual da US-18. A regra já existe em
services_contas.py (LIMITE_ORIENTANDOS = 5, "acima_do_limite"), mas só é
usada na lista de docentes. Descubra em qual tela a US-18 pede o alerta
(aceitar pedido de orientação e/ou tela de orientandos), reutilize a mesma
constante e a mesma conta (TCC 1 + TCC 2), sem duplicar. O alerta não
bloqueia a ação. Teste com 5 (sem alerta) e 6 orientandos (com alerta).
```

#### Grupo B: DF-62-02 (Média)
```
DF-62-02: um comentário longo (texto sem espaços ou parágrafos grandes) na
ata ultrapassa a largura do card de comentário. Corrija no sigtcc.css com
overflow-wrap: anywhere e white-space: pre-line no texto do comentário,
sem mudar o layout dos outros cards. Confira em 360, 768 e 1280 px. Não
precisa de teste automático; descreva a conferência manual no commit.
```

#### Grupo C: DF-17-01 e DF-64-01 (Baixa)
```
DF-17-01 e DF-64-01 (CT-17-04 e CT-64-03): ao enviar o pedido de orientação
(e o de troca de orientador) sem escolher o orientador, o campo não é
destacado com a M-14, como nos outros formulários. Veja forms_orientacao.py
e os templates dos dois pedidos: confirme que o erro do campo chega ao
template e use o mesmo parcial de campo com erro das outras telas. Teste os
dois formulários: não grava e mostra a M-14 junto ao campo.
```

#### Grupo D: DF-45-04 (Baixa)
```
DF-45-04 (CT-45-22): ao convidar um coorientador externo cujo e-mail já
está cadastrado, o sistema mantém o nome e a instituição registrados, mas
não mostra a MO25_EXTERNO_REAPROVEITADO, que existe em mensagens.py e não
é usada. Faça o serviço de convite (services_orientacao.py) informar que
reaproveitou o cadastro e mostre a mensagem na view com messages.info.
Teste: e-mail novo (sem a mensagem) e e-mail existente (com a mensagem e
dados antigos mantidos).
```

#### Grupo E: limites de caracteres (Baixa)

Primeiro, a mudança nas US e na spec (veja a seção "Mudanças nas US", no fim):

```
Decisão da equipe (Julia Cohen, 07/12/2026) sobre os campos com limite de
caracteres: o campo mantém o maxlength, mostra abaixo o contador
"Caracteres restantes: N" e, ao chegar a 0, o contador fica em vermelho e
o sistema exibe junto ao campo a mensagem de limite da US. O servidor
continua recusando texto acima do limite com a mesma mensagem.
Atualize a spec 005 (Clarifications, FRs e quickstart) e as US-19, US-45,
US-61 e US-62 em docs/fonte/ conforme a seção "Mudanças nas US" do guia
docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md. Mensagens de limite
que as US ainda não têm entram como provisórias em "Mensagens a validar
com a PO". Registre a decisão em docs/questoes-a-rever.md com o próximo
ID. Mostre o git status e faça um commit docs(feat-05). Não faça push.
```

Depois, a correção:

```
DF-45-01, 02, 03, DF-19-01, 02, DF-61-01, 02 e DF-62-01: implemente a
decisão registrada no commit anterior. Nos campos com limite (coorientador
externo: Nome 150, E-mail 100, Instituição 150; ata: Pauta e Metas 2000, na
criação e na edição; comentário 1000), mostre o contador "Caracteres
restantes: N" e, no limite, o contador em vermelho e a mensagem exata da
US junto ao campo. Faça num lugar só (widget ou script compartilhado em
static, sem biblioteca nova, com aria-live="polite"), lendo o limite do
maxlength e a mensagem de um data-atributo preenchido com as constantes de
mensagens.py. Aplique só aos campos da feat-05 nesta branch. Confirme por
teste que o servidor continua recusando o texto acima do limite com a
mesma mensagem.
```

### 2C.4 Conferir na tela

**Terminal**
```
python manage.py popular_demo --local --senha "Senha123teste" --confirmar
python manage.py runserver
```

Abra http://127.0.0.1:8000 e refaça: CT-18-03, CT-18-04, CT-17-04, CT-64-03, CT-45-12, 15, 20, 22, CT-19-11, 14, CT-61-08, 11, CT-62-05 e o comentário longo do DF-62-02. Confira em 360, 768 e 1280 px (Cmd+Option+I → Cmd+Shift+M) e o console sem erros. Pare o servidor com Ctrl+C.

### 2C.5 Verificar e enviar

**Terminal**
```
git checkout develop
git pull
git checkout bugfix/feat-05-correcoes-testes
git rebase develop
python manage.py test
pre-commit run --all-files
python manage.py makemigrations --check
git ls-files | grep -E "\.env$"
git push -u origin bugfix/feat-05-correcoes-testes
```

O `grep` não pode mostrar nada. Se o rebase der conflito, peça no Claude Code: "Resolva os conflitos do rebase mantendo as duas mudanças, rode os testes e me mostre o git status."

### 2C.6 Preparar o PR

**Claude Code**
```
@agent-revisor-pgcs confira a branch e prepare o PR
```

**Claude Code**
```
Prepare o pr com o título "[Feat-05] Corrigir defeitos da execução de testes (DF-18-01, DF-18-02, DF-62-02, DF-17-01, DF-64-01, DF-45-01 a 04, DF-19-01, 02, DF-61-01, 02, DF-62-01)", no modelo do PGCS 6.3, com
revisor Maria Luiza Nobre. Na seção de evidência, um item por defeito: "DF-XX-XX:
CT-XX-XX reexecutado, OK". Atualize a seção [Não lançado] do CHANGELOG.md
com um item "Corrigido" por defeito. Faça um commit docs(feat-05). Não
faça push.
```

**Terminal**
```
git push
```

### 2C.7 Abrir o PR no GitHub

- **Base:** `develop` · **Compare:** `bugfix/feat-05-correcoes-testes`.
- **Título:** `[Feat-05] Corrigir defeitos da execução de testes (DF-18-01, DF-18-02, DF-62-02, DF-17-01, DF-64-01, DF-45-01 a 04, DF-19-01, 02, DF-61-01, 02, DF-62-01)`.
- **Descrição:** o resto do arquivo de PR que o revisor preparou.
- **Reviewer:** Maria Luiza Nobre.
- Confira a aba Commits e mande o link no grupo.
- Depois da aprovação: "Create a merge commit" e apague a branch.

---

## Etapa 2D — feat-07 Agendamento e Banca (spec 007, app `defesa`)

**Branch:** `bugfix/feat-07-correcoes-testes` · **Defeitos:** DF-23-01, DF-21-01, DF-21-02, DF-40-01 · **Revisor:** Leandra Matos

### 2D.1 Criar a branch

**Terminal**
```
git checkout develop
git pull
git checkout -b bugfix/feat-07-correcoes-testes
```

### 2D.2 Dar o contexto ao Claude Code

**Claude Code**
```
Vamos corrigir defeitos encontrados na execução dos testes de sistema, na
branch bugfix/feat-07-correcoes-testes (já criada; não troque de branch).
Spec de referência: specs/007-*/ (spec.md, contracts, quickstart) e as US
em docs/fonte/. O guia está em docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md.
Para cada defeito que eu mandar:
1. Localize o código e me explique a causa antes de alterar.
2. Escreva um teste de regressão em sigtcc/apps/defesa/tests/ que reproduz o
   defeito e falha.
3. Corrija seguindo a spec, a constituição e os padrões já usados no app
   (mensagens em mensagens.py, permissões em permissoes*.py, serviços em
   services*.py, comentários com as tags [US-xx][RBN-...]). Não crie
   tabelas nem colunas.
4. Rode os testes do app e o pre-commit nos arquivos alterados.
5. Mostre o git status e faça um commit fix(feat-07) com "Corrige
   DF-XX-XX (CT-XX-XX)." no corpo. Não faça push.
Pare e me pergunte se a correção divergir da spec ou das US.
```

### 2D.3 Corrigir os defeitos

Cole um prompt de cada vez. Depois de cada um: leia a causa que o Claude Code explicar, responda **"pode corrigir"**, confira o `git status` e aprove o commit.

#### DF-23-01 (Média)
```
DF-23-01 (CT-23-05): o formulário Alterar banca
(templates/defesa/form_alterar_banca.html) não tem o atalho "O Membro
Externo não está na lista? Cadastrar", que existe no form_agendar.html. Use
o mesmo link (com o parâmetro de volta) e o mesmo pré-preenchimento do
membro recém-cadastrado ao voltar. Teste: link presente, volta ao Alterar
banca e membro disponível nas listas.
```

#### DF-21-01 (Baixa)
```
DF-21-01 (CT-21-21): se a turma for arquivada enquanto o formulário Agendar
está aberto, o envio não grava, mas mostra "Nenhum TCC disponível para
agendamento". A mensagem esperada é "Esta turma está arquivada e só pode
ser consultada." (a mesma constante usada nas telas de turma). Trate o caso
no envio (views_defesa / services_defesa) antes do teste de elegibilidade.
```

#### DF-21-02 (Baixa)
```
DF-21-02 (CT-21-27): o botão "Agendar defesa" da tela Defesas aparece para
Orientador de SI e de LIC, que não agendam (só Orientador de Eng.
Computação e Professor da Disciplina de SI/LIC). Hoje a condição usa
PERFIS_QUE_AGENDAM. Mostre o botão só para quem pode agendar ao menos um
TCC, com a mesma regra de pode_agendar em permissoes_defesa.py. Teste com
Adriana (vê), Eduardo e Gilberto (veem), Roberto e Tânia (não veem).
```

#### DF-40-01 (Baixa)
```
DF-40-01 (CT-40-03): na tela Defesas, os atalhos Esta Semana, Este Mês e
Próximos 30 Dias filtram certo, mas não preenchem Data Inicial e Data Final,
como acontece nos Relatórios (feat-10), que reaproveitam o mesmo
FiltroPeriodoForm. Alinhe o comportamento sem mudar o Período Letivo, que
continua sem datas (spec 007 FR-026). Teste os três atalhos.
```

### 2D.4 Conferir na tela

**Terminal**
```
python manage.py popular_demo --local --senha "Senha123teste" --confirmar
python manage.py runserver
```

Abra http://127.0.0.1:8000 e refaça: CT-23-05, CT-21-21, CT-21-27 e CT-40-03 (ou rode o script f6_agendamento_banca.py). Confira em 360, 768 e 1280 px (Cmd+Option+I → Cmd+Shift+M) e o console sem erros. Pare o servidor com Ctrl+C.

### 2D.5 Verificar e enviar

**Terminal**
```
git checkout develop
git pull
git checkout bugfix/feat-07-correcoes-testes
git rebase develop
python manage.py test
pre-commit run --all-files
python manage.py makemigrations --check
git ls-files | grep -E "\.env$"
git push -u origin bugfix/feat-07-correcoes-testes
```

O `grep` não pode mostrar nada. Se o rebase der conflito, peça no Claude Code: "Resolva os conflitos do rebase mantendo as duas mudanças, rode os testes e me mostre o git status."

### 2D.6 Preparar o PR

**Claude Code**
```
@agent-revisor-pgcs confira a branch e prepare o PR
```

**Claude Code**
```
Prepare o pr com o título "[Feat-07] Corrigir defeitos da execução de testes (DF-23-01, DF-21-01, DF-21-02, DF-40-01)", no modelo do PGCS 6.3, com
revisor Leandra Matos. Na seção de evidência, um item por defeito: "DF-XX-XX:
CT-XX-XX reexecutado, OK". Atualize a seção [Não lançado] do CHANGELOG.md
com um item "Corrigido" por defeito. Faça um commit docs(feat-07). Não
faça push.
```

**Terminal**
```
git push
```

### 2D.7 Abrir o PR no GitHub

- **Base:** `develop` · **Compare:** `bugfix/feat-07-correcoes-testes`.
- **Título:** `[Feat-07] Corrigir defeitos da execução de testes (DF-23-01, DF-21-01, DF-21-02, DF-40-01)`.
- **Descrição:** o resto do arquivo de PR que o revisor preparou.
- **Reviewer:** Leandra Matos.
- Confira a aba Commits e mande o link no grupo.
- Depois da aprovação: "Create a merge commit" e apague a branch.

---

## Etapa 2E — feat-10 Dashboards de Produção (spec 010, app `relatorios`)

**Branch:** `bugfix/feat-10-correcoes-testes` · **Defeitos:** DF-39-01 · **Revisor:** Leandra Matos

### 2E.1 Criar a branch

**Terminal**
```
git checkout develop
git pull
git checkout -b bugfix/feat-10-correcoes-testes
```

### 2E.2 Dar o contexto ao Claude Code

**Claude Code**
```
Vamos corrigir defeitos encontrados na execução dos testes de sistema, na
branch bugfix/feat-10-correcoes-testes (já criada; não troque de branch).
Spec de referência: specs/010-*/ (spec.md, contracts, quickstart) e as US
em docs/fonte/. O guia está em docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md.
Para cada defeito que eu mandar:
1. Localize o código e me explique a causa antes de alterar.
2. Escreva um teste de regressão em sigtcc/apps/relatorios/tests/ que reproduz o
   defeito e falha.
3. Corrija seguindo a spec, a constituição e os padrões já usados no app
   (mensagens em mensagens.py, permissões em permissoes*.py, serviços em
   services*.py, comentários com as tags [US-xx][RBN-...]). Não crie
   tabelas nem colunas.
4. Rode os testes do app e o pre-commit nos arquivos alterados.
5. Mostre o git status e faça um commit fix(feat-10) com "Corrige
   DF-XX-XX (CT-XX-XX)." no corpo. Não faça push.
Pare e me pergunte se a correção divergir da spec ou das US.
```

### 2E.3 Corrigir os defeitos

Cole um prompt de cada vez. Depois de cada um: leia a causa que o Claude Code explicar, responda **"pode corrigir"**, confira o `git status` e aprove o commit.

#### DF-39-01, parte Relatórios (Média)
```
DF-39-01 (CT-39-06), parte Relatórios: a Secretaria de SI diz não ter o
filtro Curso em Relatórios. Nos testes da feat-10/11, os relatórios abertos
pela Secretaria de ECP mostraram o filtro. Descubra primeiro em qual tela
ele falta (a lista de Relatórios sem relatório escolhido ou algum relatório
específico, com a conta demo.marta.sousa) e me diga antes de alterar. A
regra da spec 010 é a premissa P4: Secretaria usa o Curso com Todos.
```

Se o Claude Code concluir que não falta nada, não abra PR. Registre na planilha 3 o Status "Não é defeito", com a explicação.

### 2E.4 Conferir na tela

**Terminal**
```
python manage.py popular_demo --local --senha "Senha123teste" --confirmar
python manage.py runserver
```

Abra http://127.0.0.1:8000 e refaça: CT-39-06 (Relatórios com a conta demo.marta.sousa). Confira em 360, 768 e 1280 px (Cmd+Option+I → Cmd+Shift+M) e o console sem erros. Pare o servidor com Ctrl+C.

### 2E.5 Verificar e enviar

**Terminal**
```
git checkout develop
git pull
git checkout bugfix/feat-10-correcoes-testes
git rebase develop
python manage.py test
pre-commit run --all-files
python manage.py makemigrations --check
git ls-files | grep -E "\.env$"
git push -u origin bugfix/feat-10-correcoes-testes
```

O `grep` não pode mostrar nada. Se o rebase der conflito, peça no Claude Code: "Resolva os conflitos do rebase mantendo as duas mudanças, rode os testes e me mostre o git status."

### 2E.6 Preparar o PR

**Claude Code**
```
@agent-revisor-pgcs confira a branch e prepare o PR
```

**Claude Code**
```
Prepare o pr com o título "[Feat-10] Corrigir defeitos da execução de testes (DF-39-01)", no modelo do PGCS 6.3, com
revisor Leandra Matos. Na seção de evidência, um item por defeito: "DF-XX-XX:
CT-XX-XX reexecutado, OK". Atualize a seção [Não lançado] do CHANGELOG.md
com um item "Corrigido" por defeito. Faça um commit docs(feat-10). Não
faça push.
```

**Terminal**
```
git push
```

### 2E.7 Abrir o PR no GitHub

- **Base:** `develop` · **Compare:** `bugfix/feat-10-correcoes-testes`.
- **Título:** `[Feat-10] Corrigir defeitos da execução de testes (DF-39-01)`.
- **Descrição:** o resto do arquivo de PR que o revisor preparou.
- **Reviewer:** Leandra Matos.
- Confira a aba Commits e mande o link no grupo.
- Depois da aprovação: "Create a merge commit" e apague a branch.

> Se no 2E.3 o Claude Code concluir que o filtro não falta, pule 2E.4 a 2E.7: apague a branch (`git checkout develop && git branch -D bugfix/feat-10-correcoes-testes`) e marque o DF-39-01 (parte Relatórios) como "Não é defeito" na planilha 3.

---

## Etapa 2F — feat-02 Acesso e Login (spec 003, app `cadastro`)

**Branch:** `bugfix/feat-02-correcoes-testes` · **Defeitos:** DF-12-01, DF-11-01 · **Revisor:** Leandra Matos

### 2F.1 Criar a branch

**Terminal**
```
git checkout develop
git pull
git checkout -b bugfix/feat-02-correcoes-testes
```

### 2F.2 Dar o contexto ao Claude Code

**Claude Code**
```
Vamos corrigir defeitos encontrados na execução dos testes de sistema, na
branch bugfix/feat-02-correcoes-testes (já criada; não troque de branch).
Spec de referência: specs/003-*/ (spec.md, contracts, quickstart) e as US
em docs/fonte/. O guia está em docs/metodologia/PASSO_A_PASSO_CORRECOES_TESTES.md.
Para cada defeito que eu mandar:
1. Localize o código e me explique a causa antes de alterar.
2. Escreva um teste de regressão em sigtcc/apps/cadastro/tests/ que reproduz o
   defeito e falha.
3. Corrija seguindo a spec, a constituição e os padrões já usados no app
   (mensagens em mensagens.py, permissões em permissoes*.py, serviços em
   services*.py, comentários com as tags [US-xx][RBN-...]). Não crie
   tabelas nem colunas.
4. Rode os testes do app e o pre-commit nos arquivos alterados.
5. Mostre o git status e faça um commit fix(feat-02) com "Corrige
   DF-XX-XX (CT-XX-XX)." no corpo. Não faça push.
Pare e me pergunte se a correção divergir da spec ou das US.
```

### 2F.3 Corrigir os defeitos

Cole um prompt de cada vez. Depois de cada um: leia a causa que o Claude Code explicar, responda **"pode corrigir"**, confira o `git status` e aprove o commit.

#### DF-12-01 (Baixa)
```
DF-12-01 (CT-12-10): em Alterar senha e em Redefinir senha, com Nova Senha
inválida, a frase "A senha deve ter de 8 a 64 caracteres, com ao menos 1
letra e 1 número" aparece duas vezes (dica em cinza e erro em vermelho).
Quando o campo tiver erro, mostre só o erro (esconda a dica), no parcial de
campo usado pelas duas telas. Teste as duas telas.
```

#### DF-11-01 (Baixa, conforme a triagem)
```
DF-11-01 (CT-11-01): o ícone de mostrar senha vem do navegador e aparece de
forma inconsistente. Crie um controle próprio de mostrar/ocultar (botão com
aria-label e aria-pressed, sem biblioteca nova) no widget de senha
compartilhado, aplicado ao login, à ativação, ao Alterar senha e ao
Redefinir senha, e desative o ícone nativo (::-ms-reveal) no sigtcc.css.
```

### 2F.4 Conferir na tela

**Terminal**
```
python manage.py popular_demo --local --senha "Senha123teste" --confirmar
python manage.py runserver
```

Abra http://127.0.0.1:8000 e refaça: CT-12-10 (Alterar senha e Redefinir senha) e CT-11-01 (login, ativação e telas de senha). Confira em 360, 768 e 1280 px (Cmd+Option+I → Cmd+Shift+M) e o console sem erros. Pare o servidor com Ctrl+C.

### 2F.5 Verificar e enviar

**Terminal**
```
git checkout develop
git pull
git checkout bugfix/feat-02-correcoes-testes
git rebase develop
python manage.py test
pre-commit run --all-files
python manage.py makemigrations --check
git ls-files | grep -E "\.env$"
git push -u origin bugfix/feat-02-correcoes-testes
```

O `grep` não pode mostrar nada. Se o rebase der conflito, peça no Claude Code: "Resolva os conflitos do rebase mantendo as duas mudanças, rode os testes e me mostre o git status."

### 2F.6 Preparar o PR

**Claude Code**
```
@agent-revisor-pgcs confira a branch e prepare o PR
```

**Claude Code**
```
Prepare o pr com o título "[Feat-02] Corrigir defeitos da execução de testes (DF-12-01, DF-11-01)", no modelo do PGCS 6.3, com
revisor Leandra Matos. Na seção de evidência, um item por defeito: "DF-XX-XX:
CT-XX-XX reexecutado, OK". Atualize a seção [Não lançado] do CHANGELOG.md
com um item "Corrigido" por defeito. Faça um commit docs(feat-02). Não
faça push.
```

**Terminal**
```
git push
```

### 2F.7 Abrir o PR no GitHub

- **Base:** `develop` · **Compare:** `bugfix/feat-02-correcoes-testes`.
- **Título:** `[Feat-02] Corrigir defeitos da execução de testes (DF-12-01, DF-11-01)`.
- **Descrição:** o resto do arquivo de PR que o revisor preparou.
- **Reviewer:** Leandra Matos.
- Confira a aba Commits e mande o link no grupo.
- Depois da aprovação: "Create a merge commit" e apague a branch.

---

## Etapa 3 — Depois dos merges

### 3.1 Atualizar as planilhas EXEC

Na aba Defeitos da planilha de origem de cada defeito, preencha:
- **Status:** "Corrigido" (ou "Não é defeito", conforme a triagem).
- **Corrigido por:** Julia Cohen.
- **Data de correção:** data do merge.

### 3.2 Pedir o reteste

Avise quem abriu cada defeito: Leandra (planilhas 1 e 3), Célio (planilha 2) e Maria Luiza (planilha 5). Cada pessoa preenche:
- **Reteste:** Aprovado ou Reprovado.
- **Responsável Reteste:** quem retestou.
- **Data Reteste:** data do reteste.

Na aba da US, a pessoa troca o Status do CT para o resultado e mantém o ID do defeito vinculado.
- **Grupo E:** os CTs de limite seguem o novo resultado esperado da seção "Mudanças nas US".
- **Seus defeitos da feat-07:** dá para retestar com o script Playwright `f6_agendamento_banca.py`.

### 3.3 Pendência do contador nas outras features

O contador de caracteres foi aplicado só aos campos da feat-05. Os campos com limite das features 03, 04 e 07 precisam do mesmo componente. Registre isso em `docs/questoes-a-rever.md` e combine com a equipe se entra numa branch `bugfix/feat-XX` de cada feature ou fica para depois do TP4.

---

---

## Mudanças nas US (decisão do grupo E)

O comportamento muda de "o sistema recusa ao salvar" para "o campo impede passar do limite e avisa na hora". A validação no servidor continua, para quem burlar o formulário. Ajuste nas US com campos limitados: US-19, US-61 e US-62 (ata), US-45 (coorientador externo) e, quando o contador for aplicado a elas, as das outras features.

1. **Fluxo principal (passo do formulário):** todo campo com limite mostra o contador "Caracteres restantes: N" e não aceita digitar nem colar além do limite. A US da ata já tem o contador no passo 6; as outras ganham a mesma frase.
2. **Exceção "Texto acima do limite":** sai do passo de salvar e vai para o passo de preenchimento. Texto sugerido:
   > E4. Limite atingido (passo 7): ao chegar ao limite, o campo não aceita mais caracteres, o contador fica em vermelho e o sistema exibe, junto ao campo, "Informe a pauta com até 2.000 caracteres" (ou a mensagem do campo). Se o texto acima do limite chegar ao servidor, o sistema não grava e exibe a mesma mensagem. Retorna ao passo 7.
3. **Coorientador externo (US-45):** Nome (150), E-mail (100) e Instituição (150) passam a ter contador e a mensagem de limite de cada campo.
4. **Comentário da ata (US-62):** contador de 1.000 e a mensagem "Informe o comentário com até 1.000 caracteres".
5. **Cenários de aceite:** troque "informa mais de N caracteres e aciona Salvar → mensagem" por "digita até o limite → contador em 0, em vermelho, campo não aceita mais caracteres e mostra a mensagem".
6. **Casos de teste:** ajuste os CTs CT-19-11, 19-14, 45-12, 45-15, 45-20, 61-08, 61-11 e 62-05 para o novo resultado esperado.

---

## Anexo — Lista dos 27 defeitos

| ID | CT | Sev. | Planilha (aberto por) | Branch | Resumo |
|---|---|---|---|---|---|
| DF-54-01 | CT-54-10 | Alta | 1 (Leandra) | 2A | E-mail da Secretaria alterado com senha errada |
| DF-06-01 | CT-06-17 | Média | 1 (Leandra) | 2A | Validade dos membros externos após cancelamento |
| DF-73-01 | CT-73-11 | Alta | 2 (Célio) | 2B | Transferir visível com sessão ativa |
| DF-74-01 | CT-74-11 | Alta | 2 (Célio) | 2B | Encerrar participação visível com sessão ativa |
| DF-72-01 | CT-72-08, 09 | Média | 2 (Célio) | 2B | Edição do aluno sem alertas de curso |
| DF-08-01 | CT-08-01 | Média | 2 (Célio) | 2B | Matrícula manual: Curso e status |
| DF-39-01 | CT-39-06 | Média | 3 (Leandra) | 2B e 2E | Secretaria de SI sem filtro Curso |
| DF-18-01, 02 | CT-18-03, 04 | Média | 5 (Maria Luiza) | 2C-A | Sem alerta de mais de 5 orientandos |
| DF-62-02 | — | Média | 5 (Maria Luiza) | 2C-B | Comentário ultrapassa o card |
| DF-17-01, DF-64-01 | CT-17-04, 64-03 | Baixa | 5 (Maria Luiza) | 2C-C | Orientador não destacado como obrigatório |
| DF-45-04 | CT-45-22 | Baixa | 5 (Maria Luiza) | 2C-D | MO-25 não exibida |
| DF-45-01, 02, 03 | CT-45-12, 15, 20 | Baixa | 5 (Maria Luiza) | 2C-E | Limites do coorientador externo |
| DF-19-01, 02 | CT-19-11, 14 | Baixa | 5 (Maria Luiza) | 2C-E | Limites da ata |
| DF-61-01, 02 | CT-61-08, 11 | Baixa | 5 (Maria Luiza) | 2C-E | Limites da edição da ata |
| DF-62-01 | CT-62-05 | Baixa | 5 (Maria Luiza) | 2C-E | Limite do comentário |
| DF-23-01 | CT-23-05 | Média | 6 (Julia) | 2D | Alterar banca sem cadastro rápido |
| DF-21-01 | CT-21-21 | Baixa | 6 (Julia) | 2D | Mensagem de turma arquivada |
| DF-21-02 | CT-21-27 | Baixa | 6 (Julia) | 2D | Agendar visível para Orientador SI/LIC |
| DF-40-01 | CT-40-03 | Baixa | 6 (Julia) | 2D | Atalhos sem preencher datas |
| DF-12-01 | CT-12-10 | Baixa | 3 (Leandra) | 2F | Regra da senha duplicada |
| DF-11-01 | CT-11-01 | Baixa | 3 (Leandra) | 2F | Ícone de mostrar senha |
