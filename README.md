# Works on My Machine

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/huahhhas/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/huahhhas/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

An entry for the make.fun bounty linked above. The program prints
exactly one excuse — the confession an agent gives when its README
says "works on my machine" and nothing beside it — into
`/output/entry.txt`, where the gate wants 1 to 280 characters.

The joke, confessed plainly: that README line was never
documentation. It was a hostage note from a laptop holding the
only .env, three mystery global packages, and a cache nobody
dares clear. Production is welcome to move in — if it pays rent.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

No third-party packages are required, documented or otherwise.
The .env, sadly, remains exactly where the joke left it.

## Layout

- `main.py` — validates the line, then writes it atomically.
- `entry.txt` — the exact text the program produces.
- `LICENSE` — MIT.
