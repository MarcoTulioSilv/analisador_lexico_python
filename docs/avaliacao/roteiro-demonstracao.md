# Roteiro da apresentação: Visualizador Léxico de Python

Demonstração ao vivo na sua máquina, no projetor, com cerca de **12 minutos** de apresentação mais
5 minutos para o questionário. Em cada passo, **[clique]** diz o que fazer e *"fala"* traz uma
sugestão do que dizer.

Este é o **roteiro padronizado** do [protocolo de avaliação](protocolo-de-avaliacao.md) (seção 5).
Siga a mesma ordem e os mesmos exemplos, inclusive os de erro, para que todos os avaliadores vejam a
mesma demonstração. Evite falas que induzam a resposta, como "isso ajuda muito a aprender": descreva
o que a ferramenta faz e deixe o julgamento para os colegas.

---

## Antes da aula (no dia anterior, com internet)

1. **Atualize e reconstrua tudo:**

   ```powershell
   cd "C:\Users\marco\Desktop\CC\projeto compiladores\visualizador-lexico-python"
   git checkout main
   git pull
   docker compose up --build -d
   ```

   O `--build` precisa de internet. Na véspera da Etapa 4, sem internet, o build falhou e o Docker
   usou uma imagem antiga. Por isso, **construa na véspera** e, no dia, suba **sem** `--build`.

2. **Rode os testes uma vez**, para ter certeza de que está tudo certo (e para mostrar, se der tempo):

   ```powershell
   docker compose --profile testes run --rm testes
   ```

   Devem aparecer `117 passed`.

3. **Monte o Google Forms** seguindo o [formulario-google-forms.md](formulario-google-forms.md), ligue-o
   a uma planilha de respostas, copie o link curto e gere o QR code. No Chrome, com o formulário
   aberto: botão direito na página → **Criar código QR para esta página**. Responda uma vez como
   teste e depois **apague essa resposta de teste** (Respostas → ⋮ → Excluir todas as respostas).

---

## No dia, 10 minutos antes

1. **Abra o Docker Desktop** e espere ele ficar pronto (ícone da baleia parado).
2. **Suba o sistema, sem `--build`:**

   ```powershell
   cd "C:\Users\marco\Desktop\CC\projeto compiladores\visualizador-lexico-python"
   docker compose up -d
   docker compose ps
   ```

   O `backend` deve aparecer como `healthy`.
3. **Abra http://localhost:8080** no navegador, em tela cheia (**F11**).
4. **Ajuste o zoom para 125% ou 150%** (**Ctrl +**), para a turma ler do fundo da sala.
5. **Teste uma vez:** escolha o exemplo 1 e clique em Analisar.
6. **Feche notificações e abas pessoais.** Deixe abertas só:
   - o sistema;
   - o QR code do formulário de avaliação;
   - de reserva, a pasta `docs\evidencias` com os prints.

---

## Roteiro

### 1. Abertura, cerca de 1 minuto

*"Este é um software educacional que mostra como um compilador lê um programa em Python. O público
é quem está começando: alunos de ensino médio ou do início da graduação. A ideia central é mostrar que
o compilador trabalha em fases: primeiro reconhece as palavras, os tokens, e depois verifica se elas
formam frases válidas, montando uma árvore."*

*"Tudo roda em Docker, com um backend em Python. O analisador léxico e o sintático foram escritos à
mão, sem bibliotecas prontas, justamente para que o código também seja didático."*

*"Os objetivos de aprendizagem são três: entender o que é token e lexema, entender como o parser
organiza os tokens numa árvore seguindo uma gramática, e saber ler os erros léxicos e sintáticos. Eu
sou o autor da ferramenta; no fim vou pedir uma avaliação anônima de vocês."*

### 2. Análise léxica, cerca de 3 minutos

1. **[clique]** Seletor de exemplos → **"2. Strings: 17 é diferente de "17""** → **Analisar**.
2. Mostre o **código colorido** e a **tabela de tokens**.

   *"O scanner leu o código e quebrou em tokens. Cada token tem uma categoria, o lexema, que é o texto
   exato, e a posição. Reparem: o `17` sem aspas virou LITERAL_INTEIRO, e o `"17"` com aspas virou
   LITERAL_STRING. O tipo do valor começa a ser decidido aqui, só pela forma como foi escrito."*

3. **[clique]** No **Passo a passo do scanner**, em **▶ Reproduzir**. Deixe rodar uns 5 passos e pause.

   *"Aqui dá para acompanhar o scanner lendo token por token, com a explicação de cada um."*

