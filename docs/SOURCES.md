# Public sources and copy boundaries

Reviewed on December 2, 2026. Project descriptions use the repositories' public
documentation and source code. They do not rely on private infrastructure,
unpublished work, or unverified benchmark numbers. These links follow each
repository's main branch and may change as the projects develop.

## Logan

- https://github.com/mateocabanal/logan/blob/main/README.md
- https://github.com/mateocabanal/logan/blob/main/Cargo.toml
- https://github.com/mateocabanal/logan/blob/main/logan-metal/src/lib.rs
- https://github.com/mateocabanal/logan/blob/main/EXPERIMENTS.md
- https://github.com/mateocabanal/logan/blob/main/logan-qwen4/src/route_mode.rs

The README describes a Rust-native local inference compiler/runtime, Metal
execution, and disk-streamed sparse/MoE experts. The workspace and Metal backend
confirm those implementation areas. The experiment ledger explicitly requires
falsifiable hypotheses, comparable A/B baselines, correctness checks, and records
of rejected or inconclusive work.

The profile makes no throughput or speedup claim. It also does not say that
prediction can never change routes: although the README describes advisory
prediction, route_mode.rs contains explicitly experimental authoritative and
truncated routing modes alongside the native reference path.

## RISCVM

- https://github.com/mateocabanal/riscvm/blob/main/README.md
- https://github.com/mateocabanal/riscvm/blob/main/riscvm-runner/src/main.rs
- https://github.com/mateocabanal/riscvm/blob/main/riscvm-core/src/cpu.rs
- https://github.com/mateocabanal/riscvm/blob/main/riscvm-core/src/syscalls.rs

The README calls RISCVM an interpreted RV64GC userspace emulator for Linux ELF
programs. The runner loads binaries/ELFs and starts the CPU; the CPU implementation
contains instruction stepping and syscall dispatch. The syscall layer implements
a subset of Linux behavior.

The profile does not claim complete ISA or Linux compatibility, bare-metal kernel
support, a working JIT, dynamic linking, or multithreading. The README lists dynamic
linking, multithreading, and entering a Rust main function as unfinished.

## tinyhttp

- https://github.com/mateocabanal/tinyhttp/blob/main/README.md
- https://github.com/mateocabanal/tinyhttp/blob/main/tinyhttp-codegen/src/lib.rs
- https://github.com/mateocabanal/tinyhttp/blob/main/tinyhttp-internal/src/http.rs
- https://github.com/mateocabanal/tinyhttp/blob/main/tinyhttp-internal/src/async_http.rs
- https://github.com/mateocabanal/tinyhttp/blob/main/tinyhttp-internal/Cargo.toml

The procedural-macro crate implements route attributes. The HTTP implementation
and flate2 dependency support the gzip-response description.

HTTPS/TLS is deliberately not claimed. The README advertises HTTPS, but the
inspected sync and async request paths use plain TCP and the current manifest
does not include a TLS dependency. The README's performance number is also not
used in the profile.

## BJIT

- https://github.com/mateocabanal/bjit/blob/main/README.md
- https://github.com/mateocabanal/bjit/blob/main/src/main.c
- https://github.com/mateocabanal/bjit/blob/main/src/microasm.c

The C implementation compiles Brainfuck operations into ARM64 instructions,
executes generated code, and emits an ELF executable using the AArch64 machine
identifier. Its implementation language is C; the repository also contains a
large set of Brainfuck programs.

The card says compiler because the README itself discusses whether whole-program
compilation followed by execution should be called JIT or AOT. No cross-architecture
support or production-readiness claim is made.

## Public activity scope

- https://api.github.com/users/mateocabanal/repos?type=owner&per_page=100&page=1
- https://docs.github.com/en/rest/repos/repos#list-repositories-for-a-user

The generated panel uses public repository metadata. The count includes archived
repositories, while the recent-push list omits archived or disabled repositories.
Forks and the profile repository itself are excluded. The dates are displayed in
Pacific time, while the source timestamps stay in UTC. The panel is
not a complete contribution history or a measure of development skill. Private
work, local commits, and activity in repositories outside the declared scope
must not be inferred from the displayed values.

## Font and visual identity

The header is Mateo's approved design, retained as the locked SVG assets.
JetBrains Mono Nerd Font provenance and licensing are included in the fonts
directory. The footer's hexadecimal sequence, 4d 61 74 65 6f, encodes Mateo in
ASCII/UTF-8.
