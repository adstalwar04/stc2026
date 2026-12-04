# The deck source

`../workshop_deck.html` is built from these three files. **Never edit the built file by hand.**

| File | What it is |
|---|---|
| `slides.py` | The content: one dict per slide. This is the file you usually change. |
| `deck_template.html` | The page: styles, keyboard handling, overview, notes drawer. |
| `build_deck.py` | Embeds the mascots and logo, renders the slides, writes `../workshop_deck.html`. |

## Rebuild

Needs Python 3 and Pillow. The mascots and the logo are **not** in this folder: they live on this repo's `gh-pages` branch under `0_promo/_build/`, because they are about 8 MB and the promo page already carries them.

```bash
# from a checkout that has the gh-pages art, e.g. a second worktree
MASCOT_DIR=/path/to/0_promo/_build/mascots \
LOGO=/path/to/0_promo/_build/stc_india_logo.svg \
python3 build_deck.py
```

Without the environment variables the script looks in `_build_assets/mascots/` and `_build_assets/stc_india_logo.svg`, which is a convenient place to copy them:

```bash
git show origin/gh-pages:0_promo/_build/stc_india_logo.svg > _build_assets/stc_india_logo.svg
for n in presenting reading idea explaining laptop confused happy thinking; do
  git show "origin/gh-pages:0_promo/_build/mascots/mascot_$n.png" > "_build_assets/mascots/mascot_$n.png"
done
```

`_build_assets/` is gitignored. The built deck is one self-contained file of about 1.9 MB that needs no internet.

## What belongs in this deck

It is **public**. It covers the repo, the prerequisites, the MCP quick reference, the six modules, and the marketplace.

It must not carry the trust-challenge reveal or the facilitator notes. Not because they are hidden — they are public in `3_facilitator/` — but because this deck is read alone, and the exercise lands better met during the session than read here as a spoiler. The facilitator deck is built from its own copy of these three files and keeps both. The two decks are separate on purpose: do not merge them.

## Keeping it in sync

- Module timings in `BLOCKS` mirror `WORKSHOP_2HR.md` and `PARTICIPANT_HANDOUT.md`. Change those first.
- The marketplace slides mirror `stc_ai_workshop_marketplace/README.md` and `.claude-plugin/marketplace.json`. If the marketplace name or the plugin names change, fix the install slide too.
- Slides are sized for 1920 × 1080. Content taller than 900 px overflows the frame with no scrollbar, so after a content change, open the deck and check the slides you touched.
