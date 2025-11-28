from strands.tools import tool
import math
import operator
import re

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
}


@tool
def calculate(expression: str) -> str:
    try:
        expr = re.sub(r"[^\d\s+\-*/().]", "", expression)

        if "raiz quadrada" in expression.lower():
            num = re.search(r"(\d+)", expression)
            if num:
                return str(math.sqrt(float(num.group(1))))

        result = eval(expr)
        return f"{result:.2f}" if isinstance(result, float) else str(result)
    except Exception:
        return "Erro no cálculo."
