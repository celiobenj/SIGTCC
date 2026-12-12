# Relatório de Auditoria de Usabilidade e Experiência do Usuário — SIGTCC

**Data da avaliação:** 11/12/2026  
**Avaliador:** Análise Sênior de Usabilidade e UX (IHC, Heurísticas de Nielsen, WCAG 2.1 AA)  
**Sistema:** SIGTCC — Sistema de Gerenciamento de TCC do NUCOMP (EST/UEA)  
**Referências normativas:** Histórias de Usuário TP4 (`docs/fonte/Historias_de_Usuario_SIGTCC_TP4_09_12.pdf`), Diagramas de Sequência TP4 (`docs/fonte/Diagramas_de_Sequencia_SIGTCC_TP4.pdf`), Matriz de Requisitos (`docs/fonte/Matriz_Requisitos_17_10.md`) e Protótipo (`docs/fonte/prototipo/prototipo_17_10.html`).

## 0. Decisões do time (11/12/2026)

Aplicar estas decisões na implementação; elas prevalecem sobre qualquer trecho condicional ("caso", "opcionalmente") do relatório.

1. **Fusão de colunas (UX-01):** aplicar em todas as tabelas em que o relatório propõe fusão, para manter um padrão único: `Orientações > Orientandos`, `Docentes`, `Minhas bancas`, `Membros externos` e `Relatório: Artigos`. A exportação (PDF, CSV, XLSX) mantém todas as colunas separadas.
2. **Tela Relatórios (UX-04):** a lista sai da coluna lateral interna e vira subitens de `Gestão > Relatórios` no menu lateral principal. A tela `/relatorios/` continua existindo, com o título literal "Selecione um relatório na lista" e os cartões dos relatórios do perfil abaixo dele.
3. **Meu TCC (UX-08):** a fusão dos cartões é aceita como N1; o cartão único se chama `Defesa`, com `Resultado` e `Documentos da defesa` como blocos internos.
4. **Achados novos UX-14 e UX-15:** entram nesta rodada.
5. **Cores (UX-09):** aprovadas as trocas de `--texto3` para `#595d62` e de `--azul-btn` para `#1867d2`.
6. **Gráficos (UX-03):** tipos variados por relatório, conforme a tabela do UX-03; pizza no Histórico de indicadores do NUCOMP.
7. **PDF dos relatórios (UX-05):** timbrado só no PDF; curso do filtro, ou "Núcleo de Computação - NUCOMP" quando o filtro for Todos.
8. **Itens N2 (seção 6):** não implementar a solução ideal; implementar apenas a alternativa N0/N1 indicada em cada linha.

---

## 1. Resumo executivo

A auditoria percorreu todas as rotas alcançáveis pelos sete perfis do sistema (Visitante, Aluno em 4 situações de TCC, Docente Orientador, Professor da Disciplina, Coordenador de Curso, Secretaria e Membro Externo) em ambiente local controlado, avaliando layout, densidade, fluxos, validação de formulários, navegação por teclado, acessibilidade (WCAG 2.1 AA), gráficos, relatórios e PDFs nas larguras **1366×768** (referência principal), **1920×1080** e **390×844**.

Foram consolidados **16 achados** (`UX-01` a `UX-16`), além de **5 itens classificados como N2 (Fora do escopo)** na Seção 6, com alternativas N0/N1 quando aplicável.

### Quantidade de achados por severidade (Escala de Nielsen, 0 a 4)

| Severidade | Descrição | Quantidade | Achados |
|---|---|---:|---|
| **4 · Catastrófico** | Impede ou oculta ações críticas sem rolagem/descoberta explícita | 1 | `UX-01` |
| **3 · Grave** | Prejudica fortemente compreensão, acessibilidade ou eficiência da tarefa | 8 | `UX-03`, `UX-04`, `UX-05`, `UX-07`, `UX-08`, `UX-09`, `UX-10`, `UX-11` |
| **2 · Moderado** | Gera fricção, inconsistência visual ou retrabalho frequente | 6 | `UX-02`, `UX-12`, `UX-13`, `UX-14`, `UX-15`, `UX-16` |
| **1 · Cosmético** | Ruído visual pontual sem bloqueio funcional | 1 | `UX-06` |
| **0 · Sem problema** | — | 0 | — |
| **Total** | | **16** | |

### Quantidade de achados por impacto nas Histórias de Usuário

| Nível | Decisão | Quantidade | Achados |
|---|---|---:|---|
| **N0 · Nenhum** | Permitido | 13 | `UX-02`, `UX-03`, `UX-05`, `UX-06`, `UX-07`, `UX-09`, `UX-10`, `UX-11`, `UX-12`, `UX-13`, `UX-14`, `UX-15`, `UX-16` |
| **N1 · Pequeno** | Permitido com ajuste textual pontual na US | 3 | `UX-01` (US-05 e US-88), `UX-04` (US-31 a US-35, US-47 a US-49, US-88 e US-89), `UX-08` (US-51) |
| **N2 · Grande** | Fora do escopo (listados na Seção 6) | 5 itens adicionais | Itens `N2-01` a `N2-05` na Seção 6 |

### Os achados mais graves (o item 5 agrupa `UX-07` e `UX-09`)

1. **`UX-01` (Sev. 4 · P1) — Tabelas com rolagem horizontal em 1366×768 e até em 1920×1080:** a regra `.tabela.larga { min-width: 1080px }` dentro de `.wrap { max-width: 1000px }` aliada à barra lateral fixa de `300px` força corte lateral permanente em **13 tabelas**, ocultando botões críticos (`Alterar`, `Inativar`, `Avaliar`, `Homologar`, `Atas e ações`) e colunas de status (`Status`, `Parecer`, `Observações`).
2. **`UX-03` (Sev. 3 · P3) — Gráficos de relatórios ilegíveis e ausência de visão de dashboard:** no *Histórico de indicadores do NUCOMP*, séries de escalas incompatíveis (`46` vs `0–1`) achatam três séries na linha de base e empilham os rótulos `"1"` e `"0"` no mesmo ponto, tornando o gráfico ilegível; metade dos relatórios não exibe cartões de KPI nem gráfico.
3. **`UX-04` (Sev. 3 · P4) — Segundo menu lateral nos Relatórios:** a soma `.drawer` (`300px`) + `.rel-menu` (`260px`) + `gap` (`24px`) reduz a área útil do relatório para `719,2px` em `1366×768` e transforma a lista de 10 relatórios em faixa horizontal truncada (`1,5` item visível) em `390×844`.
4. **`UX-08` (Sev. 3 · novo) — `id="id_link"` duplicado em `Meu TCC` + omissão da defesa agendada e cards redundantes:** dois campos distintos compartilham `id="id_link"` (leitores de tela anunciam o campo da Versão Final como `"Link do Documento da Proposta"`), enquanto alunos `Apto para Defesa` com defesa marcada não veem data/hora/link no cartão `Defesa` de `Meu TCC`.
5. **`UX-07` / `UX-09` (Sev. 3 · novos) — Falhas sistêmicas de WCAG 2.1 AA (`aria-describedby` quebrado, contraste e alvos < 44px):** `includes/campo.html` não emite `id` em `.dica` e `.msg-erro` (quebrando `aria-describedby` em todos os formulários), `--texto3` (`#80868b`) tem contraste `3,68:1` (< `4,5:1`) e botões/links em telas públicas e móveis têm `20,3px`–`36px` de altura.

---

## 2. Ambiente avaliado

- **Repositório e branch:** `develop`, commit `146b458` (`chore(release): mesclar a v1.0.0 na develop`).
- **Instância avaliada:** servidor local Django (`http://127.0.0.1:8000`) com PostgreSQL local (`sigtcc` em `localhost`) e `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`, populado exclusivamente com dados fictícios via `manage.py popular_demo --local --confirmar` (79 contas, 9 turmas, 58 TCCs, 354 notificações, 7 sessões de defesa).
- **Larguras de janela avaliadas:**
  - `1366×768` (notebook comum — referência principal)
  - `1920×1080` (monitor Full HD)
  - `390×844` (celular — verificação de quebra responsiva e toque)
- **Contas de demonstração utilizadas por perfil (senhas omitidas por segurança):**

| Perfil | Subperfil / Situação | Login utilizado (e-mail / matrícula) |
|---|---|---|
| Visitante | Anônimo | Sem autenticação (`/entrar/`, `/primeiro-acesso/`, `/esqueci-minha-senha/`) |
| Aluno (Sem Proposta) | `ECP-TCC1-2026.2` | `demo.lucas.moreira12@uea.edu.br` (`2022000012`) |
| Aluno (Em Andamento) | `ECP-TCC2-2026.2-A` (histórico em `ECP-TCC1-2026.1`) | `demo.ana.ferreira1@uea.edu.br` (`2022000001`) |
| Aluno (Apto para Defesa) | `ECP-TCC2-2026.2-A` (sessão Reagendada) | `demo.camila.souza3@uea.edu.br` (`2022000003`) |
| Aluno (Aprovado) | `ECP-TCC2-2026.2-A` (sessão Realizada e liberada) | `demo.daniel.castro4@uea.edu.br` (`2022000004`) |
| Docente Orientador | Eng. Comp. (pedidos, orientandos, agendamento, bancas) | `demo.adriana.viana@uea.edu.br` |
| Docente Orientador | Sist. Inf. (sessões Em Andamento, avaliação) | `demo.roberto.matos@uea.edu.br` |
| Professor da Disciplina | `ECP-TCC1-2026.2` (turmas, alunos, entregas, defesas) | `demo.fernando.lima@uea.edu.br` |
| Coordenador de Curso | Eng. Comp. (cadastros, aproveitamento, 10 relatórios) | `demo.ricardo.prado@uea.edu.br` |
| Secretaria | Eng. Comp. (defesas, ouvintes, membros externos, 6 relatórios) | `demo.lucia.barros@uea.edu.br` |
| Membro Externo | Conta Ativa (`UFAM`, 2 bancas) | `demo.marcos.teixeira@uea.edu.br` |

*Observação sobre fluxos baseados em e-mail:* não foi executada ativação real nem alteração de e-mail para não mutar os dados de demonstração carregados pelo `popular_demo`; os estados de link inválido/vencido foram testados diretamente com token inválido em `/primeiro-acesso/ativar/token-invalido-123/` e `/redefinir-senha/token-invalido-123/`.

---

## 3. Inventário de telas visitadas

| Tela | URL | Perfis testados | Teve achado? | Achados vinculados |
|---|---|---|---|---|
| Login | `/entrar/` | Visitante | Sim | `UX-06`, `UX-07`, `UX-09` |
| Primeiro acesso (hub) | `/primeiro-acesso/` | Visitante | Sim | `UX-06`, `UX-09` |
| Primeiro acesso (Aluno) | `/primeiro-acesso/aluno/` | Visitante | Sim | `UX-06`, `UX-07`, `UX-09`, `UX-14` |
| Primeiro acesso (E-mail) | `/primeiro-acesso/email/` | Visitante | Sim | `UX-06`, `UX-07`, `UX-09`, `UX-14` |
| Esqueci minha senha | `/esqueci-minha-senha/` | Visitante | Sim | `UX-06`, `UX-07`, `UX-09`, `UX-14` |
| Ativar conta (link inválido) | `/primeiro-acesso/ativar/token-invalido-123/` | Visitante | Sim | `UX-06`, `N2-03` |
| Redefinir senha (link inválido) | `/redefinir-senha/token-invalido-123/` | Visitante | Sim | `UX-06`, `N2-03` |
| Minhas turmas / Arquivadas | `/minhas-turmas/`, `/minhas-turmas/arquivadas/` | Aluno (4 estados) | Sim | `UX-10`, `UX-11` |
| Meu TCC | `/turmas/<id>/meu-tcc/` | Aluno (4 estados) | Sim | `UX-07`, `UX-08`, `UX-11`, `UX-14`, `N2-01`, `N2-02` |
| Histórico do Status do TCC | `/turmas/<id>/meu-tcc/historico/` | Aluno | Sim | `UX-11`, `UX-16` |
| Minhas entregas e Envio | `/turmas/<id>/minhas-entregas/`, `/minhas-entregas/<id>/` | Aluno | Sim | `UX-07`, `UX-11`, `UX-14`, `UX-16` |
| Atas (Aluno / Orientando) | `/turmas/<id>/meu-tcc/atas/`, `/orientacoes/tcc/<id>/atas/` | Aluno, Orientador | Sim | `UX-11`, `N2-01` |
| Notificações | `/notificacoes/` | Aluno | Sim | `UX-11` |
| Perfil e Alterar senha | `/perfil/`, `/perfil/senha/` | Aluno, Membro Externo | Sim | `UX-07`, `UX-11` |
| Orientações | `/orientacoes/` | Orientador | Sim | `UX-01`, `UX-16` |
| Indicar aptidão | `/orientacoes/tcc/<id>/apto/` | Orientador | Não | — |
| Agendar defesa | `/defesas/agendar/` | Orientador | Sim | `UX-07`, `UX-11`, `UX-14` |
| Defesas (lista) | `/defesas/` | Aluno, Secretaria | Sim | `UX-01`, `UX-12`, `UX-16` |
| Sessão de defesa | `/defesas/<id>/` | Aluno, Orientador, Secretaria, Membro Externo | Sim | `UX-11`, `UX-12` |
| Histórico da defesa | `/defesas/<id>/historico/` | Aluno | Sim | `UX-01`, `UX-11` |
| Minhas bancas | `/minhas-bancas/` | Orientador, Membro Externo | Sim | `UX-01`, `UX-16` |
| Avaliação da banca | `/defesas/<id>/avaliacao/` | Orientador, Membro Externo | Sim | `UX-01`, `UX-11` |
| Critérios de avaliação | `/defesas/criterios/` | Orientador | Sim | `UX-01`, `UX-11` |
| Turmas / Nova / Arquivadas | `/turmas/`, `/turmas/nova/`, `/turmas/arquivadas/` | Professor da Disciplina | Sim | `UX-07`, `UX-11`, `UX-14` |
| Turma — Aba Alunos | `/turmas/<id>/` | Professor da Disciplina | Sim | `UX-10`, `UX-11`, `UX-15` |
| Matricular / Importar alunos | `/turmas/<id>/matricular/`, `/turmas/<id>/importar/` | Professor da Disciplina | Sim | `UX-07`, `UX-11`, `UX-14`, `UX-15` |
| Excluídos ou transferidos | `/turmas/<id>/excluidos-transferidos/` | Professor da Disciplina | Sim | `UX-11`, `UX-16` |
| Painel do aluno | `/turmas/<id>/alunos/<alu_id>/` | Professor da Disciplina | Sim | `UX-02`, `UX-11`, `UX-13`, `UX-16` |
| Turma — Aba Entregas e Acomp. | `/turmas/<id>/entregas/`, `/turmas/<id>/entregas/<id>/` | Professor da Disciplina | Sim | `UX-11`, `UX-15`, `UX-16` |
| Turma — Aba Defesas | `/turmas/<id>/defesas/` | Professor da Disciplina | Sim | `UX-01`, `UX-11` |
| Docentes | `/cadastros/docentes/` | Coordenador | Sim | `UX-01`, `UX-16` |
| Secretarias | `/cadastros/secretarias/` | Coordenador | Sim | `UX-16` |
| Membros externos / Form | `/cadastros/membros-externos/`, `/novo/`, `/<id>/editar/` | Coordenador, Secretaria, Orientador | Sim | `UX-01`, `UX-02`, `UX-07`, `UX-11`, `UX-16` |
| Aproveitamento de artigos | `/artigos/aproveitamento/` | Coordenador | Sim | `UX-01`, `UX-16` |
| Ouvintes das defesas | `/ouvintes-das-defesas/` | Secretaria | Sim | `UX-01`, `UX-12`, `UX-14`, `UX-16`, `N2-03` |
| Relatórios (hub vazio) | `/relatorios/` | Coordenador, Secretaria | Sim | `UX-04`, `UX-09`, `UX-10` |
| Relatórios (todos os 10 relatórios) | `/relatorios/<id>/` (`atividades-docente`, `membros-externos`, `producao-tccs`, `artigos`, `formacao-evasao`, `historico-nucomp`, `defesas-realizadas`, `turmas-alunos`, `aluno-orientador`, `horas-ouvintes`) | Coordenador, Secretaria | Sim | `UX-01`, `UX-03`, `UX-04`, `UX-09`, `UX-12`, `N2-04`, `N2-05` |
| Exportação PDF de relatórios | `/relatorios/<id>/exportar/pdf/` | Coordenador | Sim | `UX-05` |

