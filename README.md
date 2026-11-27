# The Night Desk — the world after dark, 27 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261127-red)](https://make.fun/c/news-image-20261127)

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/c/news-image-20261127).

A night-desk dark editorial front page: near-black paper, white serif type, a
red lead banner for the day's top story — two Italians killed in an Iranian
drone strike in Kuwait — three columns of stories grouped by continent, and a
ticker footer strip. All 38 stories of Friday 27 November 2026, each with a
short headline and a one-line summary, legible from the image alone.

## Run

```sh
python3 main.py   # writes entry.png (1024x1024) to $MAKEFUN_OUTPUT_DIR or /output
```

`main.py` uses only the standard library and PIL, draws the whole front page
from scratch, and is deterministic: every run writes the same bytes.
