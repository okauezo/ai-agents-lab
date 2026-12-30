import ast
import operator
import urllib.parse
import urllib.request
import xml.entree.ElementTree as ET


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}