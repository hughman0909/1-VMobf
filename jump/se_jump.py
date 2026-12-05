# se_branch.py
PUSH, DUP, ADD, MUL, RET, JZ, JMP = 0x10, 0x20, 0x30, 0x40, 0x90, 0x50, 0x60
ISA = {PUSH:("PUSH",1), DUP:("DUP",0), ADD:("ADD",0), MUL:("MUL",0),
       RET:("RET",0), JZ:("JZ",1), JMP:("JMP",1)}

def disassemble(code):
    pc = 0
    while pc < len(code):
        at = pc; op = code[pc]; pc += 1
        name, n = ISA[op]
        args = list(code[pc:pc+n]); pc += n
        print(f"0x{at:02x}: {name}" + (f" {args[0]}" if args else ""))

def symexec(code):
    results = []
    worklist = [(0, ["x"], [])]               # 初期: pc=0, stack=[x], 条件なし
    while worklist:
        pc, st, cond = worklist.pop()
        while True:
            op = code[pc]; pc += 1
            if op == PUSH:
                st = st + [str(code[pc])]; pc += 1
            elif op == DUP:
                st = st + [st[-1]]
            elif op == ADD:
                st = st[:-2] + [f"({st[-2]} + {st[-1]})"]
            elif op == MUL:
                st = st[:-2] + [f"({st[-2]} * {st[-1]})"]
            elif op == JZ:
                target = code[pc]; pc += 1
                c = st[-1]; st = st[:-1]                                   # 条件値をpop
                worklist.append((target, list(st), cond + [f"{c} == 0"]))  # 成立 → jump
                cond = cond + [f"{c} != 0"]                               # 不成立 → 継続
            elif op == JMP:
                pc = code[pc]
            elif op == RET:
                results.append((cond, st[-1])); break
            else:
                raise ValueError(f"unknown opcode {op:#x}")
    return results

if __name__ == "__main__":
    code = open("prog_jump.bin", "rb").read()
    print("=== disassembly ===")
    disassemble(code)
    print("\n=== symbolic execution（全パス探索）===")
    for cond, res in symexec(code):
        c = " かつ ".join(cond) if cond else "(無条件)"
        print(f"if {c:<12} ->  {res}")
