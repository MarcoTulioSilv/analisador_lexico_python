# Testes funcionais estruturados

Responde à pergunta **QA4** do [protocolo de avaliação](protocolo-de-avaliacao.md): o software se
comporta como especificado com entradas válidas e inválidas?

São 13 casos documentados (T01 a T13), executados contra a **API real**, ou seja, a mesma usada pela
interface (`POST /api/analisar`, passando pelo Nginx). Cada caso também está coberto pelos testes
automatizados do projeto e corresponde aos casos planejados em [../casos-de-teste.md](../casos-de-teste.md).

## Como executar

```bash
docker compose up --build -d
docker compose --profile testes run --rm testes python testes_funcionais.py
```

O script é o [testes/testes_funcionais.py](../../testes/testes_funcionais.py). Ele imprime o resultado de
cada caso e grava a saída observada em
[docs/evidencias/testes-funcionais.json](../evidencias/testes-funcionais.json). Termina com código 0
só se todos os casos passarem.

## Casos

| ID | Categoria | Entrada | Resultado esperado | Caso planejado | Teste automatizado correspondente |
| --- | --- | --- | --- | --- | --- |
| T01 | Válido | `idade = 17` | HTTP 200, `sucesso: true`, tokens `idade`, `=`, `17` e AST `ATRIBUICAO(idade, 17)` | CT-01 | `test_parser.py::test_atribuicao_simples` |
| T02 | Válido | `idade = 17` / `idade_texto = "17"` | `17` vira `LITERAL_INTEIRO` e `"17"` vira `LITERAL_STRING` | CT-02 | `test_scanner.py::test_17_e_diferente_de_string_17` |
| T03 | Válido | `resultado = 10 + 5 * 2` / `subtracao = 20 - 5 - 3` / `com_parenteses = (10 + 5) * 2` | A multiplicação abaixo da adição; `(20 - 5) - 3`; a adição abaixo com os parênteses | CT-04 | `test_parser.py::test_precedencia_e_associatividade`, `test_parser_vs_python.py` |
| T04 | Válido | `pode_votar = idade >= 16 and not (idade > 70)` / `print("Vota?", pode_votar)` | `E_LOGICO(COMPARACAO, NAO_LOGICO(COMPARACAO))` e a chamada com 2 argumentos | CT-05, CT-06 | `test_parser.py::test_combinacao_de_construcoes` |
| T05 | Erro léxico | `email = ana@escola` | Um erro léxico em `@`, linha 1, coluna 12, "caractere não reconhecido" | CT-09 | `test_scanner.py::test_caractere_nao_reconhecido` |
| T06 | Erro léxico | `nome = "Ana` | Um erro léxico "string não fechada", lexema `"Ana` | CT-10 | `test_scanner.py::test_string_nao_fechada` |
| T07 | Erro léxico | `preco = 10.5.2` / `email = ana@escola` / `total = 12abc` | 3 erros léxicos acumulados, um por linha | CT-11, CT-13 | `test_scanner.py::test_continua_depois_dos_erros_e_acumula_todos` |
| T08 | Erro sintático | `x = 5 +` | Um erro sintático na linha 1, coluna 8, com regra `atomo = ...`; AST nula | CT-14 | `test_parser.py::test_expressao_incompleta_no_fim_da_linha` |
| T09 | Erro sintático | `x = 5 +` / `y = * 2` / `z = (1 + 2))` / `17 = idade` | 4 erros sintáticos, um por linha (recuperação), cada um com regra e esperado | CT-15 | `test_parser.py::test_acumula_um_erro_por_comando` |
| T10 | Léxico + sintático | `x = 1 @ 2` / `y = 2 + 3` | Erro léxico em `@`, **nenhum** erro sintático inventado, linha 1 em `linhas_ignoradas` e AST com a linha 2 | CT-27 | `test_parser.py::test_comando_com_erro_lexico_e_pulado_e_o_resto_analisado` |
| T11 | Borda | espaços, tabs e quebras de linha | HTTP 400 com "Informe um código-fonte antes de solicitar a análise." | CT-22 | `test_api.py::test_analisar_vazio_ou_so_espacos` |
| T12 | Borda | `x = ` + 4.000 `(` + `1` + 4.000 `)` | HTTP 200 com um erro sintático explicado ("aninhada ou longa demais"), e não erro 500 | — | `test_api.py::test_aninhamento_extremo_nao_gera_erro_500` |
| T13 | Consistência entre etapas | `r = (10 + 5) * 2` / `ok = 0 <= r < 100 and not False` / `print("r:", r, ok)` | As folhas da árvore de derivação são exatamente os tokens; as posições das folhas da AST estão entre as dos tokens | — | `test_parser.py::test_folhas_da_derivacao_sao_os_tokens`, `test_arvore.py::test_folhas_da_derivacao_sao_os_tokens_da_tabela` |

## Resultados (execução de 30/11/2026)

### Casos funcionais

