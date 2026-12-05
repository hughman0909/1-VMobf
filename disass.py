ISA = {
    0x10: ("PUSH", 1),
    0x20: ("DUP",  0),
    0x30: ("ADD",  0),
    0x40: ("MUL",  0),
    0x90: ("RET",  0),
}

def disassemble(code):
    pc = 0
    out = []
    while pc < len(code):
        at = pc
        op = code[pc]; pc += 1
        name, nargs = ISA[op]
        args = code[pc:pc + nargs]; pc += nargs          # オペランド数ぶん読み進める
        operand = " " + " ".join(map(str, args)) if args else ""
        out.append(f"{at + 1}番目のバイト列の命令: {name}{operand}")
    return out


with open("prog.bin", "rb") as f:
    prog = f.read()

print("\n".join(disassemble(prog)))