---

## 4. Padrões transversais

Os problemas abaixo repetem-se em múltiplos módulos e devem ser corrigidos na camada compartilhada (`sigtcc/static/css/sigtcc.css`, `sigtcc/static/js/sigtcc.js`, `sigtcc/apps/cadastro/contexto.py` e `sigtcc/templates/includes/`) antes das correções pontuais.

### 4.1 Padrão único de tabela (`table.tabela`)
- **Problema atual:** `.drawer` fixo em `300px` + `.wrap { max-width: 1000px }` + `.tabela.larga { min-width: 1080px }` + `th { white-space: nowrap }` + `td.texto { min-width: 140px }` fazem com que qualquer tabela de 6 a 9 colunas estoure `1366×768` e `1920×1080`.
- **Padrão proposto (CSS único em `sigtcc.css`):**
  1. Ampliar `.wrap` para `max-width: 1200px` (e reduzir `.drawer` para `width: 256px` entre `901px` e `1440px`), recuperando `+44px` a `+200px` de largura útil sem sacrificar respiro.
  2. **Remover `min-width: 1080px` de `.tabela.larga`** no desktop; substituir por larguras proporcionais e classes utilitárias de coluna:
     - `.tabela th, .tabela td { padding: 8px 10px; vertical-align: top; }`
     - `.tabela th { white-space: normal; line-height: 1.25; }` (permite quebra de cabeçalhos longos como `Quantidade de Orientandos em TCC 1` ou `Estrato Qualis/CAPES` em 2 linhas, economizando ~80–120px por coluna).
     - `.tabela td.texto { min-width: 100px; max-width: 230px; overflow-wrap: break-word; }` (nunca `anywhere`, preservando palavras inteiras, mas limitando colunas de título/curso/instituição).
     - `.tabela .col-data { width: 96px; white-space: nowrap; }`
     - `.tabela .col-num { width: 72px; text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }`
     - `.tabela .col-status { width: 128px; }`
     - `.tabela .col-acoes { width: 1%; white-space: nowrap; }` com `.acoes.compactas { display: flex; flex-wrap: wrap; gap: 4px; max-width: 185px; }` e `.btn.sm { height: 30px; padding: 0 10px; font-size: 12px; }`.
  3. Para `390×844` (`@media (max-width: 600px)`): manter `.tabela-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }` com indicador visual sutil de rolagem (gradiente/borda direita) **e**, nas tabelas operacionais simples (3–6 colunas), opcionalmente aplicar padrão responsivo em blocos (`table.tabela-cards` via `data-label` no `<td>`) — ver `UX-16`.

### 4.2 Padrão único de selo de status com informação secundária (`.status-stack`)
- **Problema atual:** `Membros externos` deixa `<span class="chip">` + `<small>até ...</small>` inline (quebrando apenas quando o selo é longo, como `Aguardando Ativação`), enquanto `painel_aluno.html` usa `<br>` ad-hoc e `.fato span` estica o chip no grid.
- **Padrão proposto:**
  ```css
  .status-stack { display: inline-flex; flex-direction: column; align-items: flex-start; gap: 3px; }
  .status-stack small { font-size: 11px; color: var(--texto2); white-space: nowrap; line-height: 1.2; }
  .fato > span { display: block; font-size: 11px; color: var(--texto2); letter-spacing: .3px; }
  ```
  Aplicar `.status-stack` em todas as células que combinam selo de status + data/etiqueta secundária (`membros.html`, `painel_aluno.html`, `orientacoes.html`).

### 4.3 Padrão único de formulários, validação e acessibilidade (`includes/campo.html`)
- **Problema atual:** `aria-describedby` gerado pelo Django 5 aponta para `id_<campo>_helptext` e `id_<campo>_error` inexistentes no DOM; `--texto3` (`#80868b`) falha no contraste AA (`3,68:1`); `novalidate` oculta marcação visual de obrigatoriedade; dois formulários na mesma página (`Meu TCC`) geram `id="id_link"` duplicado.
- **Padrão proposto:**
  1. Atualizar `includes/campo.html` para emitir `id="{{ campo.id_for_label }}_helptext"` na `<div class="dica">` e `id="{{ campo.id_for_label }}_error"` na `<div class="msg-erro">`.
  2. Exibir indicador visual discreto de campo obrigatório quando `campo.field.required` (`<span class="req" aria-hidden="true">*</span>` junto ao `<label>`).
  3. Escurecer `--texto3` de `#80868b` para `#595d62` (contraste `6,58:1` em `#fff` e `6,24:1` em `#f8f9fa`).
  4. Adicionar `aria-hidden="true"` em todos os ícones puramente decorativos `<span class="ms">`.
  5. Escopar `.sub` em `sigtcc.css` para `.tabela .sub` (eliminando a faixa cinza no subtítulo da tela pública).

### 4.4 Padrão único de botões e alvos de toque
- **Problema atual:** `.btn` tem `height: 36px` e links de texto em `.login-card` têm `20,3px`, abaixo do mínimo recomendado de `44×44px` em dispositivos móveis (WCAG 2.5.5); em listas densas, botões `.btn` sem variante compacta empurram colunas.
- **Padrão proposto:**
  - Em desktop dentro de tabelas: usar `.btn.sm` (`height: 30px; padding: 0 10px; font-size: 12px;`) ou `.btn.txt.sm`.
  - Em `@media (max-width: 600px)` e dentro de `.login-card`: garantir `min-height: 44px` para `.btn` e `min-height: 44px; display: inline-flex; align-items: center;` para `.login-card .links a`.

### 4.5 Padrão único de cabeçalho de tela, "onde estou" e menu lateral
- **Problema atual:** `contexto.py` usa correspondência exata (`request.path == url`), apagando o item ativo do menu em qualquer rota filha (`/turmas/3/meu-tcc/`, `/defesas/2/`, `/relatorios/<id>/`); ausência de breadcrumb (`.crumb` do protótipo); e menu mobile (`<=900px`) não recolhe ao redimensionar nem ao pressionar `Escape`/clicar fora.
- **Padrão proposto:**
  1. Em `contexto.py`, calcular `ativo` por prefixo de rota/seção (`request.path == url or request.path.startswith(prefixo)`).
  2. Adicionar bloco `{% block migalhas %}{% endblock %}` na `.topbar` (reutilizando a classe `.crumb` do protótipo `prototipo_17_10.html`) ou linha discreta acima de `h2.pg` nas rotas filhas.
  3. Atualizar `sigtcc.js` para reagir a `matchMedia("(max-width: 900px)").addEventListener("change", ...)`, fechar com `Escape` e clique no backdrop semitransparente em mobile.

---

## 5. Achados

### UX-01 · Tabelas com rolagem horizontal em 1366×768 e 1920×1080
- **Origem:** P1
- **Tela / URL / perfil:** Transversal (14 telas medidas em 13 linhas da tabela abaixo, porque `Defesas` e `Defesas da turma` usam o mesmo parcial: `Orientações`, `Docentes`, `Membros externos`, `Aproveitamento de artigos`, `Defesas`, `Defesas da turma`, `Minhas bancas`, `Avaliação`, `Critérios de avaliação`, `Histórico da defesa`, `Ouvintes das defesas`, `Relatórios: Artigos`, `Painel de atividades por docente`, `Defesas realizadas no período`)
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H4 (Consistência e padrões), H8 (Estética e design minimalista), H6 (Reconhecimento em vez de memorização)
- **Severidade (0 a 4, escala de Nielsen):** 4
- **Evidência:**
  - [UX-01_p1_orientacoes_1366.png](capturas/UX-01_p1_orientacoes_1366.png)
  - [UX-01_p1_docentes_1366.png](capturas/UX-01_p1_docentes_1366.png)
  - [UX-01_p1_artigos_relatorio_1366.png](capturas/UX-01_p1_artigos_relatorio_1366.png)
  - [UX-01_p1_minhas_bancas_externo_1366.png](capturas/UX-01_p1_minhas_bancas_externo_1366.png)
  - [UX-01_p1_ouvintes_1366.png](capturas/UX-01_p1_ouvintes_1366.png)
  - [UX-01_p1_avaliacao_1366.png](capturas/UX-01_p1_avaliacao_1366.png)
  - [UX-01_p1_defesas_turma_1366.png](capturas/UX-01_p1_defesas_turma_1366.png)
  - [UX-01_p1_aproveitamento_1366.png](capturas/UX-01_p1_aproveitamento_1366.png)
