# Protocolo de avaliação

Protocolo da avaliação do **Visualizador Léxico de Python** (Etapa 5). Ele foi definido **antes** da
aplicação, para que os critérios não sejam escolhidos depois de conhecer as respostas.

Documentos relacionados:
- [formulario-google-forms.md](formulario-google-forms.md): o instrumento;
- [testes-funcionais.md](testes-funcionais.md): os casos de teste e os resultados;
- `resultados-e-analise.md`: escrito depois da aplicação.

---

## 1. O que se quer avaliar

O software ensina a iniciantes as duas primeiras fases de um compilador: a análise léxica (tokens) e a
sintática (AST). A **novidade** proposta tem duas partes:

1. **Construção passo a passo:** o scanner lendo o código token por token e o parser montando a AST nó
   por nó, na ordem real de construção (primeiro as folhas, depois as operações), com uma explicação
   em cada passo.
2. **Regra da gramática visível:** cada nó da árvore e cada erro sintático mostram a regra EBNF
   envolvida, ligando a gramática formal ao resultado da análise.

### Perguntas de avaliação

| Código | Pergunta | Ligada a |
| --- | --- | --- |
| **QA1** | A construção passo a passo é percebida como útil para entender como o scanner e o parser trabalham? | Novidade 1 |
| **QA2** | Mostrar a regra da gramática nos nós e nos erros é percebido como útil para ligar a gramática à árvore e aos erros? | Novidade 2 |
| **QA3** | A ferramenta é percebida como correta, clara e útil para iniciantes? | Qualidade geral |
| **QA4** | O software se comporta como especificado com entradas válidas e inválidas? | Testes funcionais |

QA1 a QA3 são perguntas sobre **percepção**: medem o que os avaliadores relatam, e não a
aprendizagem. QA4 é sobre **comportamento observável** e é respondida pelos testes funcionais.

---

## 2. Literatura consultada

### 2.1 Graciano Junior et al. (2022), modelo do evento-alvo

> GRACIANO JUNIOR, W.; GROSSERT, I. T. S.; CASTELLO BRANCO NETO, W.; AVILA, A. J. Ferramenta
> interativa para o ensino de compiladores. In: SIMPÓSIO BRASILEIRO DE EDUCAÇÃO EM COMPUTAÇÃO (EDUCOMP),
> 2., 2022, Online. **Anais** [...]. Porto Alegre: Sociedade Brasileira de Computação, 2022. p. 224-233.
> DOI: https://doi.org/10.5753/educomp.2022.19217.

**Síntese.** É uma aplicação web (Angular no frontend, Python no backend) que apoia o ensino das
análises léxica e sintática. A proposta central é **exibir o passo a passo** do processamento, inclusive
a construção da árvore. Os autores classificam a pesquisa como aplicada, qualitativa e estudo de caso.
- **Testes preliminares:** feitos com os autores, os orientadores e cinco alunos que já tinham cursado
  a disciplina.
- **Teste posterior:** a ferramenta foi disponibilizada à turma, mas só **5 alunos** usaram e
  responderam ao formulário, e **os resultados não foram incluídos no artigo** por causa do baixo
  número de avaliações.
- **Respostas:** apontaram a necessidade de um manual e de exemplos prontos.
- **Trabalho futuro declarado:** avaliação com professores e alunos de várias instituições.

**O que este trabalho aproveita:**
- é a referência mais próxima, no mesmo evento e com a mesma ideia de passo a passo;
- mostra uma **lacuna de avaliação**: não há protocolo nem resultados publicados.

Por isso este protocolo documenta o método **antes** da aplicação e publica os resultados mesmo que a
amostra seja pequena, declarando as limitações. A falta de exemplos prontos, apontada lá, já foi
tratada aqui (10 exemplos e um tutorial).

### 2.2 Almeida-Martínez, Urquiza-Fuentes e Velázquez-Iturbide (2009), visualização de árvores sintáticas