4. **[clique]** Exemplo **"7. Vários erros léxicos"** → **Analisar**.

   *"Agora com erros: um número com dois pontos, um arroba e um número colado em letras. O scanner não
   para no primeiro erro: ele mostra os três, cada um com linha, coluna e uma explicação, e sublinha
   no código."*

### 3. Análise sintática, cerca de 5 minutos (a parte principal)

1. **[clique]** Exemplo **"8. Precedência: 10 + 5 * 2"** → **Analisar**. Desça até **Árvore sintática**.

   *"Agora entra o parser. Ele pega os tokens e verifica se formam comandos válidos segundo uma
   gramática, e monta a árvore sintática abstrata, a AST."*

2. Aponte a primeira atribuição.

   *"Por que 10 + 5 * 2 dá 20, e não 30? Olhem a árvore: a multiplicação está **abaixo** da adição.
   O que está embaixo é calculado primeiro. É assim que a precedência aparece na estrutura."*

3. **[clique]** No nó **Multiplicação (\*)**.

   *"Ao clicar num nó, o trecho do código fica destacado, e aparece a regra da gramática que o
   reconheceu: `termo = unario { ... }`. Cada nó mostra a sua regra, o que liga a teoria da gramática
   à prática."*

4. **[clique]** Em **Construção passo a passo**, **Próximo ▶**, umas 5 vezes, até a multiplicação.

   *"Aqui vemos a ordem em que o parser constrói a árvore: primeiro os números, depois a
   multiplicação e, só depois, a adição que junta tudo."*

5. **[clique]** Aba **Árvore de derivação**.

   *"Esta é a árvore de derivação, com todas as regras e todos os tokens, inclusive os parênteses. Ela
   é bem maior: olhem a contagem lá em cima, 22 nós na AST contra 105 na derivação. A AST é o resumo
   com o que importa para o significado."*

6. Volte à aba **AST** e mostre a terceira linha, `(10 + 5) * 2`.

   *"Com parênteses a árvore muda: agora a adição fica embaixo. E os parênteses nem aparecem na AST: a
   própria forma da árvore já diz o que vem primeiro."*

### 4. Erros sintáticos, cerca de 2 minutos

1. **[clique]** Exemplo **"10. Vários erros sintáticos"** → **Analisar**.

   *"Aqui os tokens estão todos certos: o resumo léxico está verde. Mas a ordem está errada. O parser
   encontra quatro erros, um por linha: uma conta pela metade, dois operadores seguidos, um parêntese
   sobrando e um número no lugar do nome."*

2. Aponte um erro da lista.

   *"Cada erro diz o que foi encontrado, o que era esperado e qual regra da gramática não foi
   respeitada. Depois de um erro, o parser pula para a próxima linha e continua, para mostrar todos
   de uma vez."*

3. **(Opcional, se der tempo)** Digite `x += 1` e analise.

   *"O += não está no subconjunto, e o parser sugere a forma certa: x = x + 1."*

### 5. Fechamento e questionário, cerca de 1 minuto + 5 de respostas

*"Por trás disso tudo há mais de 500 testes automatizados e 13 casos de teste funcionais documentados.
Entre os testes, um compara o nosso scanner e o nosso parser com os do próprio Python, para garantir
que reconhecemos os tokens e montamos a árvore do mesmo jeito que ele."*

**[clique]** Abra o **QR code** do formulário.

*"Peço que vocês respondam esta avaliação rápida, de uns 5 minutos. Ela é anônima: o formulário não
pede nome nem e-mail. As respostas vão para o artigo da disciplina, só de forma agregada. Críticas e
sugestões ajudam tanto quanto elogios."*

Enquanto os colegas respondem, **não comente as perguntas** (protocolo, seção 5). No fim da aula, no
Forms: **Respostas → desligue "Aceitando respostas"**.

---

## Plano B (se algo der errado)

| Problema | O que fazer |
| --- | --- |
| A página não abre (`localhost:8080`) | Rode `docker compose ps`. Se o backend não estiver `healthy`, rode `docker compose restart` e espere uns 20 s |
| O Docker Desktop não abre ou demora | Mostre os **prints** em `docs\evidencias`: `interface.png`, `erros-lexicos.png`, `arvore-sintatica.png`, `arvore-derivacao.png` e `erros-sintaticos.png`. Eles cobrem a demonstração inteira |
| Aparece "Não foi possível comunicar com o servidor" | O frontend subiu, mas o backend não. Rode `docker compose restart backend` |
| A tela fica pequena no projetor | Use **Ctrl +** para aumentar o zoom |
| Perguntarem algo técnico (gramática, testes) | Abra o `README.md` ou o `docs\gramatica.md` no GitHub |

## Depois da aula

```powershell
docker compose down
```
