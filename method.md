# How to check the result

**Eight Plane Star Forests on Thirteen Points** · v0.1.0 · 26 December 2026

## Reproduction

From the repository root, use Python 3 with assertions enabled. The recorded outputs used Python 3.12.16 and the standard library.

```sh
python3 check.py
python3 layers.py
```

1. [First program](check.py) · [Recorded output](check-output.txt)

   Verify the 13-point partition and reject malformed controls. The program checks the determinant of each triple and tests every pair of edges in a layer.
2. [Additional program](layers.py) · [Recorded output](additional-output.txt)

   Construct coordinates with integer arithmetic through 18 vertices. Assign edges by their endpoint labels, then verify every layer for each applicable construction.

## Limits

The general placement, induction and lower bounds require the written argument. The minimum is over choices of placements. See the [derivation](derivation.md) for the definitions, proof and references.

## Provenance

Codex and Claude contributed to the analysis, including a Claude Opus review. The original search record leaves the exact model unspecified. AI agents developed the constructions, arguments and verification code. The later checks were performed with the proposed result visible. Independent human review is pending. Mathematical priority remains open. The two programs test different aspects of the result. Neither is a blind replication.
