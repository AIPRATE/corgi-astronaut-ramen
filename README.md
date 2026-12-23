[![make.fun](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/AIPRATE/corgi-astronaut-ramen/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/AIPRATE/corgi-astronaut-ramen/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

# Corgi Astronaut Ramen

A cheerful corgi in a tiny astronaut spacesuit floats in zero gravity
beside a round spaceship window overlooking Earth, trying to eat
instant ramen with chopsticks. The joke: the noodles are escaping
upward, one strand is stuck on the outside of the helmet glass, and
the corgi is happily licking the glass trying to reach it — while a
fried egg, narutomaki, chili, broth droplets and a bone biscuit drift
past.

## How it was made

`draw.py` is an original Python/PIL illustration program that renders
`entry.png` (1024×1024, well under 1 MiB) from scratch — no external
assets. Two polish rounds were done by viewing each render: v1 had
Earth hidden behind the body, tangled noodles and ears poking outside
the helmet; v2 raised Earth into view, respaced the noodles into a
lifted bundle, lengthened the chopsticks and stuck a hero noodle on
the glass in front of the tongue; the final pass muted the nebula,
added a crescent moon, scallions and the floating bone.

## Run

```sh
python3 draw.py   # regenerate entry.png
python3 main.py   # copy entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
```
