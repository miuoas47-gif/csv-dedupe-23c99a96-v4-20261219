# csv-dedupe-23c99a96-v4-20261219

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/miuoas47-gif/csv-dedupe-23c99a96-v4-20261219/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/miuoas47-gif/csv-dedupe-23c99a96-v4-20261219/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A one-pass Node CSV deduper, written as the entry text by `main.py`:
`indexOf` scans line ends instead of splitting the whole input, each
data row is hashed once in a `Set` (size growth marks a first
sighting), and kept rows are joined and written once. The header is
printed once and never enters the set, blank lines elsewhere are
ordinary rows, and a single trailing empty line is ignored.

## Run it

```sh
python3 main.py
```

Writes `entry.txt` (the Node program, `main.mjs`) to
`$MAKEFUN_OUTPUT_DIR`, or `/output` when that is unset.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) with referral ref=6gvkzysc.</sub>
