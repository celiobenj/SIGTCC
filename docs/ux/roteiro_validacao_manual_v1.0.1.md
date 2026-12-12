# Roteiro de validação manual – hotfix v1.0.1 (PR #40)

Objetivo: conferir que as correções de usabilidade (UX-01 a UX-16) funcionam e que **nenhuma regra,
mensagem, permissão ou fluxo das US mudou**. Fonte dos achados: `docs/ux/relatorio_usabilidade_2026-12-11.md`.

## 0. Preparação

```powershell
git fetch; git checkout hotfix/v1.0.1; git pull
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py popular_demo --local --senha "Senha123teste" --confirmar
.venv\Scripts\python.exe manage.py runserver
```

`popular_demo` apaga e recria o banco local `sigtcc`: use só em ambiente de teste. Abra
`http://localhost:8000`. Senha de todas as contas demo: `Senha123teste`.

| Perfil | E-mail |
|---|---|
| Coordenador | demo.ricardo.prado@uea.edu.br |
| Secretaria | demo.lucia.barros@uea.edu.br |
| Docente | demo.fernando.lima@uea.edu.br |
| Docente orientador(a) | demo.adriana.viana@uea.edu.br |
| Membro externo | demo.marcos.teixeira@uea.edu.br |
| Aluno (aprovado) | demo.daniel.castro4@… (matrícula 2022000004) |
| Aluno (apto, defesa reagendada) | demo.camila.souza3@… |
| Aluno (sem Relatórios) | demo.hugo.caldas50@… |

Tamanhos de tela a usar (DevTools do navegador > modo dispositivo): **1366×768**, **1920×1080** e
**390×844**. Teste em janela anônima por perfil, para não misturar sessões.

Regra geral de aprovação: marque cada item. Se algo estiver diferente do esperado, anote a tela,
o perfil, o tamanho e tire captura.

## 1. Tabelas (UX-01, UX-02, UX-16)

Em 1366×768 e 1920×1080 **nenhuma tabela pode ter barra de rolagem horizontal**; em 390×844 a
página não pode rolar na horizontal.

| Tela (perfil) | Esperado |
|---|---|
| Orientações > Orientandos (Docente orientador) | 5 colunas: Aluno e Papel, Turma e Curso, Título e Modalidade, Status do TCC e entregas (entregas dentro de "Entregas (N)", que expande), Atas e ações |
| Cadastros > Docentes (Coordenador) | colunas fundidas (nome com e-mail abaixo etc.), sem rolagem |
| Cadastros > Membros externos (Coordenador) | 5 colunas; Acesso com selo e data empilhados e alinhados |
| Cadastros > Secretarias (Coordenador) | sem rolagem; em 390×844 vira cartões com rótulos |
| Minhas bancas (Docente) | Data e Horário numa só coluna |
| Aproveitamento de artigos (`/artigos/`, Coordenador) | botões Homologar/Recusar menores, sem estourar |
| Defesas (Coordenador/Secretaria) | Local ou Link legível |
| Minhas entregas, Histórico de Status, Acompanhamento da entrega (390×844) | viram cartões com o rótulo de cada campo |

Também confirmar: os botões **Alterar/Inativar/Homologar/Recusar** continuam fazendo o mesmo de antes.

## 2. Relatórios (UX-03, UX-04, UX-05, UX-11)

1. **Menu (Coordenador):** Gestão > Relatórios expande e mostra 10 subitens; Secretaria 6; Docente 5;
   Membro externo 1 (o aluno sem permissão não vê o item). Clicar num subitem abre o relatório direto
   e o item fica **destacado**, com o grupo aberto.
2. **Tela `/relatorios/`:** título exatamente "Selecione um relatório na lista" e cartões clicáveis.
3. **Dashboards:** cada relatório mostra KPIs (no máximo 4), gráficos SVG legíveis e a tabela.
   Conferir: Atividades por docente, Produção de TCCs, Artigos (KPI "Em Análise"), Formação e evasão,
   Membros externos, Defesas realizadas, Turmas e alunos, Aluno e orientador, Horas de ouvintes.
   **Histórico do NUCOMP:** KPIs com variação (Δ), pizza, colunas e barras agrupadas, sem curvas
   misturando escalas diferentes.
4. **Artigos (tela):** colunas fundidas (Aluno e Orientador; Veículo e Estrato Qualis/CAPES).
5. **Exportação:** baixar **CSV, XLSX e PDF** de pelo menos dois relatórios (um com curso específico,
   um com "Todos"):
   - CSV e XLSX continuam com **todas as colunas separadas** (Artigos: 8 colunas) e sem cabeçalho
     institucional.
   - PDF: logos e cabeçalho institucional; título centralizado; linha "Filtros:"; rodapé
     "Página X de Y"; com curso escolhido mostra o nome do curso, com "Todos" mostra
     "Núcleo de Computação - NUCOMP". Comparar com `docs/Modelo Ata final.pdf`.
