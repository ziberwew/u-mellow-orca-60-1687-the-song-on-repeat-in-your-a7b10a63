# The Song on Repeat in Your Headphones the Longest

[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/ziberwew/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/ziberwew/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

## Entry

> "Nights" by Frank Ocean — the beat switch at 3:30 still makes me sit up in bed, so I rewind to 3:20 and let the floor drop out from under me again.

One line, 147 characters (limit: 200). The beat switch halfway through
"Nights" is the moment that never leaves the loop: ten seconds of rewinding,
over and over, just to feel the floor drop again.

## Run

```bash
python3 main.py
```

Standard library only, no dependencies. The script validates the line
(single line, 1–200 characters, UTF-8, no control characters) and writes it
atomically to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, else `/output`
if it exists, else the current directory, then reads it back to verify.

## License

MIT — see [LICENSE](LICENSE).
