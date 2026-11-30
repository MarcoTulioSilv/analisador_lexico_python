# Formulário de avaliação por pares (Google Forms)

Texto exato do formulário, pronto para montar no Google Forms. Cada item tem um código (P, L, N, G, A)
que liga a pergunta ao [protocolo de avaliação](protocolo-de-avaliacao.md) (seção 4). Os itens **N1 a
N4** são as **perguntas da novidade**.

Tempo de resposta: cerca de 5 minutos. Total: 1 pergunta de consentimento, 2 de perfil, 12 de escala,
1 de escolha e 3 abertas.

---

## Como montar (cerca de 10 minutos)

1. Acesse **forms.google.com** → **Em branco**.
2. **Título:** `Avaliação do Visualizador Léxico de Python`
3. **Descrição:**

   > Avaliação por pares do software educacional apresentado na disciplina de Compiladores. A
   > ferramenta mostra como um compilador lê um programa em Python: a análise léxica (tokens) e a
   > análise sintática (árvore). Você vai avaliar o que viu na demonstração. Leva cerca de 5 minutos.

4. **Configurações** (aba Configurações):
   - **Respostas → Coletar endereços de e-mail:** *Não coletar*.
   - **Respostas → Limitar a 1 resposta:** **desligado**. Ligado, ele exige login e quebra o anonimato.
   - **Apresentação → Mostrar barra de progresso:** ligado.
   - **Apresentação → Mensagem de confirmação:**
     `Obrigado! Suas respostas são anônimas e serão usadas apenas de forma agregada no artigo da disciplina.`
5. Crie as **seções** e as perguntas abaixo, na ordem. Para criar uma seção, use o ícone de duas barras
   (**Adicionar seção**).
6. **Escala de 1 a 5:** use o tipo **Escala linear**, de 1 a 5, com os rótulos
   **1 = Discordo totalmente** e **5 = Concordo totalmente**. Itens de escala são **obrigatórios**, e
   os abertos, **opcionais**.
7. **Respostas → Vincular ao Planilhas → Criar uma nova planilha.** Essa é a planilha de dados da
   análise.
8. **Enviar** → ícone de link → **Encurtar URL**. Copie o link e gere o QR code.

> A planilha "Avaliação: Visualizador Léxico de Python" criada antes no seu Drive foi **substituída**
> por este formulário: o enunciado da Etapa 5 pede um Forms anônimo, e o Forms garante o anonimato, o
> que a planilha compartilhada não garantia. Você pode apagá-la do Drive.

---

## Seção 1: Consentimento

**C1. Termo de consentimento** *(Múltipla escolha, obrigatória)*

Descrição da pergunta (copie):

> Esta avaliação faz parte de um trabalho da disciplina de Compiladores. A participação é voluntária
> e anônima: não são coletados nome, e-mail nem outros dados pessoais. As respostas serão usadas
> apenas de forma agregada (médias, contagens e trechos de comentários sem identificação) no artigo da
> disciplina. Você pode desistir a qualquer momento antes de enviar.

Opções:
- `Concordo em participar`
- `Não concordo`

Configuração: clique em ⋮ → **Ir para a seção com base na resposta**:
- "Concordo em participar" → **Continuar para a próxima seção**;
- "Não concordo" → **Enviar formulário**.

---

## Seção 2: Sobre você

**P1. Você já cursou ou está cursando a disciplina de Compiladores?** *(Múltipla escolha, obrigatória)*
- Sim, já cursei
- Estou cursando agora
- Não

**P2. Como você avalia seu conhecimento prévio sobre compiladores (análise léxica e sintática)?**
*(Escala linear 1 a 5, obrigatória. Rótulos: 1 = Nenhum conhecimento, 5 = Domino bem o assunto)*

---

## Seção 3: Qualidade do recurso educacional

Descrição da seção:
> Avalie o que você viu na demonstração. 1 = Discordo totalmente, 5 = Concordo totalmente.

*(Escala linear 1 a 5, obrigatórias)*

**L1.** As informações mostradas pela ferramenta (tipos de token, árvore, regras e mensagens de erro)
são corretas e estão num nível de detalhe adequado para iniciantes.

**L2.** Fica claro o que a ferramenta pretende ensinar: como um compilador reconhece os tokens e
organiza o programa numa árvore.

**L3.** As mensagens de erro (léxico e sintático) indicam onde está o problema e o que era esperado.

**L4.** A ferramenta despertaria o interesse de alunos iniciantes pelo funcionamento de um compilador.

**L5.** A forma visual (cores por categoria, tabela de tokens, árvore com formas) facilita entender as
informações.

**L6.** Pelo que foi demonstrado, a interface parece fácil de usar e de navegar.

---

## Seção 4: Recursos específicos da ferramenta (novidade)

Descrição da seção:
> Estas perguntas tratam de dois recursos centrais da ferramenta: a construção passo a passo e a regra
> da gramática exibida na árvore e nos erros. 1 = Discordo totalmente, 5 = Concordo totalmente.

*(Escala linear 1 a 5, obrigatórias)*

**N1.** A **construção passo a passo** (o scanner lendo token por token e o parser montando a árvore nó
por nó) me ajudou a entender como essas duas etapas do compilador trabalham.

**N2.** Ver a **ordem em que a árvore é construída** (primeiro os valores, depois as operações que os
juntam) deixou mais claro por que, em `10 + 5 * 2`, a multiplicação fica abaixo da adição.

**N3.** Mostrar a **regra da gramática em cada nó** da árvore me ajudou a relacionar a gramática formal
com a árvore produzida.

**N4.** Mostrar a **regra da gramática violada em cada erro sintático** me ajudou a entender por que o
código estava errado.

**N5. Qual destes recursos mais ajudou você a entender o funcionamento do compilador?**
*(Múltipla escolha, obrigatória)*
- Tabela de tokens
- Código colorido por categoria
- Passo a passo do scanner
- Construção da árvore passo a passo
- Regra da gramática nos nós e nos erros
- Árvore de derivação ao lado da AST
- Mensagens de erro
- Outro (ativar a opção "Outro")

---

## Seção 5: Avaliação geral

*(Escala linear 1 a 5, obrigatórias)*

**G1.** A ferramenta seria útil para **alunos iniciantes** (ensino médio ou início da graduação)
aprenderem como um compilador funciona.

**G2.** Eu recomendaria essa ferramenta para quem está estudando compiladores.

---

## Seção 6: Comentários (opcionais)

*(Parágrafo, opcional)*

**A1.** O que mais ajudou você a entender o funcionamento do compilador?

**A2.** O que poderia ser melhorado ou acrescentado na ferramenta?

**A3.** Algo na demonstração ficou confuso ou pareceu incorreto?

---

## Conferência do formulário contra o protocolo

| Exigência | Onde está |
| --- | --- |
| Anônimo | Sem e-mail, sem login, sem nome; perfil só com P1 e P2 |
| Consentimento | C1, com saída imediata para quem não concorda |
| Questões objetivas e escalas | L1–L6, N1–N4, G1–G2 (1 a 5); P1 e N5 (múltipla escolha) |
| Campos abertos | A1–A3 |
| **Pergunta sobre a novidade** | **N1 e N2** (construção passo a passo, QA1); **N3 e N4** (regra da gramática, QA2); N5 (comparativa) |
| Fundamentação na literatura | L1–L6 adaptam as dimensões do LORI (Leacock e Nesbit, 2007); ver protocolo, seção 3 |
