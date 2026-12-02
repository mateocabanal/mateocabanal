{{HEADER}}

I'm Mateo, a computer science student focused on systems programming and local AI.
My projects explore inference runtimes, emulation, compilers, and network software.

[work](#selected-work) · [activity](#public-activity) · [notes](#engineering-notes)

## Selected work

{{PROJECT_CARDS}}

## Public activity

Owned public repositories, including archived ones; forks and this profile excluded.
Recent pushes omit archived or disabled repositories. Dates use Pacific time.

{{ACTIVITY}}

## Engineering notes

<details>
<summary>How I evaluate performance changes</summary>

In Logan, performance work is tracked with explicit hypotheses, named A/B
baselines, and correctness gates. The experiment ledger records kept, rejected,
and inconclusive results so failed ideas remain useful evidence.

[Read the experiment ledger →](https://github.com/mateocabanal/logan/blob/main/EXPERIMENTS.md)

</details>

<details>
<summary>From an ELF file to an execution loop</summary>

RISCVM connects ELF loading to an interpreted RV64GC execution loop and a Linux
syscall layer. It targets userspace programs; dynamic linking and multithreading
are listed as unfinished.

[Explore the CPU implementation →](https://github.com/mateocabanal/riscvm/blob/main/riscvm-core/src/cpu.rs)
· [Project scope](https://github.com/mateocabanal/riscvm/blob/main/README.md)

</details>

<details>
<summary>From source code to ARM64</summary>

BJIT compiles Brainfuck operations into ARM64 instructions. It can execute the
generated code directly or package it as an ELF executable, making instruction
encoding and executable layout part of the same experiment.

[Explore the instruction and ELF emitter →](https://github.com/mateocabanal/bjit/blob/main/src/microasm.c)

</details>

{{SIGNATURE}}
