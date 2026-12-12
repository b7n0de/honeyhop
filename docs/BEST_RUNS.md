# Verifiable best runs

1. The server issues a seed for a run.
2. The game records the inputs per fixed simulation step.
3. On submission the server replays the run with the same version of the rules and computes the score itself.
4. A run that replays correctly gets a signed receipt (proofbundle): seed, hash of the inputs, rules version, score, time.
5. Each landing is one sample in a Merkle tree, so single landings can be checked without the whole run.
6. Top runs are replayed in full; other runs are checked by random samples.
7. The list of best runs is an append-only log that independent witnesses can co-sign.

What a receipt shows: the reported run was replayed under fixed rules and has not changed since.
What it does not show: that no tool helped while playing.
