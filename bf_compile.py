#!/usr/bin/env python3
"""Optimizing Brainfuck compiler — compiles BF to Python."""
import sys, re

def optimize(code):
    code = re.sub(r'[^><+\-\.\,\[\]]', '', code)
    # Run-length encode
    ops = []
    i = 0
    while i < len(code):
        c = code[i]
        if c in '><+-':
            count = 1
            while i + count < len(code) and code[i + count] == c: count += 1
            ops.append((c, count))
            i += count
        else:
            ops.append((c, 1)); i += 1
    return ops

def compile_to_python(ops):
    lines = ['tape = [0] * 30000', 'ptr = 0']
    indent = 0
    for op, count in ops:
        pad = '    ' * indent
        if op == '>': lines.append(f'{pad}ptr += {count}')
        elif op == '<': lines.append(f'{pad}ptr -= {count}')
        elif op == '+': lines.append(f'{pad}tape[ptr] = (tape[ptr] + {count}) % 256')
        elif op == '-': lines.append(f'{pad}tape[ptr] = (tape[ptr] - {count}) % 256')
        elif op == '.': lines.append(f'{pad}print(chr(tape[ptr]), end="")')
        elif op == ',': lines.append(f'{pad}tape[ptr] = ord(input()[0]) if True else 0')
        elif op == '[': lines.append(f'{pad}while tape[ptr]:'); indent += 1
        elif op == ']': indent -= 1
    return '\n'.join(lines)

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: bf_compile.py <file.bf|code> [--run|--emit]"); sys.exit(1)
    try: code = open(sys.argv[1]).read()
    except: code = sys.argv[1]
    ops = optimize(code)
    py = compile_to_python(ops)
    if '--emit' in sys.argv:
        print(py)
    elif '--run' in sys.argv or '--emit' not in sys.argv:
        exec(py)
