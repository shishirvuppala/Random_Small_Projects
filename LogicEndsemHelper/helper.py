import re

def parse(formula: str):
    tokens = re.findall(r'->|IF|[()&|\-GFUXTBpq]', formula)
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def eat(expected=None):
        nonlocal pos
        tok = peek()
        if expected and tok != expected:
            raise SyntaxError(f"Expected '{expected}', got '{tok}'")
        pos += 1
        return tok

    def p_imp():
        node = p_or()
        return ('->', node, p_imp()) if peek() == '->' and eat() else node

    def p_or():
        node = p_and()
        while peek() == '|':
            eat(); node = ('|', node, p_and())
        return node

    def p_and():
        node = p_until()
        while peek() == '&':
            eat(); node = ('&', node, p_until())
        return node

    def p_until():
        node = p_unary()
        return ('U', node, p_until()) if peek() == 'U' and eat() else node

    def p_unary():
        if peek() in ('-', 'G', 'F', 'X', 'IF'):
            return (eat(), p_unary())
        return p_atom()

    def p_atom():
        tok = eat()
        if tok == '(':
            node = p_imp(); eat(')'); return node
        if tok in ('p', 'q', 'T', 'B'):
            return (tok,)
        raise SyntaxError(f"Unexpected token: {tok}")

    tree = p_imp()
    if peek() is not None:
        raise SyntaxError(f"Extra token: {peek()}")
    return tree


def evaluate(node, trace, i=0):
    op = node[0]
    n = len(trace)

    if op == 'T': return True
    if op == 'B': return False
    if op == 'p': return bool(trace[i] & 1)
    if op == 'q': return bool(trace[i] & 2)
    if op == '-': return not evaluate(node[1], trace, i)
    if op == '&': return evaluate(node[1], trace, i) and evaluate(node[2], trace, i)
    if op == '|': return evaluate(node[1], trace, i) or evaluate(node[2], trace, i)
    if op == '->': return (not evaluate(node[1], trace, i)) or evaluate(node[2], trace, i)
    if op == 'X':
        return (i + 1 < n) and evaluate(node[1], trace, i + 1)
    if op == 'G':
        return all(evaluate(node[1], trace, j) for j in range(i, n))
    if op == 'F':
        return any(evaluate(node[1], trace, j) for j in range(i, n))
    if op == 'U':
        for j in range(i, n):
            if evaluate(node[2], trace, j): return True
            if not evaluate(node[1], trace, j): return False
        return False
    if op == 'IF':
        for j in range(i, n):
            if evaluate(node[1], trace, j):
                return (j + 1 < n) and (not evaluate(node[1], trace, j + 1))
        return False



def format_trace(trace):
    decoded = []
    for t, mask in enumerate(trace):
        props = [v for bit, v in enumerate(('p', 'q')) if mask & (1 << bit)]
        decoded.append(f"t{t}:{mask}{{{','.join(props)}}}")
    return " -> ".join(decoded)


def check_file(tree, filepath: str, stop_on_first=True):
    passed, failed = 0, 0
    try:
        with open(filepath) as f:
            for line_no, raw in enumerate(f, 1):
                line = raw.split('#', 1)[0].strip()
                if not line:
                    continue

                parts = line.replace(':', ' ').split()
                expected = parts[-1].upper() in ('T', 'TRUE', '1')
                trace = [int(x) for x in parts[:-1]]

                actual = evaluate(tree, trace, 0)
                if actual == expected:
                    passed += 1
                else:
                    failed += 1
                    print(f"  [BREAK] {filepath} (line {line_no})")
                    print(f"    Raw trace: {' '.join(map(str, trace))}")
                    print(f"    Decoded:   {format_trace(trace)}")
                    print(f"    Expected:  {expected} | Got: {actual}")
                    if stop_on_first:
                        return
    except FileNotFoundError:
        print(f"  [SKIP] {filepath} not found.")
        return

    if failed == 0:
        print(f"  [PASS] {filepath} ({passed} traces)")


def eval_file(tree, filepath: str, out_path: str = 'avaled.txt'):
    try:
        with open(filepath) as f, open(out_path, 'w') as out:
            count = 0
            for line_no, raw in enumerate(f, 1):
                line = raw.split('#', 1)[0].strip()
                if not line:
                    continue

                trace = [int(x) for x in line.split()]
                label = 'T' if evaluate(tree, trace, 0) else 'F'
                formatted = f"{' '.join(map(str, trace))} : {label}"

                out.write(formatted + '\n')
                print(f"  Line {line_no}: {formatted}")
                count += 1
        print(f"  [DONE] Wrote {count} evaluated traces to {out_path}")
    except FileNotFoundError:
        print(f"  [SKIP] {filepath} not found.")


if __name__ == '__main__':
    print("Select mode:")
    print("  0 -> Check against a.txt")
    print("  1 -> Check against b.txt")
    print("  2 -> Evaluate all traces in test.txt")

    mode = None
    while mode not in ('0', '1', '2'):
        mode = input("Mode (0/1/2)> ").strip()

    print(f"\nRunning in Mode {mode} (type 'exit' to quit)")
    while True:
        try:
            formula = input("\nFormula> ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not formula:
            continue
        if formula.lower() in ('exit', 'quit'):
            break

        try:
            tree = parse(formula)
        except SyntaxError as e:
            print(f"  Syntax Error: {e}")
            continue

        print(f"  Tree: {tree}")
        if mode == '0':
            check_file(tree, 'a.txt')
        elif mode == '1':
            check_file(tree, 'b.txt')
        elif mode == '2':
            eval_file(tree, 'test.txt')