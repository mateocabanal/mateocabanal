<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/header-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/header-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Mateo — CS student. Rust, C and C++. Systems programming and local AI. Linux and macOS. Neovim.">
</picture>

I'm Mateo, a computer science student focused on systems programming and local AI.
My projects explore inference runtimes, emulation, compilers, and network software.

[work](#selected-work) · [activity](#public-activity) · [notes](#engineering-notes)

## Selected work

<p>
<a href="https://github.com/mateocabanal/logan">
<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/project-logan-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/project-logan-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-logan-dark.svg">
  <img src="./assets/project-logan-light.svg" width="100%" alt="Logan: Hardware-aware local LLM compiler and runtime. Rust + Metal, with disk-streamed MoE experts. View repository.">
</picture>
</a>
</p>

<p>
<a href="https://github.com/mateocabanal/riscvm">
<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/project-riscvm-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/project-riscvm-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-riscvm-dark.svg">
  <img src="./assets/project-riscvm-light.svg" width="100%" alt="RISCVM: RV64GC userspace emulator written in Rust. ELF loading, decoding, and Linux syscall emulation. View repository.">
</picture>
</a>
</p>

<p>
<a href="https://github.com/mateocabanal/tinyhttp">
<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/project-tinyhttp-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/project-tinyhttp-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-tinyhttp-dark.svg">
  <img src="./assets/project-tinyhttp-light.svg" width="100%" alt="tinyhttp: A compact HTTP framework written in Rust. Procedural-macro routing and gzip responses. View repository.">
</picture>
</a>
</p>

<p>
<a href="https://github.com/mateocabanal/bjit">
<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/project-bjit-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/project-bjit-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-bjit-dark.svg">
  <img src="./assets/project-bjit-light.svg" width="100%" alt="BJIT: Brainfuck-to-ARM64 compiler written in C. Execute generated code or emit an ELF binary. View repository.">
</picture>
</a>
</p>

## Public activity

Owned public repositories, including archived ones; forks and this profile excluded.
Recent pushes omit archived or disabled repositories. Dates use Pacific time.

<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/activity-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/activity-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
  <img src="./assets/activity-light.svg" width="100%" alt="20 owned public repos, forks and this profile excluded. Latest public pushes, in America/Los_Angeles: dads-website (2026-11-24); logan (2026-09-24); midnight-engine (2026-09-08)">
</picture>

Latest pushes: [dads-website](https://github.com/mateocabanal/dads-website) · [logan](https://github.com/mateocabanal/logan) · [midnight-engine](https://github.com/mateocabanal/midnight-engine).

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

<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/signature-dark-mobile.svg">
  <source media="(max-width: 520px)" srcset="./assets/signature-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/signature-dark.svg">
  <img src="./assets/signature-light.svg" width="100%" alt="4d 61 74 65 6f — Mateo, in UTF-8 bytes.">
</picture>