6. **Trilha (breadcrumb)** nas telas internas e o item do menu continuam corretos ao entrar em
   Turmas > uma turma > aluno (aluno e docente).

## 3. Meu TCC (UX-08)

Com o aluno **Camila** (defesa reagendada) e o **Daniel** (aprovado), abrir Meu TCC:

- Existe **um único cartão "Defesa"** com os blocos: Sessão agendada, Resultado, Documentos da defesa,
  e o parecer / Data Limite da Versão Final **sem repetição**.
- Textos literais iguais aos de antes (ex.: "Disponível após a liberação do resultado").
- O botão "Folha de Aprovação (PDF)" continua funcionando.
- No navegador (F12 > Console) não há aviso de id duplicado; o campo Link da Versão Final tem
  id próprio.

## 4. Formulários e acessibilidade (UX-06, UX-07, UX-09, UX-14)

- **Login com senha errada:** a mensagem é a mesma de antes e o campo fica com borda de erro.
- **Primeiro acesso:** matrícula, e-mail institucional e "e-mail válido por 24 horas" com dica de
  formato; campos obrigatórios marcados com `*`. Preencher vários campos errados: só o **primeiro**
  campo inválido é apontado (ordem da US-10 mantida).
- Dica fixa de "caracteres" some quando há contador.
- **Telas públicas** (login, esqueci a senha): sem faixa cinza atrás do texto.
- **Contraste/alvos:** textos de apoio legíveis; botões e links com pelo menos 44 px de área de toque
  em 390×844.
- Teclado: Tab percorre os formulários na ordem; leitor de tela não lê o nome dos ícones.

## 5. Menu mobile (UX-10) – em 390×844

Abrir o menu (hambúrguer) > aparece fundo escurecido; **Esc** fecha; clique fora fecha;
redimensionar para desktop não deixa o menu sobreposto ao conteúdo.

## 6. Filtros e Painel (UX-12, UX-13, UX-15)

- **Defesas / Ouvintes das defesas:** filtros compactos em uma linha, botão "Filtrar" dentro do
  bloco; Local ou Link: URL vira link "Acessar sala" que abre em nova aba; texto simples continua
  texto.
- **Painel do aluno** (Turmas > aluno): chip "Status da Conta" com largura normal; trilha e um
  único botão "Fechar".
- **Turma > aba Alunos:** botão "Importar alunos" visível; barra de busca; filtro com **uma única
  lista, Status do TCC**; filtrar esconde/mostra blocos sem recarregar.

## 7. O que muda em cada US (somente texto da documentação)

Nenhuma US muda de comportamento, regra, permissão, mensagem ou cenário de aceite. Os ajustes abaixo
são só de redação dos documentos no Drive (Q-165) e **não foram editados em `docs/fonte/`**:

| US | Ajuste | O que o usuário vê agora |
|---|---|---|
| US-05 | Passo 2: lista de membros externos | Nome Completo com o e-mail abaixo, na mesma coluna |
| US-88 | Passo 5: colunas do relatório Artigos | Aluno com Orientador abaixo; Veículo com Estrato abaixo (exportação inalterada) |
| US-31, US-47, US-33, US-88, US-32, US-89 | Passos 1 e 2 (Coordenador/Docente) | Relatórios é expansível no menu, com os relatórios como subitens; a tela Relatórios mostra cartões |
| US-48, US-49, US-34, US-35 | Passos 1 a 3 (Secretaria) | Idem; mensagem "Selecione um relatório na lista" mantida |
| US-51 | Passo 2 e campo Tela | Documentos da defesa passa a ser um bloco dentro da seção Defesa |

Também alteradas as **specs do repositório** (já no PR): 002 (Contas), 004 (Turmas), 009 (Documentação e
encerramento), 010 (Dashboards) e 011 (Apoio operacional), na seção "Atualização de interface".

## 8. Fora do escopo (não reprovar por isso)

- N2-01 a N2-05 não foram implementados (dependem de mudança de US).
- Docentes, Defesas e relatórios ainda têm rolagem **dentro da tabela** em 390×844 (a página não rola).
- Gráficos de relatórios são SVG simples, sem animação.

## 9. Parecer

- [ ] Aprovado integralmente para merge
- [ ] Solicitação de ajustes (listar: tela, perfil, tamanho, captura)
