# Five-stage RV32I processor

A Verilog processor project targeting the 32-bit RISC-V base integer architecture. The first verification exercise follows a short sequence of dependent arithmetic instructions through the register file.

**Available now** — [Python reference trace](verification/reference.py). RTL, FPGA constraints and measured timing results are pending. The reference covers ADDI, ADD and SUB only.

## Run the reference

From the repository root with Python 3.8 or newer, run

```sh
python verification/reference.py
```

Each row gives the byte PC, instruction word, assembly and expected register state. The program starts at PC zero. The script compares decoded results with seven hand-written expectations and raises an error on a mismatch.

| PC (hex) | Operation | What to look for in simulation |
| --- | --- | --- |
| 00–04 | Load 5 and −2 using ADDI | Sign extension gives x2 = 0xfffffffe |
| 08 | ADD x3, x1, x2 | A dependent read must give x3 = 3 |
| 0c | SUB x4, x3, x1 | The next instruction consumes x3 immediately |
| 10–14 | Attempt to write x0, then read it | x0 remains zero and x5 receives zero |
| 18 | Add 2 to −2 | The result wraps to zero in 32 bits |

## Comparing with a pipelined implementation

The intended five stages are fetch, decode, execute, memory access and write-back. Compare committed register updates in program order. Allow for pipeline fill and stalls. The row for x0 describes the architectural state after a discarded write. A correct trace may suppress that write entirely.

The script models instruction results only. It cannot establish hazard handling, cycle counts, complete RV32I support or FPGA timing closure.
