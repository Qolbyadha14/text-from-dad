# Text From Dad

[![make.fun bounty](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Qolbyadha14/text-from-dad/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Qolbyadha14/text-from-dad/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)

Entry for the make.fun bounty
[Text From Dad](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175):
the one-line reply a dad sends his kid, at most 160 characters.

The kid has landed. Dad is already on his fourth loop past
Departures, mother has packed sandwiches and a cooler for a
40-minute drive, and the ultimatum is simple: be outside in
2 minutes, or he is adopting whoever is standing there. The line
uses the full 160-character budget, with the twist saved for the
final clause.

`main.py` is deterministic (no network, randomness, clock or model
call) and writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(default `/output`), checking it against the 1–160 character gate
before writing.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

MIT licensed — see [LICENSE](LICENSE).
