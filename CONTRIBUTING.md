# Contributing

Thank you for wanting to join the swarm.

## Good first contributions

- Play a level and report what felt unfair or too easy.
- Build a level (format in `docs/LEVELS.md` once it exists).
- Draw a flower or a background in the style of the game.
- Fix a bug or improve the physics tests.

## How

1. Open an issue first for anything larger than a small fix.
2. Keep pull requests small and focused.
3. Code is MIT, levels and artwork are CC BY 4.0. By contributing you agree to license your contribution under these terms.
4. A change to the game or to its page raises the number in `VERSION` and in the status line of the README. `python3
   scripts/check_version.py` compares the two. Version 0.1.0 is reserved for the first playable level.
5. Add yourself to `CREDITS.md` in the same pull request if you like.

## Rules of the game design

- No gambling: no paid chances, no loot boxes, no cash value for anything won.
- Deterministic physics: the same seed and the same inputs must give the same run on every device.
- Be kind. Disagree about ideas, never about people.
