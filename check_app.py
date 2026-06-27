import ast, pathlib
path = pathlib.Path(r'd:\OPTION\app.py')
source = path.read_text(encoding='utf-8')
try:
    ast.parse(source, filename=str(path))
    print('AST OK')
except SyntaxError as e:
    print('SyntaxError at', e.lineno, e.offset, e.msg)
    lines = source.splitlines()
    start = max(1, e.lineno-3)
    end = min(len(lines), e.lineno+3)
    for i in range(start, end+1):
        print(f'{i}: {lines[i-1]}')