- **Descrição:** Ao acessar listagens e relatórios em `1366×768` (e mesmo em `1920×1080`), o usuário encontra tabelas cortadas na borda direita sem indicação visual clara de rolagem horizontal. Quatro fatores combinados causam o transbordamento:
  1. `.drawer` fixo em `300px` deixa apenas `1018px` no `<main>` em `1366×768`;
  2. `.wrap` limita a largura máxima a `1000px` mesmo em `1920×1080` (onde `<main>` tem `1620px`);
  3. `.tabela.larga` impõe `min-width: 1080px`, tornando matematicamente impossível caber dentro de `.wrap` (`<=1000px`) em qualquer largura de tela;
  4. `.tabela th { white-space: nowrap }` força colunas numéricas curtas a terem `190px–242px` por causa do título do cabeçalho (`Quantidade de Orientandos em TCC 1`, `Estrato Qualis/CAPES`, `Horas complementares`), enquanto `.rel-menu` (ver `UX-04`) reduz a largura útil dos relatórios para `719,2px`.

  **Inventário completo de medições em 1366×768 e colunas antes/depois:**

  | # | Tela / URL | `wrap` vs `table` (1366×768) | Overflow | Colunas ANTES | Solução proposta e Colunas DEPOIS | Nível |
  |---|---|---|---|---|---|---|
  | 1 | `Orientações > Orientandos` (`/orientacoes/`) | `916,8px` vs `1295,4px` | **+378,6px** | `Nome do Aluno` \| `Curso` \| `Turma` \| `Título` \| `Modalidade` \| `Papel` \| `Status do TCC` \| `Status de envio das entregas` \| `Atas e ações` (9 col.) | **N0** não basta (9 col. em `1018px`). Fusão visual: fundir `Curso` e `Modalidade` como subtítulo sob `Turma` e `Título`, e `Papel` sob `Nome do Aluno`; detalhes de entregas em `<details>` expansível `"Entregas (N)"` na coluna `Status do TCC` ou segunda linha: `Aluno (e Papel)` \| `Turma e Curso` \| `Título (e Modalidade)` \| `Status e Entregas` \| `Atas e ações` (5 col.) | **N0** (fusão visual; a US-18 não enumera as colunas de Orientandos) |
  | 2 | `Relatório: Artigos` (`/relatorios/artigos/`) | `719,2px` vs `1253,3px` | **+534,0px** | `Título do TCC` \| `Aluno` \| `Orientador` \| `Veículo` \| `Estrato Qualis/CAPES` \| `Status de Submissão` \| `Aproveitamento` \| `Link ou DOI` (8 col.) | Remoção de `.rel-menu` (+284px -> `1003px`, até `1140px` com `.wrap` 1200px) + quebra de `<th>` (**N0**) reduz para ~`1060px`. **N1** para caber em `1366×768`: `Título do TCC` \| `Aluno e Orientador` (2ª linha) \| `Veículo e Qualis` (2ª linha) \| `Submissão` \| `Aproveitamento` \| `Link ou DOI` (`abrir`) (6 col.) | **N1** (US-88) |
  | 3 | `Docentes` (`/cadastros/docentes/`) | `1000,0px` vs `1189,1px` | **+189,1px** | `Nome` \| `E-mail Institucional` \| `Titulação` \| `Curso de Lotação` \| `Papéis` \| `Status da Conta` \| `Orientandos (TCC 1 / TCC 2)` \| `Ações` (8 col.) | **N0** (`.wrap` 1200px, `.drawer` 256px, quebra de `<th>`) + fusão visual: `Nome e E-mail` \| `Curso e Titulação` \| `Papéis` \| `Status da Conta` \| `Orientandos (TCC 1 / TCC 2)` \| `Ações` (6 col.) | **N0** (a US-03, passo 2, não enumera as colunas) |
  | 4 | `Painel de atividades por docente` (`/relatorios/atividades-docente/`) | `719,2px` vs `1077,2px` | **+358,0px** | `Docente` \| `Curso` \| `Quantidade de Orientandos em TCC 1` \| `Quantidade de Orientandos em TCC 2` \| `Quantidade de Coorientações` \| `Total de Bancas` (6 col.) | **N0 puro resolve:** removendo `.rel-menu` (`UX-04`), alargando `.wrap` para `1200px`, reduzindo `.drawer` para `256px` e permitindo quebra em 2–3 linhas nos `<th>` (`Orientandos TCC 1`, ou `Quantidade de Orientandos em TCC 1` com `white-space: normal; max-width: 115px`), as 6 colunas cabem em ~`890px` sem alterar nenhuma coluna! | **N0** |
  | 5 | `Defesas` (`/defesas/`) e `Defesas da turma` (`/turmas/<id>/defesas/`) | `932,0px` (Aluno) / `1000,0px` (Prof.) / `841,6px` (Sec.) vs `1080,0px` | **+80,0px a +238,4px** | `Data` \| `Horário` \| `Aluno` \| `Título` \| `Orientador` \| `Local ou Link` \| `Status` (7 col.) | **N0 puro resolve:** remover `.tabela.larga { min-width: 1080px }`, `padding: 8px 10px`, `.col-data` (`90px`), `.col-hora` (`95px`), `Local ou Link` com `max-width: 175px` e `overflow-wrap: break-word` (removendo `.tabela td.link { white-space: nowrap }` que trava URLs longas), `Status` (`115px`), e ampliar `.wrap` para `1160px` / `.drawer` `256px`. Mantém as 7 colunas exatas. | **N0** |
  | 6 | `Minhas bancas` (`/minhas-bancas/`) | `932,0px` / `841,6px` vs `1080,0px` | **+148,0px / +238,4px** | `Data` \| `Horário` \| `Papel na banca` \| `Aluno` \| `Título` \| `Status` \| `Avaliação` \| `Ações` (8 col.) | **N0** (tirar `min-width: 1080px`, usar `.btn.sm` e `.acoes.compactas` com `2` linhas de botões, `<th>` quebrado) ainda fica justo para 8 colunas em `1018px`. Fusão visual: `Data` + `Horário` na mesma célula (2ª linha menor) -> 7 colunas cabem em `~920px`. | **N0** (a US-25, passo 2, não enumera as colunas de Minhas bancas) |
  | 7 | `Avaliação` (`/defesas/<id>/avaliacao/`) | `826,4px` vs `1080,0px` | **+253,6px** | `Componente` \| `Critério` \| `Peso` \| `Conceito` \| `Nota` \| `Observações` (6 col.) | **N0 puro resolve:** remover `min-width: 1080px`, fixar `Componente` (`92px`), `Peso` (`52px`), `Conceito` (`130px`), `Nota` (`82px` em vez dos `212,8px` atuais!), `Critério` (`220px`), `Observações` (`220px`, `textarea` 2 linhas). Total `~800px`. | **N0** |
  | 8 | `Critérios de avaliação` (`/defesas/criterios/`) | `826,4px` vs `1080,0px` | **+253,6px** | `Componente` \| `Critério` \| `Peso` \| `Exemplar` \| `Competente` \| `Necessita de Trabalho` (6 col.) | **N0 puro resolve:** remover `min-width: 1080px`, fixar `Componente` (`96px`), `Peso` (`52px`), `Critério` (`170px`) e dividir o restante igualmente entre as 3 colunas de descritores (`~210px` cada com `.wrap` `1160px`). | **N0** |
  | 9 | `Histórico da defesa` (`/defesas/<id>/historico/`) | `980,0px` vs `1080,0px` | **+100,0px** | `Data e hora` \| `Sessão` \| `Evento` \| `Detalhes` \| `Responsável` \| `Justificativa` (6 col.) | **N0 puro resolve:** remover `min-width: 1080px` + `.wrap` `1160px` + `padding: 8px 10px`. Total `~920px`. | **N0** |
  | 10 | `Ouvintes das defesas` (`/ouvintes-das-defesas/`) | `841,6px` vs `1080,0px` | **+238,4px** | `Nome Completo` \| `Matrícula` \| `Título` \| `Aluno` \| `Orientador` \| `Data da defesa` \| `Horas complementares` (7 col.) | **N0 puro resolve:** remover `min-width: 1080px`, permitir quebra em `<th>` (`Horas complementares` passa de `160px` para `95px`), `Data da defesa` (`96px`), `Matrícula` (`96px`), `.drawer` `256px` e `.wrap` `1160px`. Total `~960px`. | **N0** |
  | 11 | `Aproveitamento de artigos` (`/artigos/aproveitamento/`) | `1000,0px` vs `1060,8px` | **+60,8px** | `Aluno` \| `Orientador` \| `Título do TCC` \| `Veículo de Publicação` \| `Estrato Qualis/CAPES` \| `Link ou DOI` \| `Aproveitamento` \| `Ações` (8 col.) | **N0 puro resolve:** quebra de `<th>` (`Estrato Qualis/CAPES` cai de `150,7px` para `96px`; `Veículo de Publicação` cai para `125px`), `.btn.sm` para `Homologar`/`Recusar`, `.wrap` `1160px`. Total `~940px`. | **N0** |
  | 12 | `Defesas realizadas no período` (`/relatorios/defesas-realizadas/`) | `719,2px` vs `840,0px` | **+120,8px** | `Data/Horário` \| `Aluno` \| `Orientador` \| `Banca` \| `Modalidade do TCC` \| `Parecer` (6 col.) | **N0 puro resolve:** remoção de `.rel-menu` (`UX-04`) dá `1003px–1140px` úteis; `840px` cabe com folga (`~200px` de sobra). | **N0** |
  | 13 | `Membros externos` (`/cadastros/membros-externos/`) | `1000,0px` (Coord.) / `841,6px` (Sec.) vs `998,4px` / `958,3px` | **+116,7px** (Sec.) | `Nome Completo` \| `E-mail` \| `Titulação` \| `Instituição de Origem` \| `Acesso` \| `Ações` (6 col.) | **N0** (`.drawer` `256px`, `.wrap` `1160px`, `P2` empilhando selo+data reduz `Acesso` de `189,9px` para `145px`, `.btn.sm`) já reduz para `~870px`. Fusão aplicada para manter o padrão: `E-mail` em 2ª linha menor sob `Nome Completo`: `Nome Completo e E-mail` \| `Titulação` \| `Instituição de Origem` \| `Acesso` \| `Ações` (5 col.). | **N1** (US-05, passo 2) |

  *(As demais tabelas avaliadas — `Secretarias` 998,4px, `Entregas` 998,4px, `Minhas entregas` 930,4px, `Acompanhamento de entrega` 824,8px, `Painel do aluno > Entregas` 451px, `Avaliação da banca` no detalhe da sessão 791,2px, `Histórico de Status` 896,8px, `Participação de Membros Externos` 717,6px, `Produção de TCCs` 717,6px, `Formação e evasão` 717,6px, `Histórico NUCOMP` 717,6px, `Turmas e alunos` 717,6px, `Aluno e orientador` 702,4px, `Horas complementares de ouvintes` 717,6px — cabem em `1366×768` quando em página cheia, mas algumas falham em `390×844`, tratado em `UX-16`.)*

- **Impacto no usuário:** Em `1366×768` e `1920×1080`, usuários precisam rolar horizontalmente dentro da caixa da tabela para descobrir botões de ação (`Alterar`, `Inativar`, `Avaliar`, `Homologar`, `Agendar defesa`, `Prorrogar`) ou o `Status` das sessões, gerando sensação de página quebrada e erro de omissão.
- **Solução proposta:** Aplicar o padrão único de tabela (Seção 4.1 — medidas **N0** primeiro: `.drawer { width: 256px; }` entre 901–1440px, `.wrap { max-width: 1200px; }`, remoção de `.tabela.larga { min-width: 1080px }`, `padding: 8px 10px`, `th { white-space: normal; }`, `td.link { white-space: normal; word-break: break-word; }` e `.btn.sm`) e aplicar a fusão visual de colunas, por decisão do time (padrão único), em `Orientações > Orientandos`, `Docentes`, `Minhas bancas`, `Membros externos` e `Relatório: Artigos`. Exportações PDF, CSV e XLSX mantêm todas as colunas originais.
- **Critério de aceite:** Em `1366×768` e `1920×1080`, todas as 13 tabelas acima têm `table.scrollWidth <= wrap.clientWidth` (0px de overflow horizontal) e exibem todas as ações sem corte lateral.
- **Arquivos prováveis:** `sigtcc/static/css/sigtcc.css`, `sigtcc/templates/cadastro/orientacao/orientacoes.html`, `sigtcc/templates/cadastro/contas/docentes.html`, `sigtcc/templates/cadastro/contas/membros.html`, `sigtcc/templates/cadastro/orientacao/aproveitamento.html`, `sigtcc/templates/defesa/_tabela_defesas.html`, `sigtcc/templates/defesa/minhas_bancas.html`, `sigtcc/templates/defesa/avaliacao.html`, `sigtcc/templates/defesa/criterios.html`, `sigtcc/templates/defesa/historico.html`, `sigtcc/templates/defesa/ouvintes_das_defesas.html`, `sigtcc/apps/relatorios/services_relatorios.py`, `sigtcc/templates/relatorios/_tabela.html`.
- **Impacto nas US:** **N1** no conjunto. As fusões em `Orientações`, `Docentes` e `Minhas bancas` são **N0**, porque as US-18, US-03 e US-25 não enumeram as colunas dessas telas. As fusões em `Membros externos` (US-05, passo 2) e `Relatório: Artigos` (US-88, passo 5) são **N1**, porque essas US listam as colunas. O DS-79 cita os campos em `montarLinhas(artigos)`; os campos continuam os mesmos (só a apresentação muda), então o diagrama não muda. As demais tabelas são **N0** (só CSS).
- **Ajuste na US (só N1):**
  - **US-05**, passo 2: trocar `"O sistema exibe a lista (Nome Completo, E-mail, Titulação, Instituição de Origem e Acesso) e o botão Cadastrar membro externo."` por `"O sistema exibe a lista (Nome Completo com o E-mail abaixo, Titulação, Instituição de Origem e Acesso) e o botão Cadastrar membro externo."`
  - **US-88**, passo 5: trocar `"e as colunas Título do TCC, Aluno, Orientador, Veículo, Estrato Qualis/CAPES, Status de Submissão, Aproveitamento (Em Análise, Homologado ou Recusado) e Link ou DOI"` por `"e as colunas Título do TCC, Aluno (com o Orientador abaixo), Veículo (com o Estrato Qualis/CAPES abaixo), Status de Submissão, Aproveitamento (Em Análise, Homologado ou Recusado) e Link ou DOI"`. A exportação mantém todas as colunas separadas.

---

### UX-02 · Coluna Acesso em Membros externos (e selos com data) sem alinhamento empilhado único
- **Origem:** P2
- **Tela / URL / perfil:** `Membros externos` (`/cadastros/membros-externos/` — Coordenador, Secretaria, Orientador, Professor da Disciplina) e `Painel do aluno > Entregas` (`/turmas/<id>/alunos/<alu_id>/` — Professor da Disciplina)
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H4 (Consistência e padrões), H8 (Estética e design minimalista)
- **Severidade (0 a 4, escala de Nielsen):** 2
- **Evidência:** [UX-02_p2_membros_externos_acesso_1366.png](capturas/UX-02_p2_membros_externos_acesso_1366.png)
- **Descrição:** Na coluna `Acesso` de `/cadastros/membros-externos/` (largura `189,9px`), `membros.html` renderiza `<span class="chip ...">{{ linha.status }}</span> <small>até {{ data }}</small>` inline. Quando o status é curto (`Ativa`, `47px`; `Expirada`, `66px`), o selo e `"até DD/MM/AAAA"` ficam lado a lado; quando o status é longo (`Aguardando Ativação`, `135px`), a palavra `"até"` permanece na 1ª linha ao lado do selo e `"31/03/2027"` quebra sozinho para a linha inferior, criando desalinhamento vertical entre as linhas da tabela.
  *Verificação em outras telas:* o mesmo padrão de selo + data aparece em `sigtcc/templates/cadastro/turmas/painel_aluno.html` (linha 77, tabela `Entregas`), onde foi usado `<br><small class="muted">` manualmente. Em `orientacoes.html` (linha 76), a pílula `Arquivada` usa `<br>` abaixo do nome da turma.
- **Impacto no usuário:** Dificulta a varredura vertical rápida das datas de validade (os olhos precisam alternar entre leitura horizontal e quebrada) e desperdiça largura horizontal preciosa na tabela de Membros externos.
- **Solução proposta:** Adotar a classe transversal `.status-stack` (Seção 4.2):
  ```css
  .status-stack { display: inline-flex; flex-direction: column; align-items: flex-start; gap: 3px; }
  .status-stack small { font-size: 11px; color: var(--texto2); white-space: nowrap; line-height: 1.2; }
  ```
  Em `membros.html` (linha 28) e `painel_aluno.html` (linha 77), envolver o chip e o `<small>` em `<div class="status-stack">...</div>`, garantindo sempre o selo em cima e a data completa (`até DD/MM/AAAA`) alinhada à esquerda logo abaixo.
- **Critério de aceite:** Em `Membros externos` e `Painel do aluno > Entregas`, todas as linhas exibem o selo na primeira linha e a data completa na segunda linha, com o mesmo alinhamento esquerdo independente do comprimento do texto do status.
- **Arquivos prováveis:** `sigtcc/static/css/sigtcc.css`, `sigtcc/templates/cadastro/contas/membros.html`, `sigtcc/templates/cadastro/turmas/painel_aluno.html`.
- **Impacto nas US:** **N0** — alteração puramente visual/de layout; os mesmos dados (`Status` e `até DD/MM/AAAA`) permanecem visíveis na mesma coluna.

---

### UX-03 · Gráficos dos relatórios ilegíveis e ausência de visão de dashboard
- **Origem:** P3
- **Tela / URL / perfil:** Todos os 10 relatórios em `/relatorios/<id>/` (especialmente `/relatorios/historico-nucomp/`) — Coordenador, Secretaria, Professor da Disciplina, Docente
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H2 (Correspondência entre sistema e mundo real), H8 (Estética e design minimalista), H6 (Reconhecimento em vez de memorização)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:**
  - [UX-03_p3_historico_nucomp_grafico_1366.png](capturas/UX-03_p3_historico_nucomp_grafico_1366.png)
  - [UX-03_p3_formacao_evasao_1366.png](capturas/UX-03_p3_formacao_evasao_1366.png)
