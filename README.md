# Eight Plane Star Forests on Thirteen Points

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

The 78 straight edges on an explicit set of 13 points split into **eight crossing-free layers**, each containing at most four stars. Seven layers are impossible, even without geometric constraints.

[Conjecture 4 of Antić, Glišić and Milivojević](https://arxiv.org/pdf/2402.11044#page=11) predicts at least nine layers. The note also proposes an exact formula for the minimum over point sets for all n ≥ 4 and k ≥ 4. The abstract problem has [prior results by Nie, Ren and Wu](https://arxiv.org/abs/2509.18567).

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` with assertions enabled from this directory. The program uses the Python standard library. It checks the coordinates, the partition and every potential crossing in the 13-point example. The formula for arbitrary sizes is a separate mathematical argument.

## Review status

AI agents developed the constructions, arguments and verification code. Follow-up checks had access to prior work on these examples. These preliminary results await independent human review. Mathematical priority is open.
