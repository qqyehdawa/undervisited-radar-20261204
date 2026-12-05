# undervisited-radar-20261204

[![Bounty](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/qqyehdawa/undervisited-radar-20261204/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/qqyehdawa/undervisited-radar-20261204/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Offline, deterministic Roblox-breakout ranker for the Undervisited Radar bounty.
It reads the lone `.in` file from `/input` and writes the matching `.out` file
to `/output`. `INPUT_DIR` and `OUTPUT_DIR` can override those locations for
local checks.

The model first detects a weak platform week from median recent growth and
returns no picks in that regime. In active weeks it ranks eligible games using
within-snapshot ranks of scale, sustained growth, favorites share, session
length, age, and last-day persistence. It does not use names, creators, IDs,
or dates as features.
