# One Egg, One Seriously Upgraded Breakfast

[![make.fun](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/akdeaso/fish-sauce-caramel-egg/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/akdeaso/fish-sauce-caramel-egg/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

This is an entry for the make.fun bounty [One Egg, One Seriously Upgraded Breakfast](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e).

## The line

> Fry the egg, then splash in 1 tsp fish sauce and a pinch of sugar for the last 20 seconds: the edges caramelize salty-sweet and sticky, a Vietnamese caramel egg.

Why it works: the hot oil around a frying egg is well above the temperature
where sugar caramelizes and Maillard browning speeds up. Fish sauce brings
salt and deep glutamate savoriness, and the sugar gives it something to brown
and turn sticky. Added in the last 20 seconds, the water in the fish sauce
boils off almost at once, leaving a glossy salty-sweet glaze on the crispy
edges without overcooking the yolk. It is the same idea as Vietnamese
caramel-braised dishes, done in one pan in under a minute.

## How it works

`main.py` uses only the Python standard library. It holds the entry line as a
constant and checks it before writing: it must be non-empty, a single line,
free of control characters and tabs, have no leading or trailing whitespace,
contain no `http` and no `#`, and be at most 180 characters. It then confirms
the line is exactly the approved 161-character text, by length and by a SHA-256
fingerprint, so even a one-character edit stops the build. If any check fails,
the script exits with a clear message and writes nothing. Otherwise it writes
the line plus a single LF newline to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` (default `/output`), creating that directory if needed,
sets the file mode to `0644`, and prints a character count to stderr.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/one-egg-out python3 main.py && cat /tmp/one-egg-out/entry.txt
```
