# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nuz69/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nuz69/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 3.8 KB checkers engine in pure Python (stdlib only): 32-square board, negamax alpha-beta with a transposition table, quiescence search on captures, and iterative deepening under a fixed node budget. Fully deterministic — no clock, no randomness — so a trial replay matches byte for byte. Move generation is verified against the env's legal-moves oracle (perft(5) = 7361, perft(6) = 36768 from the start position). It talks to the make.fun env over HTTP (`POST /game`, `POST /move`).

## How the engine works

- **Search:** negamax with alpha-beta pruning, plus a transposition table keyed by board + side to move, so repeated positions are never re-searched.
- **Quiescence:** when the node budget runs out mid-tactics, search extends capture-only lines, so a forced capture sequence is never cut off halfway.
- **Time control:** iterative deepening under a fixed node budget (`TC_NODES`, default 15000 per move, about 0.25 s). No wall clock, no randomness — the same position always yields the same move, so a trial replay matches byte for byte.
- **Move generation:** verified against the env's legal-moves oracle — perft(5) = 7361 and perft(6) = 36768 from the start position, 0 mismatches.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

Set `TC_NODES` to change the per-depth node budget (default 15000, about 0.25 s a move).

## Trial results

Trial-0, 24 games: **5 wins / 13 draws / 6 losses**. Most opponents were level 4 (Elo 1087); the engine briefly reached level 5 (Elo 1235). Estimated strength ≈ Elo 1000–1100.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `TC_NODES` | `15000` | Node budget per move (~0.25 s) |
| `MAKEFUN_ENV_URL` | — | Base URL of the make.fun env |

The engine serves `POST /game` (start a new game) and `POST /move` (play one move) over HTTP.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nuz69&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