> ALMEIDA-MARTÍNEZ, F. J.; URQUIZA-FUENTES, J.; VELÁZQUEZ-ITURBIDE, J. Á. Visualization of syntax
> trees for language processing courses. **Journal of Universal Computer Science**, v. 15, n. 7,
> p. 1546-1561, 2009. DOI: https://doi.org/10.3217/jucs-015-07-1546.

**Síntese.** O VAST visualiza árvores sintáticas **e o seu processo de construção** (animação passo a
passo) em cursos de compiladores. A avaliação combinou métodos:
- uma **revisão de especialista**, que levou a melhorias na manipulação da árvore;
- uma **avaliação observacional** com estudantes, em duas sessões;
- uma **avaliação pedagógica** com **11 estudantes** voluntários, em delineamento de **grupo único com
  pré e pós-teste**. As questões do pós-teste foram mapeadas a quatro níveis da taxonomia de Bloom.

Os autores declaram que **a generalização é limitada** pelo grupo único e pelo baixo número de
participantes. Eles citam que o uso **ativo** da visualização melhora a aprendizagem.

**O que este trabalho aproveita:**
- é a ferramenta mais próxima da novidade (construção da árvore passo a passo);
- mostra que, nessa área, uma avaliação com **amostra pequena** é aceitável **se as limitações forem
  declaradas**;
- combina vários métodos: aqui, testes funcionais mais o questionário de revisão;
- mostra o custo de um pré/pós-teste (tutorial, exercícios, sessões separadas), que não cabe nesta
  etapa e fica como trabalho futuro.

### 2.3 Leacock e Nesbit (2007), avaliação de recursos educacionais por revisores

> LEACOCK, T. L.; NESBIT, J. C. A framework for evaluating the quality of multimedia learning
> resources. **Educational Technology & Society**, v. 10, n. 2, p. 44-59, 2007.

**Síntese.** O artigo apresenta o fundamento teórico do **LORI** (*Learning Object Review Instrument*),
um instrumento para obter **notas e comentários de revisores** sobre recursos digitais de aprendizagem.
- **Dimensões:** são nove: qualidade do conteúdo, alinhamento com os objetivos de aprendizagem,
  feedback e adaptação, motivação, design de apresentação, usabilidade da interação, acessibilidade,
  reusabilidade e conformidade com padrões.
- **Escala:** cada dimensão recebe uma nota de **1 a 5**, com descrições de referência para os níveis
  1, 3 e 5.
- **Abordagem:** os autores descrevem o LORI como **heurístico**, com dimensões amplas que sustentam
  uma discussão sobre pontos fortes e fracos, e não critérios exaustivos. O objetivo é equilibrar a
  validade da avaliação com a eficiência do processo.
- **Limite de alcance:** o LORI serve para avaliar o recurso, mas **não basta** para avaliar um
  programa educacional inteiro.

**O que este trabalho aproveita:** os colegas atuam como **revisores** de um recurso de aprendizagem que
viram demonstrado, e não como aprendizes usando a ferramenta. O LORI foi feito exatamente para revisão
por avaliadores. O questionário adapta as dimensões que um revisor consegue julgar vendo a
demonstração, e mantém a escala de 1 a 5 e os comentários abertos.

### 2.4 Naps et al. (2002), visualização e engajamento

> NAPS, T. L. et al. Exploring the role of visualization and engagement in computer science
> education. In: ANNUAL CONFERENCE ON INNOVATION AND TECHNOLOGY IN COMPUTER SCIENCE EDUCATION
> (ITiCSE), Working Group Reports, 2002. **Proceedings** [...]. New York: ACM, 2002. p. 131-152.
> DOI: https://doi.org/10.1145/960568.782998.

**Síntese, restrita ao ponto usado aqui.** Os autores argumentam que a tecnologia de visualização,
por melhor que seja, tem pouco valor educacional se não envolver o aprendiz numa atividade ativa, e
propõem uma taxonomia de engajamento.

**O que este trabalho aproveita:** fundamenta uma ameaça à validade. Os avaliadores **assistiram** à
demonstração, sem usar a ferramenta, e isso é um engajamento passivo. Por isso a avaliação mede
percepção de utilidade, e não efeito na aprendizagem.

