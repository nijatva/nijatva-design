# Building a screen with nijatva-design

This repository holds the **numbers**. Not code you run — the values every app reads, and the
scripts that prove they are still correct.

## What is here

```
tokens/tokens.json          the single source of truth
generated/values/           colours, dimens, styles, generated from the tokens
generated/drawable/         nj_card_bg and the other shapes
icons/                      the icon set
scripts/gen_tokens.py       tokens.json  ->  generated/
scripts/check_contrast.py   36 pairs, fails below 4.5:1
catalog.html                every token, rendered, for looking at
```

## The palette

Twelve colour groups, three themes each:

```
bg  surface  surfaceAlt  border  text  textMuted
accent  accentAlt  accentDeep  ok  warn  danger
```

Each group has `amoled`, `dark` and `light`. Three themes, twelve groups, thirty-six colours. That is
the whole palette.

## Radius and spacing

```
card / row      16dp        (28dp in the Material 3 components)
pill            999dp
chip            11dp
```

## Four accents, and the colour that goes on them

| Accent | On-fill, dark | On-fill, light |
|---|---|---|
| Terracotta | `#101010` | white |
| Haldi | `#101010` | white |
| Indigo | `#101010` | white |
| Leaf | `#101010` | white |

**White fails on all four fills in dark theme.** `check_contrast.py` measures this; the build fails
below 4.5:1.

## Changing a colour

```
1. edit tokens/tokens.json
2. python3 scripts/gen_tokens.py
3. python3 scripts/check_contrast.py
4. commit both the token and the generated file
```

Never edit `generated/` by hand. The next run overwrites it, and the repository then has two truths.

## What not to do

**Do not add a colour to an app.** If a screen needs a colour that is not here, the palette is
missing it, and the palette is where it gets added. An app with a colour literal is an app that will
look wrong the day the palette changes.

## Licence

GPL-3.0-or-later.
