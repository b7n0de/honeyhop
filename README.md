<div align="center">

<img alt="honeyhop" src="art/brand/honeyhop_c.svg" width="460">

</div>

# honeyhop

A small, cute flying game: a bee carries pollen from one flower to the flower that calls for it, flaps against gravity, lands
softly with her legs out and refuels on nectar. Single screen, honeycomb style, easy to start and hard to master.

**Status: early, version 0.0.3.** This repository holds the plan and the first building blocks. There is no playable version yet.

## The page

[honeyhop.de](https://honeyhop.de) shows where the game stands. The folder `site/` holds the files of that page as they are
served, for the version named in `VERSION`. The privacy page is linked from it and is not part of this repository. What changed
from one version to the next is in [CHANGELOG.md](CHANGELOG.md).

## Where you can play

The hosted game will be part of the personal area on [modelbiene.de](https://modelbiene.de) and will be available to registered
users there. The code in this repository is open, so you can also run it locally.

## Verifiable best runs

Best runs are not taken on trust. The game is deterministic: a run is a seed plus the recorded inputs. The server replays the run
with the same rules and derives the score itself. An accepted run gets a signed receipt made with
[proofbundle](https://github.com/b7n0de/proofbundle) that anyone can check offline. A receipt shows that the reported run was
replayed under fixed rules and has not changed since. It does not show that no tool helped while playing.

## Join the swarm

Play, build a level, draw a flower, report a bug. See [CONTRIBUTING.md](CONTRIBUTING.md). Everyone who contributes is credited
in the game as part of the swarm.

## Licences

- Code: MIT, see [LICENSE](LICENSE).
- Levels and community artwork: CC BY 4.0, see [LICENSE-ASSETS.md](LICENSE-ASSETS.md).
- The Modelbiene character, logo and name are excluded from both licences, see [BRAND.md](BRAND.md).

## No gambling

Nothing in this game can be bought for a chance to win, nothing is decided by luck in a way that grants an advantage, and nothing
won has a cash value. Honey is points, not money.