---

## 3. Método escolhido e justificativa

Foi escolhida uma **combinação de dois métodos**, como no VAST (seção 2.2): avaliar o software por mais
de um ângulo.

| Método | Responde a | Por que este método | Base |
| --- | --- | --- | --- |
| **Testes funcionais estruturados**: 13 casos documentados com entradas válidas e inválidas, mais as métricas de aprovação e de cobertura de código | QA4 | Verifica, sem depender de opinião, se o compilador produz os tokens, as árvores e os diagnósticos corretos. Uma ferramenta didática que ensina errado é pior que nenhuma | Sugestão do enunciado. A dimensão de **qualidade do conteúdo** do LORI (2.3) exige conteúdo correto |
| **Questionário Likert de revisão por pares**, com 6 itens adaptados do LORI, 4 itens da novidade, 2 itens gerais e 3 perguntas abertas | QA1, QA2 e QA3 | Os colegas assistem e não usam, então atuam como **revisores**, que é o papel para o qual o LORI foi feito. A escala de 1 a 5 com comentários segue o LORI. As perguntas da novidade foram acrescentadas porque o enunciado as exige e porque o LORI não cobre uma novidade específica | 2.3, mais o enunciado |

**Métodos considerados e não usados:**
- **SUS (System Usability Scale):** mede a usabilidade **percebida após o uso**. Os avaliadores não
  usam o sistema, então as respostas não seriam válidas. A dimensão de usabilidade aparece só como
  **percepção do que foi demonstrado** (item L6) e é tratada com cautela na análise.
- **Pré e pós-teste:** é o único dos métodos considerados que mede **aprendizagem**. Exigiria uma sessão
  de uso, exercícios e um intervalo entre os testes, como no VAST (2.2), e isso não cabe no tempo da
  etapa. Fica como trabalho futuro.
- **Think-aloud ou observação de uso:** também exige uso individual. Fica como trabalho futuro, junto
  com o SUS.

### Dimensões do LORI: adaptadas e excluídas

| Dimensão do LORI | Situação | Motivo |
| --- | --- | --- |
| Qualidade do conteúdo | Item L1 | Julgável vendo a demonstração |
| Alinhamento com os objetivos de aprendizagem | Item L2 | Os objetivos são apresentados no início da demonstração |
| Feedback e adaptação | Item L3 (mensagens de erro) | É o feedback que a ferramenta dá ao código do aluno |
| Motivação | Item L4 | Julgável pelo revisor, pensando no público-alvo |
| Design de apresentação | Item L5 | Julgável vendo as telas |
| Usabilidade da interação | Item L6, **como percepção** | Sem uso real; tratado com cautela |
| Acessibilidade | Excluída | Não é verificável numa demonstração projetada |
| Reusabilidade | Excluída | Exige conhecer contextos de uso que os revisores não têm |
| Conformidade com padrões | Excluída | Trata de metadados e padrões de objetos de aprendizagem, fora do escopo |

---

## 4. Instrumento

O formulário completo está em [formulario-google-forms.md](formulario-google-forms.md). Resumo do
mapeamento:

| Item | Conteúdo | Origem | Responde a |
| --- | --- | --- | --- |
| P1, P2 | Já cursou Compiladores? Conhecimento prévio (1 a 5) | Caracterização da amostra | Análise por subgrupo |
| L1 a L6 | Qualidade, alinhamento, feedback, motivação, apresentação e usabilidade percebida | LORI (2.3) | QA3 |
| **N1, N2** | Construção passo a passo do scanner e do parser | **Novidade 1** | **QA1** |
| **N3, N4** | Regra da gramática nos nós e nos erros | **Novidade 2** | **QA2** |
| N5 | Recurso que mais ajudou (escolha única) | Novidade, comparativa | QA1 e QA2 |
| G1, G2 | Útil para iniciantes; recomendaria | Geral | QA3 |
| A1 a A3 | O que mais ajudou; o que melhorar; o que ficou confuso ou incorreto | LORI: comentários (2.3) | Todas (qualitativo) |