- **Descrição:**
  1. Em **Histórico de indicadores do NUCOMP**, `_grafico_linhas.html` plota 4 séries (`Alunos Vinculados`, `Defesas Realizadas`, `Artigos Publicados`, `Desistências`) no mesmo SVG (`viewBox="0 0 640 240"`) e no mesmo eixo linear (de `0` a `46` em `Todos` ou `0` a `29` em `Engenharia de Computação`). As séries com valores `0` e `1` ficam achatadas na linha inferior e seus rótulos `<text>` colidem exatamente nas mesmas coordenadas (`x=645` em `2025/2`, `x=964,1` em `2026/1`, `x=1283,3` em `2026/2`), formando um borrão ilegível.
  2. Em **Artigos**, **Defesas realizadas no período**, **Turmas e alunos**, **Aluno e orientador** e **Horas complementares de ouvintes** (5 dos 10 relatórios), não há nem cartões de KPIs nem gráfico — o usuário cai direto em tabelas densas.
  3. Os demais relatórios usam apenas barras horizontais simples, sem variedade nem resumos proporcionais.
  4. Nos KPIs de `Painel de atividades`, `Participação de Membros Externos` e `Histórico NUCOMP`, ocorre erro de concordância numérica quando o valor é `1` (`"1 Bancas"`, `"1 Docentes do NUCOMP"`, `"1 Defesas"`).
- **Impacto no usuário:** O coordenador não consegue ler os valores de defesas, artigos e desistências no gráfico histórico e perde a visão gerencial rápida ("bater o olho e entender") exigida em um dashboard.
- **Solução proposta:** Adotar layout padrão de **dashboard** em todos os relatórios: **(1) Cartões de indicadores (KPIs) no topo** (4 cards por linha em desktop com `.kpis { grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); }`, exibindo valor + comparação com período anterior quando aplicável e pluralização correta), **(2) Painel visual com gráfico adequado ao dado** em SVG/HTML puro sem libs externas pesadas (`.dash-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 16px; margin-bottom: 20px; }` empilhando em `<900px`), e **(3) Tabela de pré-visualização abaixo**.

  **Especificação detalhada para o *Histórico de indicadores do NUCOMP*:**
  - *Verificação no código (`services_relatorios.py`, linhas 816–851):* No mesmo período `(ano, semestre)`, `Alunos Vinculados` conta vínculos `AlunosTurmas` do período (`46` em `2026/2` `Todos`; `11` em `2026/1`); `Defesas Realizadas` conta `Defesas` com status `REALIZADA` das turmas do período (`1` em `2026/2`; `1` em `2026/1`); `Desistências` conta transições para `DESISTENTE` em `HistoricoStatusTCC` das turmas do período (`0` em `2026/2`; `1` em `2026/1`). Como `Defesas Realizadas` e `Desistências` são subconjuntos disjuntos dos alunos vinculados (calculando `Demais = max(0, Vinculados - Defesas - Desistências)`), eles formam **partes exatas de um mesmo todo**. Já `Artigos Publicados` (`1` em `2026/2`) pode se sobrepor a alunos com defesa ou em curso, portanto **não entra na pizza**.
  - *Composição do dashboard do Histórico NUCOMP:*
    - **Topo (4 KPIs do período mais recente, com variação vs período anterior):** `Vinculados` (`46`, `+35 vs 2026/1`), `Defesas Realizadas` (`1`, `= vs 2026/1`), `Artigos Publicados` (`1`, `+1 vs 2026/1`), `Desistências` (`0`, `-1 vs 2026/1`).
    - **Esquerda — Gráfico de Pizza (SVG `<circle stroke-dasharray>` ou arcos `<path>`):** representa os `Alunos Vinculados` do período selecionado/mais recente divididos em 3 fatias: `Defesas Realizadas` (verde `#137333`), `Desistências` (vermelho `#c5221f`) e `Demais vinculados (em andamento / sem proposta / outros)` (azul `#1967d2`), com legenda lateral contendo rótulo, valor absoluto e percentual (`ex.: Demais: 45 (97,8%)`, `Defesas: 1 (2,2%)`, `Desistências: 0 (0,0%)`). Incluir seletor simples opcional de período para a pizza (padrão: último período da tabela).
    - **Direita — Evolução entre os períodos em dois blocos de colunas/barras por período com escalas independentes:**
      - Bloco superior: **Colunas verticais** de `Alunos Vinculados` por período (`2025/2: 1`, `2026/1: 11`, `2026/2: 46`), escala própria `0–50`, valor sempre acima da barra (`y - 6`).
      - Bloco inferior: **Barras agrupadas por período** para `Defesas Realizadas` (verde), `Artigos Publicados` (teal) e `Desistências` (vermelho), escala própria `0–max(desfechos)` (ex.: `0–2`), com barras lado a lado dentro de cada período (deslocamento horizontal fixo `-16px`, `0`, `+16px`) para que os rótulos numéricos nunca se sobreponham.

  **Variedade de gráficos justificada relatório por relatório (todos os 10):**

  | Relatório | KPIs no topo | Tipo(s) de gráfico proposto(s) | Justificativa IHC |
  |---|---|---|---|
  | 1. `Painel de atividades por docente` | `Docentes`, `Orientações`, `Coorientações`, `Bancas` | **Barras agrupadas horizontais** por docente (`Orientações`, `Coorientações`, `Bancas`) na visão gestão; **Rosca** de composição das atividades quando filtrado em 1 docente | Compara cargas múltiplas por pessoa sem somar alhos com bugalhos; na visão individual mostra proporção de atuação |
  | 2. `Participação de Membros Externos` | `Docentes do NUCOMP`, `Membros Externos`, `Instituições Externas` | **Rosca** (`Docentes NUCOMP` vs `Membros Externos` — 2 fatias, % dos participantes efetivos) + **Barras horizontais** por `Instituição de Origem` | Separa a proporção interno/externo (parte de um todo) do ranking categórico de instituições |
  | 3. `Produção de TCCs` | `Total de Trabalhos`, `Ativos`, `Com Sucesso`, `Sem Sucesso` | **Barras horizontais agrupadas ou empilhadas** (`Ativos`, `Com Sucesso`, `Sem Sucesso`) por agrupamento (`Curso`, `Área` ou `Modalidade`), mais **Pizza** de participação no total quando agrupado por `Curso` ou `Modalidade` (2–3 fatias) | Permite comparar tanto volume total quanto taxa de sucesso por categoria |
  | 4. `Artigos` | `Artigos`, `Publicados`, `Homologados`, `Em Análise` | **Rosca** por `Status de Submissão` (máx. 5 fatias com % e contagem) + **Barras horizontais** por `Estrato Qualis/CAPES` | Comunica o funil de publicação científica e a qualidade (Qualis) de forma imediata |
  | 5. `Formação e evasão` | `Matriculados`, `Sem Proposta`, `Ativos`, `Com Sucesso`, `Sem Sucesso` | **Barra 100% empilhada** comparando cursos (`Todos`), ou **Pizza** das 4 situações mutuamente exclusivas quando filtrado para 1 curso | `Matriculados = Sem Proposta + Ativos + Com Sucesso + Sem Sucesso` é uma partição exata de 100% |
  | 6. `Histórico de indicadores do NUCOMP` | `Vinculados`, `Defesas`, `Artigos`, `Desistências` (com Δ vs período anterior) | **Pizza** do período (Vinculados = Defesas + Desistências + Demais) + **Colunas/Barras por período** em 2 escalas separadas (Vinculados vs Desfechos/Artigos) | Elimina achatamento e sobreposição de rótulos mantendo partição matematicamente válida na pizza |
  | 7. `Defesas realizadas no período` | `Defesas Realizadas`, `Aprovados`, `Aprovados p/ TCC 2`, `Reprovados` | **Rosca** por `Parecer` + **Barras horizontais** por `Modalidade` (`Monografia` vs `Artigo`) | Resume desfechos das bancas do período antes da lista detalhada |
  | 8. `Turmas e alunos` | `Turmas`, `Total de Alunos`, `Em Situação Crítica` | **Barras horizontais empilhadas** por turma (`Regulares` vs `Críticos: Reprovado/Desistente/Jubilado`) | Destaca imediatamente quais turmas concentram evasão ou reprovação |
  | 9. `Aluno e orientador (apoio à matrícula)` | `Alunos TCC 1`, `Aprovados p/ TCC 2`, `Sem Orientador` | **Rosca** de `Status do TCC` na coorte (máx. 4–5 fatias: Aprovado p/ TCC 2, Em Andamento, Sem Proposta, Outros) | Evidencia de imediato a proporção apta para matrícula em TCC 2 |
  | 10. `Horas complementares de ouvintes` | `Presenças`, `Total de Horas`, `Ouvintes Distintos` | **Barras horizontais** com Top 10 ouvintes por carga horária acumulada | Identifica rapidamente quem já atingiu mais horas sem precisar somar linhas repetidas na tabela |

- **Critério de aceite:** Em `/relatorios/historico-nucomp/` (tanto com `Engenharia de Computação` quanto `Todos`), a pizza exibe apenas `Defesas Realizadas`, `Desistências` e `Demais` somando 100% de `Alunos Vinculados`, os gráficos de evolução exibem todas as barras e rótulos legíveis sem nenhuma sobreposição (`0` colisões de bounding box entre `<text>`), e todos os 10 relatórios exibem KPIs + gráfico(s) acima da tabela.
- **Arquivos prováveis:** `sigtcc/apps/relatorios/graficos.py`, `sigtcc/apps/relatorios/services_relatorios.py`, `sigtcc/apps/relatorios/services_operacionais.py`, `sigtcc/templates/relatorios/relatorios.html`, novos templates `_grafico_pizza.html`, `_grafico_colunas.html`, `_grafico_agrupado.html`, `sigtcc/static/css/sigtcc.css`.
- **Impacto nas US:** **N0** — gráficos extras e cartões de indicadores são elementos visuais de dashboard; a tabela de pré-visualização, colunas, filtros, regras e exportações exigidas pelas US permanecem intactos.

---

### UX-04 · Lista de relatórios como segundo menu lateral
- **Origem:** P4
- **Tela / URL / perfil:** `Relatórios` (`/relatorios/` e `/relatorios/<id>/`) — Coordenador de Curso, Secretaria, Professor da Disciplina, Docente
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H8 (Estética e design minimalista), H4 (Consistência e padrões), H7 (Flexibilidade e eficiência de uso)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:**
  - [UX-04_p4_relatorios_segundo_menu_1366.png](capturas/UX-04_p4_relatorios_segundo_menu_1366.png)
  - [UX-04_p4_relatorios_menu_horizontal_390.png](capturas/UX-04_p4_relatorios_menu_horizontal_390.png)
- **Descrição:** Na tela `/relatorios/`, há duas colunas de navegação lado a lado em `1366×768`: o menu lateral principal (`.drawer`, `300px`) e a lista secundária interna (`.rel-menu`, `260px` + `24px` de gap), restando apenas `719,2px` para todo o relatório (KPIs, filtros, gráfico e tabela). Quando nenhum relatório está selecionado, o usuário vê um grande espaço em branco com o texto `"Selecione um relatório na lista"`. Em `390×844`, `.rel-menu` vira uma faixa horizontal de `76,9px` com scroll que mostra apenas `1,5` item por vez, ocultando os demais relatórios.
- **Impacto no usuário:** Poluição visual (dupla navegação lateral), desperdício de espaço horizontal que provoca overflow em `Artigos`, `Painel de atividades` e `Defesas realizadas`, e baixa descobribilidade dos 10 relatórios no celular.
- **Solução proposta:**
  1. **Mover a lista de relatórios para subitens do item `Relatórios` (seção `Gestão`) no menu lateral principal**, removendo a coluna `.rel-menu` e definindo `.rel-layout { display: block; }` para o relatório ocupar 100% da largura de `.wrap` (até `1200px`).
  2. **Comportamento de abrir/fechar e item ativo:**
     - Renderizar `Relatórios` na seção `Gestão` como um grupo expansível (ex.: `<div class="dr-grupo">` com link principal `/relatorios/` + botão toggle `aria-expanded` ou `<details class="dr-detalhes">` aberto automaticamente quando `request.path` inicia com `/relatorios/`).
     - Em telas fora de `/relatorios/`, os subitens começam recolhidos (para manter o menu limpo); ao clicar para expandir ou navegar para qualquer relatório, o grupo abre e o subitem do relatório ativo recebe a classe `.dr-subitem.ativo` com `aria-current="page"`.
  3. **Tela `/relatorios/` quando nenhum relatório está selecionado:** manter o texto literal `"Selecione um relatório na lista"` como título da tela (decisão do time, para não alterar a mensagem das US-48, US-49, US-34 e US-35) e, abaixo dele, substituir o espaço vazio por uma grade de **cartões de catálogo** (`.blocos` / `.rel-cards`, 2 a 3 colunas no desktop, 1 no mobile), onde cada cartão mostra o nome, o ícone e a descrição (`MR08`–`MR18`) de cada relatório permitido ao perfil, com link direto para `/relatorios/<id>/`.
  4. **Comportamento em tela pequena (`<= 900px`, incluindo `390×844`):** no drawer móvel, os subitens de `Relatórios` empilham verticalmente indentados (`padding-left: 44px`) dentro do menu lateral único, sem barra horizontal; e a grade de cartões em `/relatorios/` empilha em 1 coluna legível.
  5. **Visibilidade exata dos subitens por perfil:**

| Perfil | Subitens exibidos em `Gestão > Relatórios` | Quantidade |
|---|---|---:|
| **Coordenador de Curso** | 1. Painel de atividades por docente · 2. Participação de Membros Externos · 3. Produção de TCCs · 4. Artigos · 5. Formação e evasão · 6. Histórico de indicadores do NUCOMP · 7. Defesas realizadas no período · 8. Turmas e alunos · 9. Aluno e orientador (apoio à matrícula) · 10. Horas complementares de ouvintes | **10** |
| **Secretaria** | 1. Painel de atividades por docente · 2. Participação de Membros Externos · 3. Defesas realizadas no período · 4. Turmas e alunos · 5. Aluno e orientador (apoio à matrícula) · 6. Horas complementares de ouvintes | **6** |
| **Professor da Disciplina** (sem coordenação) | 1. Painel de atividades por docente · 2. Defesas realizadas no período · 3. Turmas e alunos · 4. Aluno e orientador (apoio à matrícula) · 5. Horas complementares de ouvintes | **5** |
| **Docente comum** | 1. Painel de atividades por docente | **1** |
| **Aluno / Membro Externo** | Item `Relatórios` não é exibido | **0** |

