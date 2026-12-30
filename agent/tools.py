import ast
import operator
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}

ATOM = {"atom": "http://www.w3.org/2005/Atom"}  # identifica as etiquetas do XML


# ---------- ferramenta 1: conta exata ----------
def calculator(expression: str) -> str:
    def solve(node):  # resolve uma peça da árvore
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value                                   # um número
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](solve(node.left), solve(node.right))  # 2 + 3
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](solve(node.operand))  # -5
        raise ValueError("expressão não suportada")             # recusa o resto

    return str(solve(ast.parse(expression, mode="eval").body))  # não executa o texto


# ---------- ferramenta 2: artigos científicos ----------
def search_arxiv(query: str) -> str:
    params = urllib.parse.urlencode({"search_query": f"all:{query}", "max_results": 3})
    url = f"https://export.arxiv.org/api/query?{params}"

    with urllib.request.urlopen(url, timeout=20) as response:  # faz o pedido
        xml = response.read()

    articles = []
    for entry in ET.fromstring(xml).findall("atom:entry", ATOM):  # um por artigo
        title = " ".join(entry.findtext("atom:title", "", ATOM).split())      # limpa espaços
        summary = " ".join(entry.findtext("atom:summary", "", ATOM).split())
        link = entry.findtext("atom:id", "", ATOM)
        articles.append(f"Título: {title}\nLink: {link}\nResumo: {summary[:600]}")

    return "\n\n".join(articles) or "Nenhum artigo encontrado."


# ---------- o que o Claude lê para escolher ----------
TOOLS = [
    {
        "name": "calculator",
        "description": "Faz contas com + - * / e parênteses.",
        "input_schema": {
            "type": "object",
            "properties": {"expression": {"type": "string", "description": "Ex.: (2 + 3) * 4"}},
            "required": ["expression"],
        },
    },
    {
        "name": "search_arxiv",
        "description": "Busca artigos científicos no arXiv.",
        "input_schema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Termos em inglês"}},
            "required": ["query"],
        },
    },
]

FUNCTIONS = {"calculator": calculator, "search_arxiv": search_arxiv}  # nome -> função


# ---------- executa o que o Claude pediu ----------
def run_tool(name: str, args: dict) -> tuple[str, bool]:
    try:
        return FUNCTIONS[name](**args), False  # (resultado, sem erro)
    except Exception as error:
        return f"Erro: {error}", True          # o erro volta para o modelo