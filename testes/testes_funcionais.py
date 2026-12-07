"""Testes funcionais estruturados (Etapa 5): casos T01 a T13 contra a API real.

Cada caso envia uma entrada a POST /api/analisar através do Nginx (o mesmo caminho
do navegador), confere o resultado esperado e guarda a saída observada.

Uso (com o sistema no ar):
    docker compose --profile testes run --rm testes python testes_funcionais.py

Saída: tabela no terminal e o arquivo docs/evidencias/testes-funcionais.json.
Código de saída 0 só se todos os casos passarem.
"""
import json
import os
import urllib.error
import urllib.request

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")
PASTA_EVIDENCIAS = os.environ.get("PASTA_EVIDENCIAS", "evidencias")


def analisar(codigo):
    """Devolve (status HTTP, corpo JSON)."""
    requisicao = urllib.request.Request(
        f"{BASE_URL}/api/analisar",
        data=json.dumps({"codigo": codigo}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(requisicao, timeout=30) as resposta:
            return resposta.status, json.loads(resposta.read())
    except urllib.error.HTTPError as erro:
        return erro.code, json.loads(erro.read())


def compacta(no):
    """AST em texto curto, ex.: ATRIBUICAO(x, ADICAO(1, 2))."""
    if no["tipo"] == "IDENTIFICADOR":
        return no["atributos"]["nome"]
    if no["tipo"].startswith("LITERAL"):
        return no["atributos"]["valor"]
    return f"{no['tipo']}({', '.join(compacta(f) for f in no['filhos'])})"


def folhas_derivacao(no):
    if no["tipo"] == "TERMINAL":
        return [(no["lexema"], no["linha"], no["coluna"])]
    return [f for filho in no["filhos"] for f in folhas_derivacao(filho)]


def lexemas(dados):
    return [t["lexema"] for t in dados["tokens"] if t["tipo"] != "NOVA_LINHA"]


# Cada caso: (id, categoria, descrição, entrada, função que confere -> (passou, observado))
def t01(status, d):
    obs = f"HTTP {status}; tokens={lexemas(d)}; AST={[compacta(c) for c in d['ast']['filhos']]}"
    return status == 200 and d["sucesso"] and lexemas(d) == ["idade", "=", "17"] \
        and compacta(d["ast"]["filhos"][0]) == "ATRIBUICAO(idade, 17)", obs


def t02(status, d):
    tipos = {t["lexema"]: t["tipo"] for t in d["tokens"]}
    obs = f"17 -> {tipos.get('17')}; \"17\" -> {tipos.get(chr(34) + '17' + chr(34))}"
    return d["sucesso"] and tipos.get("17") == "LITERAL_INTEIRO" \
        and tipos.get('"17"') == "LITERAL_STRING", obs


def t03(status, d):
    arvores = [compacta(c) for c in d["ast"]["filhos"]]
    obs = f"AST={arvores}"
    return d["sucesso"] and arvores == [
        "ATRIBUICAO(resultado, ADICAO(10, MULTIPLICACAO(5, 2)))",
        "ATRIBUICAO(subtracao, SUBTRACAO(SUBTRACAO(20, 5), 3))",
        "ATRIBUICAO(com_parenteses, MULTIPLICACAO(ADICAO(10, 5), 2))",
    ], obs


def t04(status, d):
    arvores = [compacta(c) for c in d["ast"]["filhos"]]
    obs = f"AST={arvores}"
    return d["sucesso"] and arvores[1] == \
        "ATRIBUICAO(pode_votar, E_LOGICO(COMPARACAO(idade, 16), NAO_LOGICO(COMPARACAO(idade, 70))))" \
        and arvores[2] == 'CHAMADA_FUNCAO(print, "Vota?", pode_votar)', obs


def t05(status, d):
    e = d["erros"]
    obs = f"erros léxicos={[(x['lexema'], x['linha'], x['coluna']) for x in e]}"
    return not d["sucesso"] and [(x["lexema"], x["linha"], x["coluna"]) for x in e] == [("@", 1, 12)] \
        and "caractere não reconhecido" in e[0]["mensagem"], obs


def t06(status, d):
    e = d["erros"]
    obs = f"erros léxicos={[(x['lexema'], x['coluna']) for x in e]}"
    return not d["sucesso"] and len(e) == 1 and e[0]["lexema"] == '"Ana' \
        and "string não fechada" in e[0]["mensagem"], obs


def t07(status, d):
    e = d["erros"]
    obs = f"{len(e)} erros léxicos: {[(x['lexema'], x['linha']) for x in e]}"
    return [(x["lexema"], x["linha"]) for x in e] == [("10.5.2", 1), ("@", 2), ("12abc", 3)], obs


def t08(status, d):
    e = d["erros_sintaticos"]
    obs = f"erros sintáticos={[(x['linha'], x['coluna'], x['encontrado']) for x in e]}; ast={d['ast']}"
    return not d["sucesso"] and d["erros"] == [] and d["ast"] is None and len(e) == 1 \
        and (e[0]["linha"], e[0]["coluna"]) == (1, 8) and e[0]["regra"].startswith("atomo ="), obs


def t09(status, d):
    e = d["erros_sintaticos"]
    obs = f"{len(e)} erros sintáticos nas linhas {[x['linha'] for x in e]}"
    return [x["linha"] for x in e] == [1, 2, 3, 4] and all(x["regra"] and x["esperado"] is not None for x in e), obs


def t10(status, d):
    obs = (f"léxicos={[x['lexema'] for x in d['erros']]}; sintáticos={len(d['erros_sintaticos'])}; "
           f"linhas_ignoradas={d['linhas_ignoradas']}; AST={[compacta(c) for c in d['ast']['filhos']]}")
    return [x["lexema"] for x in d["erros"]] == ["@"] and d["erros_sintaticos"] == [] \
        and d["linhas_ignoradas"] == [1] \
        and [compacta(c) for c in d["ast"]["filhos"]] == ["ATRIBUICAO(y, ADICAO(2, 3))"], obs


def t11(status, d):
    obs = f"HTTP {status}; {d}"
    return status == 400 and d == {"recebido": False,
                                   "erro": "Informe um código-fonte antes de solicitar a análise."}, obs


def t12(status, d):
    obs = f"HTTP {status}; erro sintático: {d['erros_sintaticos'][0]['mensagem'][:70]}..."
    return status == 200 and len(d["erros_sintaticos"]) == 1 \
        and "aninhada ou longa demais" in d["erros_sintaticos"][0]["mensagem"], obs


def t13(status, d):
    tokens = [(t["lexema"], t["linha"], t["coluna"]) for t in d["tokens"]]
    folhas = folhas_derivacao(d["derivacao"])
    posicoes_tokens = {(t["linha"], t["coluna"]) for t in d["tokens"]}
    folhas_ast, pilha = [], [d["ast"]]
    while pilha:
        no = pilha.pop()
        if not no["filhos"] and no["tipo"] != "PROGRAMA":
            folhas_ast.append((no["linha"], no["coluna"]))
        pilha.extend(no["filhos"])
    ok = folhas == tokens and set(folhas_ast) <= posicoes_tokens
    obs = (f"{len(tokens)} tokens; folhas da derivação iguais aos tokens: {folhas == tokens}; "
           f"posições das folhas da AST contidas nas dos tokens: {set(folhas_ast) <= posicoes_tokens}")
    return ok, obs


CASOS = [
    ("T01", "Válido", "Atribuição simples", "idade = 17", t01),
    ("T02", "Válido", "17 e \"17\" viram tokens de tipos diferentes", 'idade = 17\nidade_texto = "17"', t02),
    ("T03", "Válido", "Precedência e associatividade na AST",
     "resultado = 10 + 5 * 2\nsubtracao = 20 - 5 - 3\ncom_parenteses = (10 + 5) * 2", t03),
    ("T04", "Válido", "Lógica, comparação e chamada de função",
     'idade = 17\npode_votar = idade >= 16 and not (idade > 70)\nprint("Vota?", pode_votar)', t04),
    ("T05", "Erro léxico", "Caractere não reconhecido com linha e coluna", "email = ana@escola", t05),
    ("T06", "Erro léxico", "String não fechada", 'nome = "Ana', t06),
    ("T07", "Erro léxico", "Vários erros léxicos acumulados",
     "preco = 10.5.2\nemail = ana@escola\ntotal = 12abc", t07),
    ("T08", "Erro sintático", "Expressão incompleta: encontrado, esperado e regra", "x = 5 +", t08),
    ("T09", "Erro sintático", "Recuperação: um erro por comando",
     "x = 5 +\ny = * 2\nz = (1 + 2))\n17 = idade", t09),
    ("T10", "Erro léxico + sintático", "Linha com erro léxico é pulada pelo parser",
     "x = 1 @ 2\ny = 2 + 3", t10),
    ("T11", "Borda", "Entrada vazia (só espaços)", "   \n\t ", t11),
    ("T12", "Borda", "Aninhamento extremo vira erro explicado, não falha",
     "x = " + "(" * 4000 + "1" + ")" * 4000, t12),
    ("T13", "Consistência entre etapas", "Derivação e AST coerentes com os tokens",
     'r = (10 + 5) * 2\nok = 0 <= r < 100 and not False\nprint("r:", r, ok)', t13),
]


def main():
    resultados = []
    for codigo_caso, categoria, descricao, entrada, conferir in CASOS:
        status, dados = analisar(entrada)
        try:
            passou, observado = conferir(status, dados)
        except Exception as erro:  # resposta fora do formato esperado também é falha
            passou, observado = False, f"resposta inesperada ({type(erro).__name__}): {str(dados)[:120]}"
        resultados.append({
            "id": codigo_caso, "categoria": categoria, "descricao": descricao,
            "entrada": entrada if len(entrada) < 200 else entrada[:60] + f"... ({len(entrada)} caracteres)",
            "http": status, "passou": bool(passou), "observado": observado,
        })
        print(f"{codigo_caso} [{'PASSOU' if passou else 'FALHOU'}] {categoria}: {descricao}\n      {observado}")

    aprovados = sum(r["passou"] for r in resultados)
    print(f"\n{aprovados}/{len(resultados)} casos aprovados")
    os.makedirs(PASTA_EVIDENCIAS, exist_ok=True)
    with open(os.path.join(PASTA_EVIDENCIAS, "testes-funcionais.json"), "w", encoding="utf-8") as arq:
        json.dump({"aprovados": aprovados, "total": len(resultados), "casos": resultados},
                  arq, ensure_ascii=False, indent=2)
    raise SystemExit(0 if aprovados == len(resultados) else 1)


if __name__ == "__main__":
    main()
