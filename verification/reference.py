"""Directed RV32I register-write expectations for a straight-line program."""
MASK = 0xffffffff
# instruction, assembly, expected architectural destination, expected value
PROGRAM = [
    (0x00500093, "addi x1,x0,5", 1, 5),
    (0xffe00113, "addi x2,x0,-2", 2, 0xfffffffe),
    (0x002081b3, "add x3,x1,x2", 3, 3),
    (0x40118233, "sub x4,x3,x1", 4, 0xfffffffe),
    (0x00120013, "addi x0,x4,1", 0, 0),
    (0x000002b3, "add x5,x0,x0", 5, 0),
    (0x00210313, "addi x6,x2,2", 6, 0),
]


def run():
    regs = [0] * 32
    for index, (word, asm, dest, expected) in enumerate(PROGRAM):
        rd = (word >> 7) & 31
        a = regs[(word >> 15) & 31]
        b = regs[(word >> 20) & 31]
        opcode = word & 127
        funct3 = (word >> 12) & 7
        if opcode == 0x13 and funct3 == 0:
            imm = word >> 20
            value = a + (imm - 4096 if imm >= 2048 else imm)
        elif opcode == 0x33 and funct3 == 0 and word >> 25 in (0, 32):
            value = a - b if word >> 25 == 32 else a + b
        else:
            raise ValueError(f"Unsupported instruction {word:08x}")
        if rd:
            regs[rd] = value & MASK
        if rd != dest or regs[rd] != expected:
            raise AssertionError(asm)
        print(f"{index * 4:04x}  {word:08x}  {asm:16}  x{rd} = {regs[rd]:08x}")


if __name__ == "__main__":
    run()