A escala vai de 1 a 5: 1 = discordo totalmente, 2 = discordo, 3 = neutro, 4 = concordo,
5 = concordo totalmente. Itens de escala são obrigatórios, e os abertos, opcionais.

---

## 5. Procedimento

1. **Participantes:** os colegas da turma presentes na apresentação. É uma amostra de **conveniência**,
   sem sorteio. O apresentador é o autor do software, e isso é declarado aos participantes.
2. **Demonstração padronizada:** segue o roteiro fixo
   ([roteiro-demonstracao.md](roteiro-demonstracao.md)), com os mesmos exemplos e a mesma ordem:
   léxico, sintático com passo a passo e regras, e erros. Dura cerca de 12 minutos. O roteiro **inclui casos de erro**, para não mostrar só
   os casos que funcionam bem.
3. **Aplicação:**
   - logo após a demonstração, o link ou QR code do Google Forms é projetado;
   - os participantes têm cerca de 5 minutos para responder;
   - o apresentador não comenta as perguntas enquanto respondem;
   - o formulário é encerrado (Forms → "Não aceitar respostas") no fim da aula.
4. **Testes funcionais:** são executados pelo autor no mesmo ambiente Docker da demonstração. O comando
   e os resultados estão em [testes-funcionais.md](testes-funcionais.md).

### Privacidade e ética

- **Consentimento:** a primeira pergunta do formulário apresenta o objetivo, a participação
  voluntária, o anonimato e o uso dos dados (artigo da disciplina). Quem não concorda encerra o
  formulário ali mesmo.
- **Anonimato:** o formulário **não coleta e-mail** nem nome e não exige login. O perfil se limita a
  duas perguntas genéricas (P1 e P2), sem dados pessoais.
- **Respostas abertas:** antes de serem citadas, são revisadas para remover qualquer informação que
  identifique alguém.
- **Divulgação:** só resultados **agregados** são publicados. A planilha de respostas fica no Drive do
  autor, sem compartilhamento público.

---

## 6. Plano de análise (definido antes da coleta)

### 6.1 Métricas

- **Itens de escala:**
  - n (respostas);
  - **mediana** (medida principal, já que a escala é ordinal);
  - média e desvio-padrão (complementares, porque o enunciado pede média e mediana);
  - moda;
  - **% de concordância** (notas 4 e 5) e **% de discordância** (notas 1 e 2);
  - distribuição de 1 a 5.
- **Dimensões e perguntas de avaliação:** a mediana dos itens de cada grupo (L1–L6; N1–N2; N3–N4;
  G1–G2).
- **N5:** frequência de cada opção.
- **Subgrupos:** comparação descritiva entre quem já cursou e quem não cursou Compiladores (P1), só
  se cada subgrupo tiver pelo menos 3 respostas.
- **Abertas:** categorização simples por tema (por exemplo: passo a passo, regras, erros, interface,
  sugestões de recurso), com a contagem de cada tema e citações curtas anonimizadas.
- **Testes funcionais:**
  - taxa de aprovação (aprovados/total), por categoria;
  - cobertura de comandos e de desvios do backend (`coverage.py`);
  - número de testes automatizados aprovados.

### 6.2 Critério para "a novidade foi percebida como útil"

Este critério foi fixado antes da coleta. Ele vale **para esta amostra** e não autoriza generalização:

- **QA1** é considerada atendida se N1 **e** N2 tiverem **mediana ≥ 4** e **concordância ≥ 70%**.
- **QA2** é considerada atendida se N3 **e** N4 tiverem **mediana ≥ 4** e **concordância ≥ 70%**.
- **QA3** é considerada atendida se a mediana de L1–L6 e de G1–G2 for **≥ 4**.
- Se algum item ficar abaixo, o resultado é relatado como **"não atendido"** ou **"parcialmente
  atendido"**, sem ajuste posterior do critério.

