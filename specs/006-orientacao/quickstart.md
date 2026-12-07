# Quickstart: validação da feature 006 (Orientação, Atas e Publicações)

**Feature**: [spec.md](spec.md) | **Rotas**: [contracts/rotas.md](contracts/rotas.md) | **Modelo**: [data-model.md](data-model.md)

Roteiro para provar que a feature funciona de ponta a ponta, **sempre pela navegação** (SC-005):
nenhum passo digita endereço. Use a base de desenvolvimento local (PostgreSQL 16) e as contas de
teste criadas pelo comando da spec 003. Não repita senhas no chat nem em documentos; elas ficam no
arquivo de exemplo de configuração do projeto.

## 1. Pré-requisitos

```bash
.venv/Scripts/python.exe manage.py migrate
```

```bash
.venv/Scripts/python.exe manage.py test sigtcc.apps.cadastro --keepdb
```

A suíte completa deve passar, inclusive os testes das specs 003 a 005 ajustados pelo IC-11.

Dados mínimos, criados pela interface ou pelas fábricas de `tests/apoio_orientacao.py`:

| Papel | Conta | Situação |
|---|---|---|
| Professor da Disciplina | P | turma de TCC 1 de Sistemas de Informação (sem orientador automático) com 3 alunos: A1 com Proposta, A2 sem Proposta e A3 |
| Docentes | D1, D2, D3 | 'Ativa'; D3 sem nenhum vínculo |
| Coordenador | C | de Sistemas de Informação |
| Secretaria | S | do mesmo curso |
| Turma de TCC 2 de Engenharia de Computação | — | orientador automático, para o passo 9 |

## 2. Pedido e resposta (US-17, US-18; SC-001, SC-002)

1. A1: "Turmas" → turma → "Meu TCC", seção Orientação. Escolha D1 em "Indicar orientador" e acione
   "Enviar pedido". **Esperado**: "Pedido enviado a [D1]. Aguardando resposta", lista bloqueada e
   "Cancelar Pedido". Tempo menor que 1 minuto.
2. D1: o sino (MO-01) abre "Orientações" com o pedido. "Ver proposta" mostra o Resumo; "Fechar"
   volta. Acione "Aceitar". **Esperado**: MO-15; A1 aparece na tela de orientandos com o Papel
   Orientador. A1 recebe MO-02 e P recebe MO-04, que leva ao painel de A1.
3. A2 (sem Proposta) indica D2; D2 recusa. **Esperado**: "Pedido recusado"; A2 vê a lista livre de
   novo e recebe MO-03; P **não** é avisado (Q9).
4. D3, sem vínculos: o menu tem "Orientações", e a tela abre com as 3 seções vazias (MO-24, Q11).
5. A1 troca para D2 ("Trocar de orientador"). D2 aciona "Ver proposta" e vê o Resumo (IC-05) e
   depois "Aceitar". **Esperado**: D1 recebe MO-05 e perde A1 da tela de orientandos e o acesso às
   atas (Q10). A seção Orientação de A1 mostra D2 e o histórico (FR-049).
5a. Docente com 5 orientandos ativos (TCC 1 + TCC 2) recebe um novo pedido. **Esperado**: a seção
   "Pedidos de orientação" mostra o alerta amarelo da MO-28 ("Você já possui 5 orientandos...").
   Acione "Aceitar". **Esperado**: o aceite é gravado, a MO-15 aparece e, logo abaixo, o aviso
   "Você passou a ter 6 orientandos, acima da recomendação de 5." Com 4 orientandos, nenhum alerta
   (FR-054; DF-18-01, DF-18-02).
6. D1 abre o link antigo do pedido de A1: **Esperado** "Aceito" com data e hora, sem botões.

## 3. Coorientação (US-45, US-36)

7. A1: "Registrar coorientador" → Docente do NUCOMP → D3. **Esperado**: "Aguardando Aceite"; D2
   notificado (MO-08). No e-mail de D3 (MO-07), "Aceitar" **só abre** a tela com o convite
   destacado (Q14); a resposta é dada na tela.
