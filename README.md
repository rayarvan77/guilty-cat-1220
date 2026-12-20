# "What Mug?" — The Guilty Cat

[![make.fun](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/rayarvan77/guilty-cat-1220/rank.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/rayarvan77/guilty-cat-1220/reward.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)

An entry for the [make.fun](https://make.fun) bounty
[Caught Red-Handed: The Guilty Cat](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d).

## The scene

An orange tabby sits beside a freshly toppled red mug, coffee still
spreading across the counter and dripping — incriminatingly — from
one raised paw. The ears are flat, the eyebrows are apologising, the
eyes are looking anywhere but at the evidence, and the speech bubble
delivers the only defence available: **"WHAT MUG?"**

Every element tells the same three-second story: spill, suspect,
denial. The paw over the mouth and the coffee-soaked raised paw are
the red hands; the side-eye is the confession.

## How it is made

`main.py` is a small procedural illustrator in pure Python standard
library — rectangles, ellipses, polygons and thick lines painted
into a 1024×1024 buffer, encoded as PNG with `zlib`/`struct`, and
written to `/output/entry.png` (about 23 KB, well under the 1 MiB
gate). No network, no randomness: the same guilty face every run,
still insisting it was never near the counter.
