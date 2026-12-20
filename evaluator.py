"""Evaluate arithmetic expression ASTs."""

from parser import Binary, Number, Unary


def evaluate(node):
    if isinstance(node, Number):
        return node.value
    if isinstance(node, Unary):
        value = evaluate(node.operand)
        return -value if node.operator == "-" else value
    if isinstance(node, Binary):
        left, right = evaluate(node.left), evaluate(node.right)
        if node.operator in ("/", "%") and right == 0:
            raise ValueError(f"Division by zero for operator '{node.operator}'")
        return {"+": lambda: left + right, "-": lambda: left - right,
                "*": lambda: left * right, "/": lambda: left / right,
                "%": lambda: left % right, "**": lambda: left ** right}[node.operator]()
    raise TypeError(f"Unknown AST node: {type(node).__name__}")
