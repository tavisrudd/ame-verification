# Two Allocations Suffice for Verifying Absolutely Maximally Entangled States Under a Total Site Budget

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25306415-blue.svg)](https://doi.org/10.5281/zenodo.25306415) · Originally published 2026-12-16 ([10.5281/zenodo.25306416](https://doi.org/10.5281/zenodo.25306416))

Tavis Rudd · December 2026

[Read the paper (PDF)](https://tavisrudd.github.io/ame-verification/main.pdf) · [Source](main.tex)

A verifier can inspect nine sites across four registers of four sites each. Should it inspect two registers completely or three in part? We study this decision for a pure absolutely maximally entangled target on an even number of sites. The source may entangle the registers. Its only constraint concerns the distribution of how many registers would fail an ideal test against the target. The verifier does not observe this count. We prove that at most two allocations of any total site budget suffice for optimal detection at every false-alarm level. A mixture of one-site errors gives a matching bound against joint measurements whose individual outcome effects respect the budget. Even when every alternative is orthogonal to the target product, a single allocation up to permutation need not suffice.

## Rebuild

Run `nix develop path:./toolchain#manuscript --command make pdf` to rebuild the paper. Run `nix develop path:./toolchain#manuscript --command make check` to rebuild it in a temporary directory and compare it byte for byte with the included PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Two allocations suffice for verifying absolutely maximally entangled states under a total site budget*, preprint, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