- **Critério de aceite:** Em `1366×768`, `/relatorios/<id>/` não exibe segunda coluna lateral (`.rel-menu` ausente), o relatório ocupa a largura útil completa de `.wrap` (`>= 1000px`), o subitem ativo aparece destacado no menu lateral sob `Gestão > Relatórios`, e `/relatorios/` sem seleção exibe o título `"Selecione um relatório na lista"` e, abaixo, os cartões dos relatórios permitidos ao perfil.
- **Arquivos prováveis:** `sigtcc/apps/cadastro/contexto.py`, `sigtcc/apps/relatorios/menu.py`, `sigtcc/templates/includes/menu_lateral.html`, `sigtcc/templates/relatorios/relatorios.html`, `sigtcc/static/css/sigtcc.css`.
- **Impacto nas US:** **N1** — A informação e o caminho continuam acessíveis sem mudar regras, filtros, permissões, colunas ou fluxo lógico; porém os passos 1 e 2 das US de relatórios citam "tela Relatórios, com a lista de relatórios" e, nas US-48, US-49, US-34 e US-35, o passo 2 cita explicitamente "lista de relatórios à esquerda e a mensagem 'Selecione um relatório na lista'". *Conferência dos Diagramas de Sequência TP4:* em `DS-76` (`ConsultarAtividadesDocente`), passo 1, há a nota `(Gestão > Relatórios > seleciona o relatório na lista)`; nos diagramas `DS-77` a `DS-85` há apenas `1: abrirRelatorio(tipo)`. Como a tela `/relatorios/` continua existindo exibindo os cartões de seleção (além dos subitens como atalho no menu lateral), o diagrama `DS-76` (`abrirRelatorio(tipo)`) continua tecnicamente válido. *(Decisão do time, 11/12/2026: a mensagem "Selecione um relatório na lista" é mantida como título acima dos cartões; assim o achado continua N1 e a nota do DS-76 segue válida, porque os cartões são a lista.)*
- **Ajuste na US (só N1):**
  - **US-31, US-47, US-33, US-88, US-32, US-89 (passos 1 e 2):** trocar `"1. No menu lateral, na área Gestão, o [Docente/Coordenador] seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o [Docente/Coordenador] seleciona [Nome do Relatório]."` por `"1. No menu lateral, na área Gestão, o usuário expande Relatórios e seleciona diretamente [Nome do Relatório] (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o usuário seleciona [Nome do Relatório]."`
  - **US-48, US-49, US-34, US-35 (passos 1, 2 e 3):** trocar `"1. No menu lateral, na seção Gestão, a Secretaria acessa Relatórios. 2. O sistema exibe a lista de relatórios à esquerda e a mensagem 'Selecione um relatório na lista'. 3. A Secretaria seleciona [Nome do Relatório]."` por `"1. No menu lateral, na seção Gestão, a Secretaria expande Relatórios e seleciona diretamente [Nome do Relatório] (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os relatórios disponíveis ao perfil em cartões e a mensagem 'Selecione um relatório na lista'. 3. A Secretaria seleciona [Nome do Relatório]."`

---

### UX-05 · PDF dos relatórios sem papel timbrado institucional e sem numeração de páginas
- **Origem:** P5
- **Tela / URL / perfil:** Exportação PDF de qualquer relatório (`/relatorios/<id>/exportar/pdf/`) — Coordenador, Secretaria, Professor da Disciplina, Docente
- **Larguras em que ocorre:** Documento PDF A4 paisagem (independente de viewport)
- **Heurística de Nielsen:** H4 (Consistência e padrões), H2 (Correspondência entre sistema e mundo real)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:** Comparação direta entre os PDFs gerados em teste (`relatorio-historico-nucomp-20261211-1636.pdf` e `relatorio-atividades-docente-20261211-1629.pdf`, este com 5 páginas sem rodapé; os arquivos não foram salvos em `docs/ux/` e podem ser gerados de novo pela exportação), `sigtcc/templates/relatorios/pdf/relatorio.html`, `sigtcc/templates/defesa/pdf/_cabecalho.html`, `docs/Modelo Ata final.pdf` e `docs/Modelo Folha de Aprovacao.pdf`.
- **Descrição:** O template `sigtcc/templates/relatorios/pdf/relatorio.html` imprime apenas uma linha de texto simples à esquerda (`Universidade do Estado do Amazonas – Escola Superior de Tecnologia`) sem os logotipos oficiais da UEA e da EST, sem o bloco centralizado de 3 linhas (`UEA / EST / Curso ou NUCOMP`) e sem numeração de páginas no rodapé (prejudicando relatórios multipágina como o *Painel de atividades por docente*, que gerou 5 páginas sem número de página).
- **Impacto no usuário:** Documentos exportados para atas de colegiado, auditoria ou arquivo acadêmico carecem de padronização institucional e de paginação rastreável.
- **Solução proposta:**
  1. Reutilizar `{% include "defesa/pdf/_cabecalho.html" %}` em `sigtcc/templates/relatorios/pdf/relatorio.html`, passando `cabecalho_linhas` no contexto de `exportacao._pdf()`:
     - Linha 1: `"Universidade do Estado do Amazonas - UEA"`
     - Linha 2: `"Escola Superior de Tecnologia - EST"`
     - Linha 3: `f"Curso de {nome_curso}"` quando o filtro `Curso` estiver em um curso específico; ou `"Núcleo de Computação - NUCOMP"` quando o filtro for `Todos` (ou quando o relatório não possuir filtro de curso para o perfil, ex.: Professor da Disciplina / Docente comum).
  2. Centralizar o título do relatório (`h1 { text-align: center; font-size: 13pt; margin: 10pt 0 6pt; }`), seguido por um bloco compacto com a linha de filtros aplicados (`Filtros: Período letivo: 2026/2 · Curso: Todos`) e a data/hora de geração (`Gerado em DD/MM/AAAA às HH:MM`).
  3. Configurar `@page` com `@frame footer` compatível com `xhtml2pdf` em `relatorio.html`:
     ```css
     @page {
       size: a4 landscape;
       margin: 1.5cm 1.5cm 2cm 1.5cm;
       @frame footer { -pdf-frame-content: rodape_pag; bottom: 0.8cm; left: 1.5cm; right: 1.5cm; height: 1cm; }
     }
     ```
     E no corpo: `<div id="rodape_pag" style="text-align:right;font-size:8pt;color:#555555;">Página <pdf:pagenumber/> de <pdf:pagecount/></div>`.
  4. Manter **CSV e XLSX** exatamente sem cabeçalho institucional (apenas dados para planilha).
- **Critério de aceite:** Todo PDF exportado por `/relatorios/<id>/exportar/pdf/` exibe o logo da UEA à esquerda, logo da EST à direita, as 3 linhas centralizadas corretas (`Curso de ...` ou `Núcleo de Computação - NUCOMP`), título, filtros aplicados, data/hora de geração e rodapé `"Página X de Y"` em todas as páginas; CSV e XLSX continuam idênticos.
- **Arquivos prováveis:** `sigtcc/templates/relatorios/pdf/relatorio.html`, `sigtcc/apps/relatorios/exportacao.py`.
- **Impacto nas US:** **N0** — formatação visual de documento PDF exportado; conteúdo das colunas e filtros permanece o mesmo.

---

### UX-06 · Colisão de classe CSS `.sub` cria faixa cinza indesejada nas telas públicas
- **Origem:** novo
- **Tela / URL / perfil:** Todas as telas públicas (`/entrar/`, `/primeiro-acesso/`, `/esqueci-minha-senha/`, links inválidos) — Visitante
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H4 (Consistência e padrões), H8 (Estética e design minimalista)
- **Severidade (0 a 4, escala de Nielsen):** 1
- **Evidência:** [UX-06_login_faixa_cinza_sub_1366.png](capturas/UX-06_login_faixa_cinza_sub_1366.png)
- **Descrição:** Em `base_publica.html` (linha 22), o subtítulo `<p class="sub">Núcleo de Computação · EST/UEA</p>` usa a classe `.sub`. Na linha 337 de `sigtcc.css`, a regra `.sub { background: var(--fundo2); padding: 8px 12px 12px; font-size: 12px; }` (criada na Spec 010 para as subtabelas expandidas dos relatórios) sobrescreve `<p class="sub">`, renderizando uma faixa cinza de largura total atrás do subtítulo institucional.
- **Impacto no usuário:** Ruído visual que faz o subtítulo parecer um bloco de aviso/alerta deslocado abaixo do título no login.
- **Solução proposta:** Escopar o seletor em `sigtcc.css` linha 337 de `.sub` para `.tabela td.sub` (e `td.sub h4`, `td.sub table`, `td.sub td, td.sub th`), além de definir `.login-card p.sub { font-size: 14px; background: transparent; padding: 0; }`.
- **Critério de aceite:** Em `/entrar/` e demais páginas públicas, `<p class="sub">` exibe fundo transparente e `font-size: 14px`, sem faixa cinza, enquanto as subtabelas dos relatórios mantêm fundo `#f8f9fa`.
- **Arquivos prováveis:** `sigtcc/static/css/sigtcc.css`.
- **Impacto nas US:** **N0** — correção puramente visual de CSS.

---

### UX-07 · `aria-describedby` quebrado em formulários, ícones sem `aria-hidden` e erro de login sem destaque de campo
- **Origem:** novo
- **Tela / URL / perfil:** Transversal (todos os formulários do sistema usando `includes/campo.html`, além de `/entrar/`) — todos os perfis
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H9 (Ajudar usuários a reconhecer, diagnosticar e recuperar-se de erros), Acessibilidade WCAG 2.1 AA (1.3.1, 3.3.1, 4.1.2)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:** [UX-07_entrar_erro_sem_destaque_1366.png](capturas/UX-07_entrar_erro_sem_destaque_1366.png)
- **Descrição:**
  1. O Django 5 gera automaticamente `aria-describedby="id_<campo>_helptext"` e `aria-describedby="id_<campo>_error"` nos inputs, porém `sigtcc/templates/includes/campo.html` (linhas 15–16) renderiza `<div class="dica">` e `<div class="msg-erro">` **sem atributo `id`**, deixando todas as referências ARIA órfãs.
  2. Os ícones `.ms` em alertas e botões (`school`, `error`, `warning`, `info`) não possuem `aria-hidden="true"`, sendo anunciados literalmente por leitores de tela antes dos textos (`"error · Credencial ou senha inválida"`).
  3. Em `/entrar/`, ao submeter vazio ou com credenciais inválidas, apenas o alerta superior é exibido, sem aplicar `.com-erro` / `aria-invalid="true"` nos inputs (divergindo dos demais formulários do sistema).
- **Impacto no usuário:** Usuários de leitores de tela não recebem associação programática entre o campo e sua dica/erro e ouvem nomes de ícones em inglês; usuários visuais no login não recebem destaque nos campos após erro.
- **Solução proposta:**
  1. Em `sigtcc/templates/includes/campo.html`:
     - `<div class="dica" id="{{ campo.id_for_label }}_helptext">{{ campo.help_text }}</div>`
     - `<div class="msg-erro" id="{{ campo.id_for_label }}_error" role="alert">{{ erro }}</div>` (no loop de erros).
  2. Adicionar `aria-hidden="true"` em todos os `<span class="ms">` dentro de `mensagens.html`, `base_publica.html`, `barra_superior.html`, `menu_lateral.html` e templates internos quando acompanhados de texto ou `aria-label`.
  3. Em `/entrar/`, quando houver erro de formulário vazio (`Informe a credencial e a senha`) ou credencial inválida (`Credencial ou senha inválida`), marcar os campos correspondentes com `.com-erro` e `aria-invalid="true"` sem alterar a mensagem literal da US-11.
- **Critério de aceite:** Inspeção do DOM em qualquer formulário com dica ou erro mostra que todo ID referenciado em `aria-describedby` existe no documento; ícones decorativos possuem `aria-hidden="true"`; erro no `/entrar/` destaca os campos afetados.
- **Arquivos prováveis:** `sigtcc/templates/includes/campo.html`, `sigtcc/templates/includes/mensagens.html`, `sigtcc/templates/includes/barra_superior.html`, `sigtcc/templates/includes/menu_lateral.html`, `sigtcc/templates/cadastro/entrar.html`, `sigtcc/apps/cadastro/views.py`.
- **Impacto nas US:** **N0** — correção técnica de acessibilidade (WCAG) e destaque visual sem alterar mensagens ou fluxo.

---

### UX-08 · `id="id_link"` duplicado em `Meu TCC`, omissão da defesa agendada e cartões redundantes
- **Origem:** novo
- **Tela / URL / perfil:** `Meu TCC` (`/turmas/<id>/meu-tcc/`) — Aluno (`Sem Proposta`, `Em Andamento`, `Apto para Defesa`, `Aprovado`)
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H1 (Visibilidade do status do sistema), H4 (Consistência e padrões), H8 (Estética e design minimalista), WCAG 2.1 AA (4.1.1, 1.3.1)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:**
  - [UX-08_meu_tcc_aprovado_cards_1366.png](capturas/UX-08_meu_tcc_aprovado_cards_1366.png)
  - [UX-08_meu_tcc_sem_proposta_1366.png](capturas/UX-08_meu_tcc_sem_proposta_1366.png)
- **Descrição:**
  1. **ID duplicado no HTML:** em `meu_tcc.html`, `proposta_form.link` (linha 48) e `form_versao_final.link` (linha 98) são renderizados sem `prefix` no formulário, gerando dois elementos com `id="id_link"`. Na árvore de acessibilidade, o campo `Link` da seção *Versão final* é anunciado como `"Link do Documento da Proposta"`.
  2. **Omissão da sessão agendada/reagendada:** para o aluno `Apto para Defesa` com sessão já marcada (Camila, sessão Reagendada para `23/12/2026 10:00`), o cartão `Defesa` em `Meu TCC` exibe apenas `"Parecer: Disponível após a liberação do resultado"` e `"Data Limite da Versão Final"`, ocultando data, horário, status e link da banca (que só aparecem em `/defesas/`).
  3. **Redundância e quebra de hierarquia:** no estado `Aprovado`, a página chega a `2674px` (`1366×768`) e `2822,6px` (`390×844`) e exibe três cartões separados para defesa (`Resultado da defesa`, `Documentos da defesa` e `Defesa`), repetindo `"Aprovado"` 3 vezes e `"Data Limite da Versão Final"` 2 vezes. Além disso, `Proposta`, `Defesa` e `Versão final` usam `.cartao > h3`, enquanto `Orientação`, `Atas de orientação` e `Publicação do artigo` usam `<div class="sec-tit c-azul">` sem tag semântica `<h*>`, e `Coorientadores` pula para `<h4>`.
  4. *(O bloco `Defesa` com Data Limite da Versão Final no estado `Em Andamento` está tratado em `N2-02`, na seção 6.)*