### 6.3 Como os resultados serão escritos

Cada afirmação dos resultados entra numa de três categorias, sem misturá-las:

| Categoria | O que é | Exemplo |
| --- | --- | --- |
| **Fato observado** | Algo registrado diretamente: números do sistema, contagens, o que aconteceu na sessão | "13 de 13 casos funcionais passaram." "18 pessoas responderam." "Um participante pediu para ver de novo o passo a passo." |
| **Percepção relatada** | O que os participantes disseram nas escalas ou nos comentários | "A mediana de N1 foi 5; 83% concordaram que o passo a passo ajudou." |
| **Interpretação fundamentada** | Uma conclusão do autor, sempre ligada a um fato ou percepção **e** a uma limitação ou à literatura | "Nesta amostra, o passo a passo foi percebido como útil (critério 6.2 atendido). Como os participantes só assistiram, isso indica percepção de utilidade, e não ganho de aprendizagem (Naps et al., 2002)." |

---

## 7. Ameaças à validade (previstas)

| Tipo | Ameaça | Mitigação | O que permanece |
| --- | --- | --- | --- |
| **Interna** | Viés de cortesia: colegas avaliando um colega tendem a dar notas altas | Anonimato, nenhum comentário do apresentador durante as respostas e uma pergunta aberta sobre o que melhorar | O viés não é eliminado, e as notas podem estar infladas |
| **Interna** | O próprio autor conduz a demonstração e escolhe os exemplos | Roteiro fixo e documentado, com exemplos de erro, e não só os casos bem-sucedidos | Ainda é uma apresentação favorável |
| **De construto** | Percepção de utilidade não é aprendizagem. Assistir é engajamento passivo (Naps et al., 2002) | Os resultados falam em "percebido como útil", e não em "melhora a aprendizagem" | Não há medida de aprendizagem; o pré/pós-teste fica como trabalho futuro |
| **De construto** | A usabilidade é julgada sem uso | O item L6 é rotulado como percepção, e o SUS não é usado | A usabilidade real não foi medida |
| **Externa** | Amostra pequena, de conveniência, de uma só turma. Os participantes não são o público-alvo final (iniciantes e ensino médio) e já conhecem o assunto | A amostra é caracterizada (P1, P2), e os resultados ficam restritos a ela | Não é possível generalizar para estudantes iniciantes |
| **De conclusão** | O n pequeno não permite estatística inferencial | Só estatística descritiva, sem testes de hipótese | As diferenças entre subgrupos são só indicativas |
| **Testes funcionais** | Os casos foram escritos pelo próprio autor | Comparação automática com o `tokenize` e o `ast` do Python real (testes diferenciais) e testes de mutação nas etapas anteriores | Construções fora dos casos podem ter defeitos não detectados |

A seção de resultados vai confirmar quais dessas ameaças se concretizaram.

---

## 8. Publicação no EduComp (lembrete importante)

O professor recomenda usar artigos do evento-alvo como modelo. Checklist:

- [ ] Baixar 2 ou 3 artigos **recentes** do EduComp da seção **"Recursos e Ambientes Educacionais"**
      (na SBC OpenLib, https://sol.sbc.org.br/index.php/educomp), além do Graciano Junior et al.
      (2022) já anexado. Usá-los como modelo de **estrutura** e principalmente da **seção de
      avaliação**: como relatam a amostra, as métricas e as limitações.
- [ ] Conferir na **chamada de trabalhos** do EduComp o template exigido, o limite de páginas e o
      prazo de submissão.
- [ ] Posicionar a contribuição frente ao Graciano Junior et al. (2022): mesma proposta de passo a
      passo, mas acrescentando a **regra da gramática visível**, a **AST ao lado da árvore de
      derivação** e um **protocolo de avaliação documentado, com resultados publicados**.
- [ ] Anexar ao trabalho os PDFs da pasta `artigos-avaliacao/` (fora do repositório). O PDF de Naps et
      al. (2002) precisa ser obtido pela ACM Digital Library (DOI acima).
