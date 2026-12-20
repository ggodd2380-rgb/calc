# calc

An arithmetic expression evaluator in Python: lexer, recursive-descent parser, AST evaluator, CLI.

## Usage

```bash
python3 cli.py "2 + 3 * 4"        # 14
echo "2**3**2" | python3 cli.py   # 512
```

Errors print to stderr and exit 1.

## Operators

`+` `-` `*` `/` `%` `**`, parentheses, unary minus.

Precedence, loosest to tightest: `+ -` → `* / %` → unary `-` → `**` (right-associative).

So `2**3**2` is 512, and `-2**2` is -4.

## Layout

| File | Purpose |
|---|---|
| `lexer.py` | tokenizer |
| `parser.py` | recursive-descent parser producing an AST |
| `evaluator.py` | AST walker |
| `cli.py` | argv / stdin entry point |
| `tests/` | pytest suite (25 tests) |

## Tests

```bash
python3 -m pytest -q
```