- **Impacto no usuário:** Leitores de tela rotulam incorretamente o envio da Versão Final; alunos com defesa marcada podem achar que ainda não há agendamento; e a página longa com cartões repetidos aumenta a carga cognitiva.
- **Solução proposta:**
  1. Instanciar `proposta_form` com `prefix="proposta"` e `form_versao_final` com `prefix="vf"` (em `views_tcc.py`) para garantir IDs únicos (`id_proposta-link` e `id_vf-link`).
  2. No cartão `Defesa` de `meu_tcc.html`, quando houver sessão ativa (`Agendada`, `Reagendada` ou `Em Andamento`), exibir data, horário, local/link clicável, status em `.chip` e atalho `"Ver sessão de defesa"`.
  3. Padronizar todas as seções de `meu_tcc.html` dentro de `.cartao` com `<h3 class="sec-card">` (e subtítulos internos como `<h4>`) — mantendo a mesma ordem e conteúdo, e fundindo os blocos `Resultado da defesa`, `Documentos da defesa` e o resumo `Defesa` em um único cartão chamado **`Defesa`** (nome usado pela US-29, passo 2), com `Resultado` e `Documentos da defesa` como blocos internos (`<h4>`), mantendo todas as informações exigidas pelas US-27, US-28, US-29 e US-51 sem repetição.
- **Critério de aceite:** Zero IDs duplicados no DOM de `/turmas/<id>/meu-tcc/`; o input de Versão Final é anunciado como `"Link"` / `"Link da Versão Final"`; aluno `Apto para Defesa` com sessão agendada vê data, horário e status no cartão `Defesa`; todas as seções usam hierarquia `h2 > h3 > h4` válida.
- **Arquivos prováveis:** `sigtcc/apps/cadastro/views_tcc.py`, `sigtcc/templates/cadastro/tcc/meu_tcc.html`, `sigtcc/templates/cadastro/tcc/_secao_orientacao.html`, `sigtcc/templates/cadastro/tcc/_secao_atas.html`, `sigtcc/templates/cadastro/tcc/_secao_publicacao.html`, `sigtcc/templates/defesa/_resultado_aluno.html`, `sigtcc/templates/defesa/_documentos_aluno.html`.
- **Impacto nas US:** **N1** (decisão do time, 11/12/2026). Os itens 1 e 2 são N0. A fusão do item 3 muda o nome da seção citada pela US-51: `Documentos da defesa` deixa de ser seção própria e vira bloco do cartão `Defesa`.
- **Ajuste na US (só N1):**
  - **US-51**, passo 2: trocar `"O sistema exibe a seção Documentos da defesa, com a data da defesa, o parecer e o botão Folha de Aprovação (PDF) (DEF-07.3)."` por `"O sistema exibe, na seção Defesa, o bloco Documentos da defesa, com a data da defesa, o parecer e o botão Folha de Aprovação (PDF) (DEF-07.3)."`
  - **US-51**, campo Tela: trocar `"Tela: aba Meu TCC (seção Documentos da defesa) e janela Sessão de defesa"` por `"Tela: aba Meu TCC (seção Defesa, bloco Documentos da defesa) e janela Sessão de defesa"`.

---

### UX-09 · Contraste insuficiente em textos auxiliares (`--texto3`) e alvos de clique pequenos (< 44px)
- **Origem:** novo
- **Tela / URL / perfil:** Transversal (telas públicas `/entrar/`, `/primeiro-acesso/`, `/esqueci-minha-senha/` e telas internas com `.dica`, `.rel-menu small`, `.rel-rodape`) — todos os perfis
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H8 (Estética e design minimalista), Acessibilidade WCAG 2.1 AA (1.4.3 Contraste mínimo `4,5:1`, 2.5.5 Tamanho do alvo)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:** [UX-09_primeiro_acesso_hub_390.png](capturas/UX-09_primeiro_acesso_hub_390.png)
- **Descrição:**
  1. A variável `--texto3: #80868b` usada em `.campo .dica` (`12px`), `.rel-rodape` (`12px`) e `.rel-menu small` (`11px`) apresenta razão de contraste de aproximadamente **3,68:1** sobre `#ffffff` (e **3,49:1** sobre `#f8f9fa`), abaixo do mínimo de **4,5:1** da WCAG 2.1 AA para texto normal/pequeno.
  2. O botão primário `--azul-btn: #1a73e8` com texto `#ffffff` tem contraste **4,51:1** (exatamente no limiar).
  3. Em `390×844` (e nas telas públicas), botões `.btn` medem **36px** de altura (`Entrar`: `79,2×36px`; `Aluno`: `104×36px`; `Docente, Secretaria ou Membro Externo`: `316,4×36px`, gerando assimetria no empilhamento) e links de ação secundária medem **20,3px** de altura (`Primeiro acesso`, `Esqueci minha senha`, `Voltar ao login`).
- **Impacto no usuário:** Baixa legibilidade de instruções e contadores de caracteres em monitores comuns/iluminados e dificuldade de toque preciso em celulares (`390×844`).
- **Solução proposta:**
  1. Em `sigtcc.css`, alterar `--texto3` de `#80868b` para `#595d62` (contraste `6,58:1` em `#fff`) e ajustar `--azul-btn` para `#1867d2` (contraste `5,25:1` com `#fff`).
  2. Em `.login-card`: tornar os botões do hub `/primeiro-acesso/` `width: 100%; justify-content: flex-start; min-height: 44px;`; dar `min-height: 44px; display: inline-flex; align-items: center;` aos links em `.login-card .links a`; e no `@media (max-width: 600px)`, definir `.btn { min-height: 44px; }` e `.login-card .btn.pri { width: 100%; justify-content: center; }`.
- **Critério de aceite:** Contraste >= `4,5:1` em todas as dicas, rodapés e botões primários; todos os botões e links de ação em `.login-card` e em `390×844` possuem altura >= `44px`.
- **Arquivos prováveis:** `sigtcc/static/css/sigtcc.css`, `sigtcc/templates/cadastro/primeiro_acesso.html`.
- **Impacto nas US:** **N0** — ajustes de tokens de cor e dimensões responsivas em CSS.

---

### UX-10 · Menu lateral mobile (`390×844`) sobrepondo conteúdo ao redimensionar e sem fechamento por `Escape`/clique fora
- **Origem:** novo
- **Tela / URL / perfil:** Todas as telas internas autenticadas (`/turmas/<id>/`, `/relatorios/`, `/perfil/`, etc.) — todos os perfis autenticados
- **Larguras em que ocorre:** `390` (e transição `1366 -> 390`)
- **Heurística de Nielsen:** H3 (Controle e liberdade do usuário), H4 (Consistência e padrões)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:** [UX-10_menu_mobile_sobreposto_390.png](capturas/UX-10_menu_mobile_sobreposto_390.png)
- **Descrição:** Em `sigtcc/static/js/sigtcc.js` (linha 30), `if (window.matchMedia("(max-width: 900px)").matches) gaveta.classList.add("oculto");` executa apenas uma vez no carregamento da página. Ao redimensionar para `<= 900px`, ou após abrir a gaveta em `390×844`, o menu de `300px` cobre ~77% da tela sem backdrop escuro e **não fecha** ao pressionar `Escape` nem ao clicar fora dele (na área do conteúdo).
- **Impacto no usuário:** O usuário em tela estreita ou janela dividida fica com o conteúdo principal bloqueado até localizar novamente o ícone de hambúrguer no topo esquerdo.
- **Solução proposta:** Em `sigtcc.js`:
  1. Adicionar listener `mq.addEventListener("change", ...)` para `(max-width: 900px)` ocultando automaticamente `.drawer` ao entrar em modo mobile.
  2. Inserir um `<div class="drawer-backdrop" hidden>` em `base.html` visível em `<= 900px` quando o menu estiver aberto, fechando o menu ao clicar no backdrop ou ao pressionar `Escape` (devolvendo foco ao botão `[data-alternar-menu]`).
- **Critério de aceite:** Em `390×844` (inclusive após redimensionar a partir de `1366×768`), o menu inicia fechado; quando aberto, exibe fundo escurecido atrás e fecha tanto ao clicar fora quanto ao pressionar `Escape`.
- **Arquivos prováveis:** `sigtcc/static/js/sigtcc.js`, `sigtcc/static/css/sigtcc.css`, `sigtcc/templates/base.html`.
- **Impacto nas US:** **N0** — comportamento responsivo de interface.

---

### UX-11 · Perda de item ativo no menu lateral, ausência de breadcrumb ("onde estou") e voltar redundante
- **Origem:** novo
- **Tela / URL / perfil:** Rotas filhas (`/turmas/<id>/`, `/turmas/<id>/meu-tcc/`, `/turmas/<id>/alunos/<alu_id>/`, `/defesas/<id>/`, `/defesas/<id>/avaliacao/`, `/defesas/criterios/`, `/perfil/`, `/notificacoes/`) — todos os perfis autenticados
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H1 (Visibilidade do status do sistema), H6 (Reconhecimento em vez de memorização)
- **Severidade (0 a 4, escala de Nielsen):** 3
- **Evidência:** [UX-11_painel_aluno_chip_esticado_e_voltar_1366.png](capturas/UX-11_painel_aluno_chip_esticado_e_voltar_1366.png)
- **Descrição:**
  1. Em `sigtcc/apps/cadastro/contexto.py` (linha 53), o estado ativo do menu é calculado por igualdade estrita (`"ativo": request.path == url`). Ao entrar em qualquer subpágina (como uma turma, `Meu TCC`, `Sessão de defesa`, `Avaliação`, `Cadastrar membro externo`, `Painel do aluno`), nenhum item do menu lateral permanece destacado.
  2. Diferente do protótipo `prototipo_17_10.html` (que define `.crumb` na `.topbar`), o sistema implementado não possui breadcrumb indicando o caminho hierárquico (ex.: `Turmas > ECP-TCC1-2026.2 > Painel do aluno`).
  3. No `Painel do aluno` (`/turmas/<id>/alunos/<alu_id>/`), o topo exibe dois botões redundantes que apontam para a mesma URL `/turmas/<id>/`: `← TCC 1 · ECP-TCC1-2026.2` à esquerda e `✕ Fechar` à direita.
- **Impacto no usuário:** Desorientação em navegações profundas (o usuário perde a referência de qual módulo do menu pertence a tela atual) e redundância visual no Painel do aluno.
- **Solução proposta:**
  1. Em `contexto.py`, marcar o item como ativo por prefixo de rota (ex.: `/turmas/` e `/minhas-turmas/` destacam `Turmas`; `/defesas/` destaca `Defesas`; `/orientacoes/` destaca `Orientações`; `/cadastros/membros-externos/` destaca `Membros externos`; `/relatorios/` destaca `Relatórios`).
  2. Adicionar bloco opcional `{% block trilha %}{% endblock %}` na `.topbar` (classe `.crumb` do protótipo, oculta ou resumida em `<= 600px`) nas telas internas de turma, defesa e formulários de cadastro.
  3. Em `painel_aluno.html`, manter apenas o link de retorno `← Voltar para a turma` (ou o breadcrumb no topo + `Fechar`), eliminando o segundo link duplicado para `/turmas/<id>/`.
- **Critério de aceite:** Ao navegar em `/turmas/3/meu-tcc/`, `/defesas/2/avaliacao/` ou `/cadastros/membros-externos/novo/`, o item pai correspondente no menu lateral permanece destacado (`.ativo`), o breadcrumb exibe o contexto atual e o Painel do aluno possui apenas um controle de retorno à turma.
- **Arquivos prováveis:** `sigtcc/apps/cadastro/contexto.py`, `sigtcc/templates/includes/barra_superior.html`, `sigtcc/templates/cadastro/turmas/painel_aluno.html`, `sigtcc/static/css/sigtcc.css`.
- **Impacto nas US:** **N0** — melhoria de orientação espacial e correção de realce no menu.

---

### UX-12 · Link de videochamada não clicável em Defesas e filtros quebrando em 3 linhas
- **Origem:** novo
- **Tela / URL / perfil:** `Defesas` (`/defesas/`) e `Sessão de defesa` (`/defesas/<id>/`) — Aluno, Docente, Secretaria, Membro Externo; também filtros de `Relatórios`
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H7 (Flexibilidade e eficiência de uso), H4 (Consistência e padrões)
- **Severidade (0 a 4, escala de Nielsen):** 2
- **Evidência:** [UX-12_defesas_filtros_e_tabela_1366.png](capturas/UX-12_defesas_filtros_e_tabela_1366.png)
- **Descrição:**
  1. Em `/defesas/<id>/` (e na coluna `Local ou Link` de `/defesas/`), URLs de defesas remotas (ex.: `https://meet.google.com/demo-defesa-ecp`) são renderizadas como texto puro, obrigando aluno e banca a selecionar e copiar manualmente o endereço para abrir a sala virtual.
  2. Na barra de filtros de `/defesas/` (em `1366×768`), os campos `Período`, `Data Inicial`, `Data Final`, `Status` e o botão `Filtrar` quebram em 3 linhas desalinhadas porque `.blocos` (`repeat(auto-fill, minmax(250px, 1fr))`) força cada campo a ocupar `250px` mínimos dentro do cartão. O mesmo desalinhamento ocorre nos filtros com `Curso` em `Relatórios` (`Curso` cai sozinho para uma 2ª linha).
- **Impacto no usuário:** Atrito desnecessário para entrar na sala de defesa remota e aproveitamento ineficiente do espaço vertical no topo das listagens.
- **Solução proposta:**
  1. Criar filtro de template `link_se_url` (validando `https://` ou `http://`) e aplicá-lo em `defesa/sessao.html` e `defesa/_tabela_defesas.html` (`<a href="{{ url }}" target="_blank" rel="noopener noreferrer">Acessar sala</a>` na tabela compacta e URL completa clicável na ficha da sessão).
  2. Em `defesas.html` e `ouvintes_das_defesas.html`, trocar `<div class="blocos">` dos filtros por `<div class="filtros">` (grid/flex com `min-width: 155px; flex: 1 1 160px;` e botão alinhado em `align-items: flex-end`), acomodando os filtros em 1 única linha em `1366×768`.
- **Critério de aceite:** Em `/defesas/<id>/` de sessão remota, o endereço `https://...` é um link `<a href>` clicável que abre em nova aba; em `/defesas/` (`1366×768`), os filtros `Período`, `Data Inicial`, `Data Final`, `Status` e `Filtrar` ficam alinhados em 1–2 linhas compactas com o botão nivelado na base dos inputs.
- **Arquivos prováveis:** `sigtcc/apps/defesa/templatetags/defesa_tags.py`, `sigtcc/templates/defesa/sessao.html`, `sigtcc/templates/defesa/_tabela_defesas.html`, `sigtcc/templates/defesa/defesas.html`, `sigtcc/templates/defesa/ouvintes_das_defesas.html`, `sigtcc/static/css/sigtcc.css`.
- **Impacto nas US:** **N0** — melhoria visual/interativa sem alterar regras ou textos de fluxo.

