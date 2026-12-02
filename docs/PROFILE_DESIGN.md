# GitHub profile design

## Approved direction

Mateo locked the neofetch-inspired System portrait on December 2, 2026 and
authorized completing the remaining five parts of the profile plan.

The header is fixed: JetBrains Mono Nerd Font, Rosé Pine-inspired colors, the
gradient pixel M, a continuous 550 ms eased M reveal, and no caption below the M.
The four approved header files are copied without regeneration.

## Remaining profile

1. Individually linked project cards for Logan, RISCVM, tinyhttp, and BJIT.
   Use source-confirmed descriptions and direct links to the original public
   repositories. Use full-width cards with separate phone compositions so
   GitHub's lack of custom layout CSS cannot make a two-column grid unreadable.
2. A compact generated public activity snapshot. Fetch public repository data
   with GitHub's own REST API. Clearly label the scope; do not infer private
   activity, exhaustive commit counts, or developer skill from language metrics.
3. Three native expandable engineering notes, grounded in public project code
   or documentation. They explain performance experiments, RISC-V userspace
   emulation, and ARM64 code generation.
4. Light/dark and phone SVG variants for each graphic. Native README links and
   details remain accessible and usable without custom CSS or JavaScript.
5. A quiet hexadecimal signature for `Mateo` in the footer: 4d 61 74 65 6f.

## Implementation decisions

Use committed, self-contained SVGs rendered from the genuine font's outlines.
Keep ordinary text and links in the README when they improve accessibility.
Build assets locally and in GitHub Actions; use a standard-library activity
fetcher, a pinned FontTools renderer dependency, and pinned GitHub actions.
Retain the last valid snapshot on network/validation failure. Commit only
meaningful data or asset changes, and never regenerate the locked header.

## Approaches considered

Hosted badge services are quick to install but add visual inconsistency and
availability dependencies. A single giant image prevents individual project
links and makes phone reading difficult. The chosen approach is one SVG per
linked component with native Markdown around it, extending the approved header.

## Publication boundary

The authenticated GitHub account is mateocabanal. Its matching profile repository
was not found through the connector or public inventory. Build the complete,
reviewable profile and installation package before any publication step.