8. D3 aceita: "Convite aceito"; o trabalho aparece com o Papel Coorientador, só com "Atas" e
   "Registrar ata". A1 registra um "Externo ao NUCOMP" com um e-mail já cadastrado em outro
   trabalho: **Esperado** MO-25 no início da seção Orientação (não fora da tela, DF-45-04), com Nome
   e Instituição mantidos (Q13). Na janela do externo, digite até o limite em Nome (150), E-mail
   (100) e Instituição (150). **Esperado** (FR-055): contador "Caracteres restantes: 0" em
   vermelho, o campo não aceita mais caracteres e a mensagem do campo aparece junto a ele
   ("O nome deve conter apenas letras e até 150 caracteres", MO-29 e "Informe a instituição com até
   150 caracteres").
9. Na turma de TCC 2 de Engenharia de Computação, a seção Orientação mostra o professor como
   Orientador, sem listas.

## 4. Atas (US-19)

10. A1: seção "Atas de orientação" → "Registrar ata" com data de ontem. **Esperado**: "Ata
    registrada"; "Cancelar" e "Salvar" voltam à seção. Data de amanhã → "A Data do Encontro não pode
    ser futura".
11. D2: "Orientações" → linha de A1 → "Atas" → "Comentar": digite (ou cole) até 1.000 caracteres
    → contador em 0, em vermelho, o campo não aceita mais e a MO-19 aparece junto a ele; o mesmo na
    Pauta e nas Metas (2.000), no registro e no "Editar" (FR-055). Com 20 caracteres, o comentário
    aparece com autor, data e hora; um comentário longo sem espaços fica dentro do card
    (DF-62-02). "Voltar" leva à tela de orientandos.
12. P: turma → bloco de A1 → painel → Atas: só leitura, sem "Registrar ata", "Editar" nem
    "Comentar"; "Voltar" leva ao painel.

## 5. Painel do aluno (US-41) e aba Alunos

13. P: turma → aba "Alunos": 3 blocos, só leitura, com "Sem orientador" e "Sem Proposta" onde
    couber. O bloco abre o painel com as 7 seções. **Esperado nos botões**: A1 (com Proposta, "Em
    Andamento") mostra "Encerrar participação"; A2 e A3 ("Sem Proposta") mostram "Excluir aluno",
    mesmo com pedido de orientação (o pedido não impede a exclusão; spec 004, Clarifications de
    2026-10-24). "Encerrar participação" (A1) → "Cancelar" volta ao **painel** (IC-03). "Fechar"
    volta à aba.
14. *Pré-condição*: na turma de TCC 2 de Engenharia de Computação, o aluno salva a Proposta antes
    ("Transferir aluno" só aparece com o TCC "Em Andamento" ou "Apto para Defesa", RBN-CAD-05.6).
    S (Secretaria) abre essa turma: blocos sem painel, com "Transferir aluno" (Q4). *Teste de permissão, não de navegação*: abrir o painel pelo endereço
    dá 403 (M-02).
15. Endereço antigo `alunos/<id>/` (link guardado da spec 003; único passo que usa endereço, para
    provar o redirecionamento): leva ao painel (Q12).

## 6. Apto para Defesa e Correções Conferidas (US-42; FR-016)

16. Sem a entrega "Documento para Defesa" na turma: o botão aparece indisponível com o texto da US-42.
    Com a entrega enviada, Área e Palavra-Chave: "Apto para Defesa" → "Confirmar" → "TCC indicado
    como apto para defesa", e a etiqueta substitui o botão. O histórico (link da linha) mostra o
    gatilho; "Fechar" volta.
17. TCC 2 de Sistemas de Informação com "Aprovado com Correções" (fábrica): o botão só aparece depois
    do envio da Versão Final. Confirmar mostra a etiqueta "Correções conferidas em …". P devolve para
    ajuste pelo painel: a conferência é apagada (Q2) e a tela volta ao painel.

## 7. Publicação e aproveitamento (US-46, US-20)

18. A1 (Artigo Científico): seção "Publicação do artigo" → Link sem `https://` → mensagem da US. Com
    Qualis B1 e Status Aceito → "Publicação salva", etiqueta "Em Análise".
19. C: menu "Gestão" → "Aproveitamento de artigos" (filtro no curso de C) → "Homologar" →
    "Aproveitamento homologado". Filtro em outro curso: sem botões.
20. A1 muda o Qualis: volta a "Em Análise". C homologa de novo. Com a liberação simulada pelo
    gatilho (fábrica), "Recusar" fica indisponível no artigo Homologado (US-20 E3). A1 muda o
    Qualis outra vez: volta a "Em Análise", e C vê "Homologar" e "Recusar" (Q16).

## 8. Cancelamentos e TCC 2 (FR-050, FR-051)

21. *Pré-condição*: A3 salva a Proposta antes de pedir orientação ("Encerrar participação" só
    aparece com o TCC "Em Andamento" ou "Apto para Defesa", RBN-CAD-08.4). Pedido pendente de A3
    a D1; P encerra a participação de A3. D1 abre o link: MO-12 (texto de
    pedido).
22. TCC 1 aprovado com convite pendente, matriculado no TCC 2 (fábrica): o convite vira 'Cancelado'
    e o link mostra MO-18. As atas do TCC 1 aparecem abaixo na lista do TCC 2, e a tela do
    Coordenador mostra o artigo uma só vez.
23. Pedido pendente de A2 (TCC "Sem Proposta") a D1; P arquiva a turma (depois de resolver os
    demais TCCs). **Esperado**: D1 recebe a MO-26 no sino, que leva à tela Orientações; o pedido
    sumiu de "Pedidos de orientação" e o link antigo mostra o texto de link da MO-26 (Q17).

## 9. Resultado esperado

- Todos os passos chegam às telas pela navegação, exceto o passo 15, que é de propósito, e a
  conferência de permissão do passo 14.
- Mensagens iguais às US ou às MO da spec (SC-003).
- `lint.bat` sem erros e suíte completa passando antes do PR.

## 10. Execução registrada (T061)

Roteiro executado por Célio Benjamim em 24/10/2026, passos 1 a 23, pela navegação.

| Passo(s) | Resultado |
|---|---|
| 1 a 6, 8 a 12, 15 a 17, 19, 20, 22 e 23 | Conforme o esperado. |
| 7 | Defeito: a janela "Registrar coorientador" mostrava as duas caixas (Docente e Externo). Corrigido: só a caixa do Tipo escolhido fica visível (`static/js/alternar_tipo.js`); sem JavaScript as duas aparecem e o servidor decide (commit `dca41d1`). |
| 13 | Defeito: aluno "Sem Proposta" com pedido de orientação não podia ser excluído nem encerrado. Corrigido pela decisão de Célio Benjamim (Q-120; spec 004, Clarifications Q20; IC-15): o pedido não impede a exclusão (commit `9cf47f5`). |
| 14 e 21 | Sem defeito: o resultado diferente vinha da pré-condição que faltava no roteiro (o aluno precisa ter salvo a Proposta). Pré-condições acrescentadas (commit `9a51f52`). |
| 18 | Conferido sem defeito. |

Conferência visual em 360, 768 e 1280 px sem problema; console do navegador sem erros.
