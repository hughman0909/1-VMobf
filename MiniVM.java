import java.nio.file.*;

public class MiniVM {

    static long run(byte[] code, long arg) {
        // ───── VM Entry ─────
        long[] st = new long[32];
        int sp = 0, pc = 0;
        st[sp++] = arg;

        // ───── VM Dispatcher ─────
        while (true) {
            int op = code[pc++] & 0xFF;
            switch (op) {
                // ───── Handlers ─────
                case 0x10: st[sp++] = code[pc++] & 0xFF;                        break;
                case 0x20:  st[sp] = st[sp - 1]; sp++;                           break;
                case 0x30:  { long b = st[--sp], a = st[--sp]; st[sp++] = a + b; } break;
                case 0x40:  { long b = st[--sp], a = st[--sp]; st[sp++] = a * b; } break;
                // ───── VM Exit ─────
                case 0x90:  return st[--sp];
            }
        }
    }

    public static void main(String[] args) throws Exception {
        byte[] code = Files.readAllBytes(Path.of(args[0]));
        long x = args.length > 1 ? Long.parseLong(args[1]) : 5;
        System.out.println(run(code, x));
    }
}
