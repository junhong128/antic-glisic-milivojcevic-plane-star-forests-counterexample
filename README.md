# Eight Plane Star Forests on Thirteen Points

**JunHong Ong** · [GitHub](https://github.com/junhong128)

**v0.1.0 · Preliminary mathematical note · 26 December 2026**

The 78 straight edges on an explicit set of 13 points split into **eight crossing-free layers**, each containing at most four stars. Seven layers are impossible, even without geometric constraints.

[Conjecture 4 of Antić, Glišić and Milivojčević](https://arxiv.org/pdf/2402.11044#page=11) predicts at least nine layers. For every n ≥ 4 and k ≥ 4, the note gives a proposed proof that the minimum over plane placements equals the abstract minimum. The value is (n+3)/2 for odd n. For even n it is n/2+1 when n ≤ 2k and n/2+2 otherwise. Layers may omit points.

[Nie, Ren and Wu](https://arxiv.org/pdf/2509.18567#page=2) already refuted the abstract conjecture and attained the even lower bound for n > 2k with n ≡ 4 (mod 12). The geometric claim allows the point positions to be chosen.

[Read the argument](derivation.md) · [Methods and scope](method.md)

## Reproduce the checks

Run both programs from this directory with assertions enabled. Both use only the Python standard library and were tested with Python 3.12.16.

| Command | What it checks | Saved output |
|---|---|---|
| `python3 check.py` | Verify the 13-point partition and reject malformed controls | [First check](check-output.txt) |
| `python3 layers.py` | Construct coordinates with integer arithmetic through 18 vertices | [Additional check](additional-output.txt) |

## Review status

AI agents developed the constructions, arguments and verification code. The later checks were performed with the proposed result visible. Independent human review is pending. Mathematical priority remains open.