| ID | Resultado | Saída observada (resumo) |
| --- | --- | --- |
| T01 | Passou | HTTP 200; tokens `['idade', '=', '17']`; AST `ATRIBUICAO(idade, 17)` |
| T02 | Passou | `17` → `LITERAL_INTEIRO`; `"17"` → `LITERAL_STRING` |
| T03 | Passou | `ADICAO(10, MULTIPLICACAO(5, 2))`; `SUBTRACAO(SUBTRACAO(20, 5), 3)`; `MULTIPLICACAO(ADICAO(10, 5), 2)` |
| T04 | Passou | `E_LOGICO(COMPARACAO(idade, 16), NAO_LOGICO(COMPARACAO(idade, 70)))`; `CHAMADA_FUNCAO(print, "Vota?", pode_votar)` |
| T05 | Passou | Erro léxico `('@', linha 1, coluna 12)` |
| T06 | Passou | Erro léxico `'"Ana'`, coluna 8 |
| T07 | Passou | 3 erros léxicos: `10.5.2` (linha 1), `@` (linha 2), `12abc` (linha 3) |
| T08 | Passou | Erro sintático na linha 1, coluna 8, encontrado "o fim do código"; AST nula |
| T09 | Passou | 4 erros sintáticos nas linhas 1, 2, 3 e 4 |
| T10 | Passou | Léxico: `@`; sintáticos: 0; `linhas_ignoradas: [1]`; AST `ATRIBUICAO(y, ADICAO(2, 3))` |
| T11 | Passou | HTTP 400 com a mensagem esperada |
| T12 | Passou | HTTP 200; erro sintático "a expressão está aninhada ou longa demais..." |
| T13 | Passou | 30 tokens; folhas da derivação iguais aos tokens; posições da AST contidas nas dos tokens |

| Categoria | Aprovados | Total | Taxa |
| --- | --- | --- | --- |
| Válido | 4 | 4 | 100% |
| Erro léxico | 3 | 3 | 100% |
| Erro sintático | 2 | 2 | 100% |
| Léxico + sintático | 1 | 1 | 100% |
| Borda | 2 | 2 | 100% |
| Consistência entre etapas | 1 | 1 | 100% |
| **Total** | **13** | **13** | **100%** |

### Testes automatizados (regressão)

| Conjunto | Comando | Aprovados | Reprovados |
| --- | --- | --- | --- |
| Backend: scanner, parser, diferenciais contra o Python, validação e API | `docker compose run --rm backend pytest` | 417 | 0 |
| Navegador: implantação, interface, análise léxica e sintática, ponta a ponta | `docker compose --profile testes run --rm testes` | 117 | 0 |
| **Total** | | **534** | **0** |

### Cobertura de código do backend

Medida com o `coverage.py` 7.6.10, com cobertura de comandos **e de desvios** (`--branch`). Os
próprios testes ficam fora da conta. O `coverage` é instalado só dentro do container descartável da
medição, sem virar dependência do projeto:

```bash
docker compose run --rm --no-deps backend sh -c "pip install -q coverage==7.6.10 && coverage run --branch --source=. --omit='tests/*' -m pytest -q && coverage report -m"
```

| Módulo | Comandos | Não executados | Desvios | Desvios parciais | Cobertura |
| --- | --- | --- | --- | --- | --- |
| `scanner.py` | 131 | 0 | 60 | 0 | 100% |
| `parser.py` | 313 | 2 | 96 | 2 | 99% |
| `validacao.py` | 16 | 0 | 8 | 0 | 100% |
| `app.py` | 26 | 1 | 6 | 1 | 94% |
| **Total** | **486** | **3** | **170** | **3** | **99%** |

Linhas não cobertas e por quê:
- **`app.py:53`:** `app.run(...)`, que só executa quando o arquivo é rodado diretamente. Nos testes e no
  Docker, o Flask é iniciado de outro jeito.
- **`parser.py:168`:** é o limite de altura da árvore de derivação, uma proteção defensiva. Ele nunca é
  atingido porque os limites de aninhamento e de altura da AST disparam antes.
- **`parser.py:507`:** é a mensagem de "fim do código sem parêntese aberto". O scanner sempre emite
  `NOVA_LINHA` no fim do código quando não há parêntese aberto, então o parser nunca vê o fim dos
  tokens nessa situação. É um caminho defensivo.

**Achado da medição:** na primeira medição, a linha `parser.py:539` também aparecia como não coberta.
Ela é a mensagem genérica de "era esperado um valor", alcançável com uma entrada como `x = ,`. O
caminho funcionava, mas nenhum teste o exercitava. Foi criado o teste
`test_parser.py::test_virgula_no_lugar_de_um_valor`, e a cobertura do `parser.py` subiu.

O frontend (JavaScript) não tem medição de cobertura de código. Ele é verificado pelos 117 testes de
navegador, que exercitam as funcionalidades da interface.

## Limitações dos testes funcionais

- Os casos foram escritos pelo próprio autor. Para reduzir esse viés, os testes diferenciais da Etapa 3
  e da Etapa 4 comparam o scanner e o parser com o `tokenize` e o `ast` do Python real, e os testes
  de mutação das etapas anteriores confirmaram que a suíte detecta defeitos injetados de propósito.
- Uma cobertura de 99% mostra que quase todo o código foi **executado** pelos testes, e não que todas
  as combinações de entrada estão corretas.
- Os testes verificam o comportamento técnico (QA4). Eles **não** dizem nada sobre o valor didático
  da ferramenta, que é o que o questionário investiga (QA1 a QA3).