---

### UX-13 · Chip `Status da Conta` esticado no Painel do aluno por seletor CSS `.fato span`
- **Origem:** novo
- **Tela / URL / perfil:** `Painel do aluno` (`/turmas/<id>/alunos/<alu_id>/`) — Professor da Disciplina
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H4 (Consistência e padrões)
- **Severidade (0 a 4, escala de Nielsen):** 2
- **Evidência:** [UX-13_painel_aluno_chip_esticado_1366.png](capturas/UX-13_painel_aluno_chip_esticado_1366.png) (mesma captura do UX-11)
- **Descrição:** Em `sigtcc.css` (linha 243), a regra `.fato span { display: block; font-size: 11px; color: var(--texto2); letter-spacing: .3px; }` usa seletor descendente em vez de filho direto. No `painel_aluno.html` (linha 32), `<div class="fato"><span>Status da Conta</span><b><span class="chip verde">Ativa</span></b></div>`, o seletor casa com o `<span class="chip">` interno e o força a virar `display: block`, esticando a pílula verde na largura inteira da célula e reduzindo sua fonte para `11px`.
- **Impacto no usuário:** Inconsistência visual evidente entre o selo `Ativa` esticado e o selo compacto `Apto para Defesa` no mesmo cabeçalho.
- **Solução proposta:** Alterar a linha 243 de `sigtcc.css` de `.fato span` para `.fato > span`.
- **Critério de aceite:** No `Painel do aluno`, o selo `Status da Conta` (`Ativa` / `Aguardando Ativação`) mantém largura ajustada ao seu conteúdo (`inline-flex`), idêntica à dos demais `.chip` do sistema.
- **Arquivos prováveis:** `sigtcc/static/css/sigtcc.css`.
- **Impacto nas US:** **N0** — correção pontual de seletor CSS.

---

### UX-14 · Prevenção de erros fraca em formulários (campos obrigatórios sem marcação, formato oculto e dicas redundantes)
- **Origem:** novo
- **Tela / URL / perfil:** `/primeiro-acesso/aluno/`, `/primeiro-acesso/email/`, `/esqueci-minha-senha/`, `/turmas/<id>/meu-tcc/`, `/turmas/<id>/minhas-entregas/<id>/`, `/turmas/nova/`, `/defesas/agendar/`, `/ouvintes-das-defesas/` — Visitante, Aluno, Docente, Secretaria
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H5 (Prevenção de erros), H2 (Correspondência entre sistema e mundo real)
- **Severidade (0 a 4, escala de Nielsen):** 2
- **Evidência:** [UX-14_primeiro_acesso_aluno_erro_1366.png](capturas/UX-14_primeiro_acesso_aluno_erro_1366.png)
- **Descrição:**
  1. Nenhum formulário indica visualmente quais campos são obrigatórios versus opcionais antes do envio (por exemplo, na Proposta: `Título`, `Resumo`, `Modalidade` vs `Subtítulo` e `Link`; no Primeiro acesso Aluno: não fica claro se `E-mail Institucional` é obrigatório ou se a matrícula exige exatamente 10 dígitos numéricos).
  2. Em `/turmas/<id>/minhas-entregas/<id>/` e em `Versão final`, o campo `Link` não informa previamente que o endereço precisa iniciar com `https://` — o usuário só descobre após submeter vazio ou inválido.
  3. Em `Proposta > Resumo`, há duas dicas redundantes logo abaixo do campo: `"Caracteres restantes: 1000"` e `"Até 1000 caracteres"`.
  4. Em `/primeiro-acesso/aluno/`, ao digitar matrícula inexistente `1234567890` e e-mail malformado (`nao-eh-email`), a validação falha antes no match de matrícula e não sinaliza a sintaxe inválida do e-mail.
  5. Em `/ouvintes-das-defesas/`, o formulário usa `<input type="date">` nativo (que no navegador exibe máscara `dd/mm/aaaa` ou locale do SO), mas o erro via query string informa texto fixo `"DD/MM/AAAA"`.
- **Impacto no usuário:** Aumenta a taxa de erros evitáveis por tentativa-e-erro, principalmente para alunos no primeiro acesso e no envio de entregas.
- **Solução proposta:**
  1. Exibir indicador visual `*` (com legenda discreta `"* Campos obrigatórios"` no topo do formulário) via `includes/campo.html` sempre que `campo.field.required` for verdadeiro.
  2. Adicionar `help_text` claro e objetivo onde hoje não há instrução prévia:
     - Primeiro acesso Aluno: `Matrícula`: `"10 dígitos numéricos, sem pontos ou espaços"`; `E-mail Institucional`: `"Informe seu e-mail institucional (ex.: nome@uea.edu.br)"`.
     - Primeiro acesso E-mail e Esqueci senha: `"Você receberá um link válido por 24 horas se o e-mail estiver cadastrado."`
     - Entregas e Versão Final: `"Endereço web público iniciado por https:// (ex.: Google Drive, GitHub), até 500 caracteres"`.
  3. Remover a segunda dica redundante `"Até 1000 caracteres"` em `Resumo` quando o contador dinâmico `Caracteres restantes: 1000` estiver ativo.
  4. Primeiro acesso do Aluno (item 4 da descrição): a US-10, passo 6, diz que, havendo mais de um erro, o sistema exibe só o do primeiro campo com problema, na ordem dos campos. Conferir no formulário (`forms.py`) se a validação de formato dos dois campos (Matrícula e E-mail Institucional) acontece antes da busca da conta. Se a busca acontece antes, passar a validar os formatos primeiro, sem mudar nenhum texto de mensagem. Se o código já segue a ordem da US, nada muda.
  5. Ouvintes das defesas (item 5 da descrição): manter o texto literal `"Informe uma data válida no formato DD/MM/AAAA"` (ver `N2-03`) e apenas exibir o erro junto ao campo de data (`.com-erro`, `aria-invalid`), em vez de só no topo.
- **Critério de aceite:** Todos os campos obrigatórios exibem `*` no rótulo; os formulários de Primeiro Acesso e Entregas exibem dicas de formato antes da submissão; `Resumo` exibe apenas o contador dinâmico; no Primeiro acesso do Aluno, com Matrícula `1234567890` e E-mail `nao-eh-email`, o erro exibido segue a ordem da US-10, passo 6; em Ouvintes das defesas, o erro de data aparece junto ao campo, com o mesmo texto.
- **Arquivos prováveis:** `sigtcc/templates/includes/campo.html`, `sigtcc/apps/cadastro/forms.py`, `sigtcc/apps/cadastro/forms_tcc.py`, `sigtcc/templates/cadastro/primeiro_acesso_form.html`, `sigtcc/templates/cadastro/esqueci_senha.html`.
- **Impacto nas US:** **N0** — acréscimo de dicas de ajuda (`help_text`) e marcador visual `*` sem alterar mensagens de erro literais nem validações de negócio.

---

### UX-15 · Aba `Alunos` da turma sem busca/filtro rápido e atalho `Importar alunos` oculto
- **Origem:** novo
- **Tela / URL / perfil:** `Turma — Aba Alunos` (`/turmas/<id>/`) — Professor da Disciplina
- **Larguras em que ocorre:** `1366` / `1920` / `390`
- **Heurística de Nielsen:** H7 (Flexibilidade e eficiência de uso), H6 (Reconhecimento em vez de memorização)
- **Severidade (0 a 4, escala de Nielsen):** 2
- **Evidência:** [UX-15_turma_alunos_sem_filtro_1366.png](capturas/UX-15_turma_alunos_sem_filtro_1366.png)
- **Descrição:** Na aba `Alunos` de `/turmas/3/` (`18` alunos no demo, podendo chegar a `60+` em turmas reais), não há campo de busca rápida por nome/matrícula nem filtro por `Status do TCC` nos cartões exibidos. Além disso, o acesso à importação em lote (`Importar arquivo (CSV/XLSX)`) não aparece na barra de ações da aba `Alunos`, ficando escondido como link secundário dentro da tela `Matricular alunos`, e na aba `Entregas` (`/turmas/3/entregas/`) não fica evidente para novos usuários que clicar no título da entrega abre o acompanhamento de envios.
- **Impacto no usuário:** O professor precisa percorrer visualmente dezenas de cartões para localizar um aluno e pode não perceber que existe importação por planilha até entrar no formulário de matrícula individual.
- **Solução proposta:**
  1. Inserir barra leve de filtro client-side (JavaScript progressivo, sem afetar funcionamento sem JS) acima de `.blocos` em `cadastro/turmas/turma.html`: campo de busca `"Filtrar por nome ou matrícula..."` + chips/select de `Status do TCC` com os Status do TCC presentes na turma (`Todos`, `Sem Proposta`, `Em Andamento`, `Apto para Defesa` etc.; não incluir status da conta, como `Aguardando Ativação`), exibindo contador `Mostrando X de Y alunos`.
  2. Exibir botão secundário `Importar alunos` ao lado de `Matricular aluno` diretamente na aba `Alunos` (apontando para a mesma rota existente `cadastro:importar`).
  3. Na aba `Entregas` (`entregas.html`), adicionar um link/botão discreto `Acompanhar` na linha (ou coluna `Ações`) ao lado do link no título, mantendo ambos levando à mesma rota.
- **Critério de aceite:** Na aba `Alunos`, digitar parte do nome ou matrícula filtra os cartões instantaneamente; o botão `Importar alunos` está visível diretamente na aba `Alunos`; em `Entregas`, cada linha possui indicador explícito `Acompanhar`.
- **Arquivos prováveis:** `sigtcc/templates/cadastro/turmas/turma.html`, `sigtcc/templates/cadastro/tcc/entregas.html`, `sigtcc/static/js/sigtcc.js`.
- **Impacto nas US:** **N0** — filtro progressivo de interface e atalho direto para rota já existente.

---

### UX-16 · Quebra e rolagem horizontal das tabelas médias em tela de celular (`390×844`)
- **Origem:** P1 (desdobramento mobile)
- **Tela / URL / perfil:** `Minhas entregas`, `Histórico de Status do TCC`, `Secretarias`, `Membros externos`, `Painel do aluno > Entregas`, `Acompanhamento de entrega`, `Excluídos ou transferidos` e demais tabelas em `390×844`
- **Larguras em que ocorre:** `390`
- **Heurística de Nielsen:** H4 (Consistência e padrões), H8 (Estética e design minimalista)
- **Severidade (0 a 4, escala de Nielsen):** 2
- **Evidência:**
  - [UX-16_entregas_e_historico_390.png](capturas/UX-16_entregas_e_historico_390.png)
  - [UX-16_membros_externos_390.png](capturas/UX-16_membros_externos_390.png)
- **Descrição:** Embora tabelas de 3 a 6 colunas (`Minhas entregas`, `Histórico de Status do TCC`, `Secretarias`, `Membros externos`, `Acompanhamento de entrega`) caibam em `1366×768`, em `390×844` elas ainda transbordam dentro de `.tabela-wrap` (`Minhas entregas`: `410,6px` em `358,4px` cortando o badge `Aguardando Envio`; `Histórico de Status`: `575,7px` em `324,8px`; `Secretarias`: `803,2px` em `358,4px`; `Membros externos`: `958,3px` em `358,4px`), sem indicação visual de que há conteúdo à direita.
- **Impacto no usuário:** No celular, selos de status e botões de ação somem na borda direita.
- **Solução proposta:**
  1. Em `@media (max-width: 600px)`, reduzir `.tabela th, .tabela td { padding: 6px 8px; font-size: 12px; }` e `td.texto { min-width: 90px; }`.
  2. Para tabelas simples (3–5 colunas sem subtabela, como `Minhas entregas`, `Histórico de Status`, `Secretarias`, `Membros externos`, `Acompanhamento`), aplicar classe `.tabela-cards` em `@media (max-width: 600px)` que transforma cada `<tr>` em um cartão vertical usando `td::before { content: attr(data-label); font-weight: 500; color: var(--texto2); }` — eliminando 100% da rolagem horizontal no celular. Nas tabelas largas com muitas colunas (ou relatórios), adicionar sombra indicadora de scroll à direita em `.tabela-wrap`.
- **Critério de aceite:** Em `390×844`, `Minhas entregas`, `Histórico de Status`, `Secretarias` e `Membros externos` não cortam badges nem botões (`scrollWidth <= clientWidth` do container).
- **Arquivos prováveis:** `sigtcc/static/css/sigtcc.css`, `sigtcc/templates/cadastro/tcc/minhas_entregas.html`, `sigtcc/templates/cadastro/tcc/historico_status.html`, `sigtcc/templates/cadastro/contas/secretarias.html`, `sigtcc/templates/cadastro/contas/membros.html`.
- **Impacto nas US:** **N0** — responsividade pura via CSS (`@media (max-width: 600px)`) e `data-label`.

---

## 6. Fora do escopo (N2)

Os itens abaixo surgiram durante a investigação, mas sua solução ideal altera regras de negócio, permissões, validação de erro, mensagens literais das US, filtros padrão definidos por US ou diagramas de sequência TP4. Ficam registrados para eventual evolução futura do backlog, acompanhados da alternativa **N0/N1** recomendada para o momento:

