# se.py
PUSH, DUP, ADD, MUL, RET = 0x10, 0x20, 0x30, 0x40, 0x90

def trace(code):
    st = ["x"]; pc = 0
    rows = [(pc, "(start)", list(st))]        # 初期状態
    while True:
        at = pc
        op = code[pc]; pc += 1
        if op == PUSH:
            imm = code[pc]; pc += 1
            st.append(str(imm)); dis = f"PUSH {imm}"
        elif op == DUP:
            st.append(st[-1]); dis = "DUP"
        elif op == ADD:
            b = st.pop(); a = st.pop(); st.append(f"({a} + {b})"); dis = "ADD"
        elif op == MUL:
            b = st.pop(); a = st.pop(); st.append(f"({a} * {b})"); dis = "MUL"
        elif op == RET:
            rows.append((at, "RET", list(st)))
            return rows, st[-1]
        else:
            raise ValueError(f"unknown opcode {op:#x} at {at}")
        rows.append((at, dis, list(st)))

if __name__ == "__main__":
    code = open("prog.bin", "rb").read()
    rows, result = trace(code)
    print(f"{'IP':<6}{'instr':<10}stack (symbolic)")
    print("-" * 46)
    for ip, ins, stk in rows:
        print(f"0x{ip:02x}  {ins:<10}{stk}")
    print("-" * 46)
    print("result:", result)