| ID | Problema observado | Solução ideal (N2) | US / Diagramas / Matriz afetados | Alternativa N0/N1 recomendada agora |
|---|---|---|---|---|
| **N2-01** | Em `Meu TCC` (`/turmas/<id>/meu-tcc/`), aluno no estado `Sem Proposta` e sem orientador ainda vê o botão `+ Registrar ata` habilitado e consegue abrir o formulário de atas. | Desabilitar ou ocultar `+ Registrar ata` enquanto o aluno não tiver Proposta salva ou Orientador vinculado. | **US-19** (*Registrar ata de orientação*) e **RBN-CAD-11.1** (regras/permissões de fluxo para registro de ata). | **N0:** Manter o botão conforme a regra atual e exibir um aviso informativo discreto no topo de `atas_nova` / seção `Atas` quando não houver orientador (`"Dica: você ainda não possui orientador vinculado"`). |
| **N2-02** | Em `Meu TCC` (`Em Andamento`), os cartões `Defesa` e `Versão final` aparecem com `"Disponível após a liberação do resultado"` e `Data Limite da Versão Final`, gerando ruído antes da etapa de defesa. | Ocultar completamente as seções `Defesa` e `Versão final` até o TCC atingir `Apto para Defesa` ou ter resultado liberado. | **US-29** (*Enviar Versão Final*, que especifica explicitamente exibir `"Disponível após a liberação do resultado"` antes do parecer em turmas de TCC 2 com Versão Final cadastrada) e **DS-36**. | **N0:** Manter os cartões conforme a US-29, apenas agrupando-os em um único cartão colapsável ou discreto enquanto pendente (`"Defesa e Versão Final — Disponível após a liberação do resultado"`), sem omitir a informação nem a Data Limite. |
| **N2-03** | Mensagens de erro e textos literais com inconsistência de pontuação/formato: `"Informe uma data válida no formato DD/MM/AAAA"` (em `<input type="date">`), `"Link inválido. Use o link mais recente..."` (sem citar expiração nem orientar solicitação de novo link) e `"Informe um e-mail válido."` (com ponto final vs `"Campo obrigatório"` sem ponto). | Padronizar todas as mensagens literais de erro e alerta do sistema, inclusive adicionando botão primário `"Solicitar novo link"` e texto explicativo de expiração na tela de token inválido. | **US-10**, **US-37**, **US-40**, **US-48**, **US-86**, **DS-30**, **DS-62**, **DS-74**, **DS-82** (mensagens literais são critérios de aceite das US). | **N0:** Preservar os textos literais das US e adicionar apenas estilização de botão `.btn` nos links de recuperação existentes (`Primeiro acesso`, `Esqueci minha senha`) abaixo da mensagem atual, além de texto de apoio secundário não conflitante. |
| **N2-04** | Para o **Coordenador de Curso**, todos os relatórios com filtro `Curso` abrem pré-filtrados no curso que ele coordena (ex.: `Engenharia de Computação`), embora ele tenha permissão e costume comparar os 3 cursos do NUCOMP (ex.: em `Produção de TCCs`, `Formação e evasão` e `Histórico do NUCOMP`). | Alterar o valor padrão do filtro `Curso` para `"Todos"` quando o usuário for Coordenador (mantendo curso específico apenas para Secretaria). | **US-31**, **US-32**, **US-33**, **US-47**, **US-48**, **US-49**, **US-88**, **US-89**, **US-34**, **US-35** (passo 3/4 cita explicitamente `"preenchido com o curso do usuário (US-39)"`), **US-39** e **DS-58 / DS-76 a DS-85** (`filtrosPadrao(usuario)`). | **N0:** Manter o padrão no curso coordenado e dar maior destaque visual ao `<select id="id_curso">` ou um atalho rápido ao lado da linha `"Mostrando: ..."` (sem mudar o padrão inicial). |
| **N2-05** | Remoção completa da etapa intermediária `/relatorios/` (ou mudança literal do texto `"Selecione um relatório na lista"` e da nota do `DS-76` caso se proíba abrir a lista em `/relatorios/`). | Remover a rota/tela `/relatorios/` e redirecionar sempre para o primeiro relatório, alterando fluxo e `DS-76`. | **US-31** a **US-35**, **US-47** a **US-49**, **US-88**, **US-89** e **DS-76** (`1: abrirRelatorio(tipo) (Gestão > Relatórios > seleciona o relatório na lista)`). | **N1 (`UX-04`):** Manter a rota `/relatorios/` funcionando (exibindo cartões visuais clicáveis dos relatórios do perfil quando nenhum relatório é escolhido) **e** expor os mesmos relatórios como subitens diretos no menu lateral sob `Gestão > Relatórios`. |

---

## 7. Ajustes de documentação (N1)

Tabela consolidada dos ajustes pontuais de texto nas Histórias de Usuário (TP4) decorrentes exclusivamente dos achados **N1** (`UX-01`, `UX-04` e `UX-08`), já com as decisões do time de 11/12/2026. Nenhum comportamento, regra de negócio, permissão, mensagem de sistema, cenário de aceite ou matriz de requisitos é alterado.

| US | Passo ou cenário | Texto atual | Texto novo | Achado de origem |
|---|---|---|---|---|
| **US-05** | Passo 2 | `2. O sistema exibe a lista (Nome Completo, E-mail, Titulação, Instituição de Origem e Acesso) e o botão Cadastrar membro externo.` | `2. O sistema exibe a lista (Nome Completo com o E-mail abaixo, Titulação, Instituição de Origem e Acesso) e o botão Cadastrar membro externo.` | `UX-01` (P1) |
| **US-88** | Passo 5 | `... e as colunas Título do TCC, Aluno, Orientador, Veículo, Estrato Qualis/CAPES, Status de Submissão, Aproveitamento (Em Análise, Homologado ou Recusado) e Link ou DOI, que abre o artigo fora do sistema (E2).` | `... e as colunas Título do TCC, Aluno (com o Orientador abaixo), Veículo (com o Estrato Qualis/CAPES abaixo), Status de Submissão, Aproveitamento (Em Análise, Homologado ou Recusado) e Link ou DOI, que abre o artigo fora do sistema (E2).` | `UX-01` (P1) |
| **US-31** | Passos 1 e 2 | `1. No menu lateral, na área Gestão, o Docente seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o Docente seleciona Painel de atividades por docente.` | `1. No menu lateral, na área Gestão, o Docente expande o item Relatórios e seleciona Painel de atividades por docente (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o Docente seleciona Painel de atividades por docente.` | `UX-04` (P4) |
| **US-47** | Passos 1 e 2 | `1. No menu lateral, na área Gestão, o Coordenador seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o Coordenador seleciona Participação de Membros Externos.` | `1. No menu lateral, na área Gestão, o Coordenador expande o item Relatórios e seleciona Participação de Membros Externos (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o Coordenador seleciona Participação de Membros Externos.` | `UX-04` (P4) |
| **US-33** | Passos 1 e 2 | `1. No menu lateral, na área Gestão, o Coordenador seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o Coordenador seleciona Produção de TCCs.` | `1. No menu lateral, na área Gestão, o Coordenador expande o item Relatórios e seleciona Produção de TCCs (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o Coordenador seleciona Produção de TCCs.` | `UX-04` (P4) |
| **US-88** | Passos 1 e 2 | `1. No menu lateral, na área Gestão, o Coordenador seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o Coordenador seleciona Artigos.` | `1. No menu lateral, na área Gestão, o Coordenador expande o item Relatórios e seleciona Artigos (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o Coordenador seleciona Artigos.` | `UX-04` (P4) |
| **US-32** | Passos 1 e 2 | `1. No menu lateral, na área Gestão, o Coordenador seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o Coordenador seleciona Formação e evasão.` | `1. No menu lateral, na área Gestão, o Coordenador expande o item Relatórios e seleciona Formação e evasão (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o Coordenador seleciona Formação e evasão.` | `UX-04` (P4) |
| **US-89** | Passos 1 e 2 | `1. No menu lateral, na área Gestão, o Coordenador seleciona o item Relatórios. 2. O sistema abre a tela Relatórios, com a lista de relatórios disponíveis ao perfil, e o Coordenador seleciona Histórico de indicadores do NUCOMP.` | `1. No menu lateral, na área Gestão, o Coordenador expande o item Relatórios e seleciona Histórico de indicadores do NUCOMP (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os cartões dos relatórios disponíveis ao perfil, e o Coordenador seleciona Histórico de indicadores do NUCOMP.` | `UX-04` (P4) |
| **US-48** | Passos 1, 2 e 3 | `1. No menu lateral, na seção Gestão, a Secretaria acessa Relatórios. 2. O sistema exibe a lista de relatórios à esquerda e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Defesas realizadas no período.` | `1. No menu lateral, na seção Gestão, a Secretaria expande Relatórios e seleciona Defesas realizadas no período (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os relatórios disponíveis ao perfil em cartões e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Defesas realizadas no período.` | `UX-04` (P4) |
| **US-49** | Passos 1, 2 e 3 | `1. No menu lateral, na seção Gestão, a Secretaria acessa Relatórios. 2. O sistema exibe a lista de relatórios à esquerda e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Turmas e alunos.` | `1. No menu lateral, na seção Gestão, a Secretaria expande Relatórios e seleciona Turmas e alunos (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os relatórios disponíveis ao perfil em cartões e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Turmas e alunos.` | `UX-04` (P4) |
| **US-34** | Passos 1, 2 e 3 | `1. No menu lateral, na seção Gestão, a Secretaria acessa Relatórios. 2. O sistema exibe a lista de relatórios à esquerda e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Aluno e orientador (apoio à matrícula).` | `1. No menu lateral, na seção Gestão, a Secretaria expande Relatórios e seleciona Aluno e orientador (apoio à matrícula) (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os relatórios disponíveis ao perfil em cartões e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Aluno e orientador (apoio à matrícula).` | `UX-04` (P4) |
| **US-35** | Passos 1, 2 e 3 | `1. No menu lateral, na seção Gestão, a Secretaria acessa Relatórios. 2. O sistema exibe a lista de relatórios à esquerda e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Horas complementares de ouvintes.` | `1. No menu lateral, na seção Gestão, a Secretaria expande Relatórios e seleciona Horas complementares de ouvintes (ou acessa a tela Relatórios). 2. Caso acesse a tela Relatórios, o sistema exibe os relatórios disponíveis ao perfil em cartões e a mensagem "Selecione um relatório na lista". 3. A Secretaria seleciona Horas complementares de ouvintes.` | `UX-04` (P4) |
| **US-51** | Passo 2 | `2. O sistema exibe a seção Documentos da defesa, com a data da defesa, o parecer e o botão Folha de Aprovação (PDF) (DEF-07.3).` | `2. O sistema exibe, na seção Defesa, o bloco Documentos da defesa, com a data da defesa, o parecer e o botão Folha de Aprovação (PDF) (DEF-07.3).` | `UX-08` |
| **US-51** | Campo Tela | `Tela: aba Meu TCC (seção Documentos da defesa) e janela Sessão de defesa` | `Tela: aba Meu TCC (seção Defesa, bloco Documentos da defesa) e janela Sessão de defesa` | `UX-08` |

---

## 8. Ordem sugerida de implementação

Agrupada por componente/arquivo, partindo das correções transversais (maior impacto com menor esforço) até as pontuais:

1. **Camada CSS global (`sigtcc/static/css/sigtcc.css`) — Transversal N0:**
   - Ajustar tokens (`--texto3: #595d62`, `--azul-btn: #1867d2`) (`UX-09`).
   - Escopar `.sub` para `.tabela td.sub` e corrigir `.fato > span` (`UX-06`, `UX-13`).
   - Ajustar `.drawer` (`256px` em `901px–1440px`), `.wrap` (`max-width: 1200px`), remover `.tabela.larga { min-width: 1080px }`, padronizar `.tabela th` / `.tabela td`, `.btn.sm`, `.acoes.compactas` e `.status-stack` (`UX-01`, `UX-02`).
   - Ajustar `.login-card`, alvos >= `44px` em `max-width: 600px` e classes responsivas `.tabela-cards` (`UX-09`, `UX-16`).
   - Adicionar estilos do grid de dashboard (`.dash-grid`, `.pizza-box`, `.colunas-box`) e dos cartões do catálogo de relatórios (`.rel-cards`) e subitens do menu (`.dr-subitem`) (`UX-03`, `UX-04`).

2. **Navegação, JS e Acessibilidade base (`contexto.py`, `sigtcc.js`, `base.html`, `menu_lateral.html`, `barra_superior.html`, `campo.html`, `mensagens.html`) — Transversal N0/N1:**
   - Corrigir `ativo` por prefixo em `contexto.py` e expor os subitens de `Relatórios` por perfil (`UX-04`, `UX-11`).
   - Atualizar `menu_lateral.html` (grupo expansível de Relatórios) e `barra_superior.html` (bloco de breadcrumb `.crumb`) (`UX-04`, `UX-11`).
   - Atualizar `sigtcc.js` (listener `matchMedia` para redimensionamento, `Escape`/backdrop no menu mobile, filtro rápido de alunos) (`UX-10`, `UX-15`).
   - Corrigir `id`s em `includes/campo.html` (`_helptext` e `_error`), marcador `*` de obrigatório e `aria-hidden="true"` nos ícones `.ms` (`UX-07`, `UX-14`).

3. **Relatórios: Dashboard, Gráficos e PDF Timbrado (`apps/relatorios/`, `templates/relatorios/`) — P3, P4, P5:**
   - Remover `.rel-menu` de `relatorios.html` e exibir cartões de catálogo quando nenhum relatório estiver selecionado (`UX-04`).
   - Implementar em `graficos.py`, `services_relatorios.py`, `services_operacionais.py` e novos parciais `_grafico_*.html` os KPIs faltantes (com pluralização) e os gráficos variados — com destaque para a pizza de `Vinculados = Defesas + Desistências + Demais` e barras em escalas separadas no *Histórico de indicadores do NUCOMP* (`UX-03`).
   - Atualizar `exportacao.py` e `relatorios/pdf/relatorio.html` para incluir `defesa/pdf/_cabecalho.html` (curso do filtro ou `Núcleo de Computação - NUCOMP`), filtros, data/hora e rodapé paginado (`UX-05`).

4. **Tabelas específicas e selos de status (`cadastro/contas/`, `cadastro/orientacao/`, `defesa/`) — P1 e P2:**
   - Aplicar `.status-stack` em `membros.html` e `painel_aluno.html` (`UX-02`).
   - Ajustar larguras/quebras N0 e aplicar as fusões decididas na seção 0 (Orientações, Docentes, Minhas bancas, Membros externos e Relatório: Artigos), revisando também `orientacoes.html`, `docentes.html`, `membros.html`, `aproveitamento.html`, `_tabela_defesas.html`, `minhas_bancas.html`, `avaliacao.html`, `criterios.html`, `historico.html` e `ouvintes_das_defesas.html` (`UX-01`).
   - Adicionar `data-label` nas tabelas responsivas em `390×844` (`UX-16`).

5. **Correções pontuais de fluxo/telas (`views_tcc.py`, `meu_tcc.html`, `painel_aluno.html`, `turma.html`, `entregas.html`, `sessao.html`, `forms*.py`, `entrar.html`) — N0:**
   - Corrigir `id="id_link"` duplicado com `prefix` em `views_tcc.py`, exibir dados da defesa agendada e unificar cartões/hierarquia em `meu_tcc.html` (`UX-08`).
   - Remover botão voltar duplicado em `painel_aluno.html` (`UX-11`).
   - Tornar links de videochamada clicáveis em `sessao.html` e `_tabela_defesas.html`, e compactar `.filtros` em `defesas.html` / `ouvintes_das_defesas.html` (`UX-12`).
   - Adicionar busca/filtro rápido e botão `Importar alunos` em `turma.html`, link `Acompanhar` em `entregas.html`, destaque de erro em `entrar.html` e `help_text` prévios nos formulários (`UX-07`, `UX-14`, `UX-15`).
