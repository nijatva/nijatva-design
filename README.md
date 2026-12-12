# nijatva-design

The icons that keep twenty-nine apps looking like one suite. Thirty-one sets live
here: one per app, plus the two store icons.

## What is here

```
icons/<app>/icon.svg                        the 96px source, for the site and store listings
icons/<app>/res/drawable/ic_launcher_foreground.xml   the glyph, white, inside the safe zone
icons/<app>/res/drawable/ic_launcher_background.xml   the tile colour
icons/<app>/res/drawable/ic_launcher_monochrome.xml   the same glyph, for Android 13 themed icons
icons/<app>/res/mipmap-anydpi-v26/ic_launcher.xml     adaptive-icon wiring
icons/<app>/res/mipmap-anydpi-v26/ic_launcher_round.xml
```

Thirty-one sets: the twenty-five in the suite, plus Appstore, Photos, Video Player,
Browser Mini X, Photo Editor and Web Store.

## Using one in an app

Copy the four `res/` files into the app module, keeping the paths:

```
app/src/main/res/drawable/ic_launcher_foreground.xml
app/src/main/res/drawable/ic_launcher_background.xml
app/src/main/res/drawable/ic_launcher_monochrome.xml
app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml
app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml
```

Then in `AndroidManifest.xml`:

```xml
<application
    android:icon="@mipmap/ic_launcher"
    android:roundIcon="@mipmap/ic_launcher_round"
    ... >
```

**No PNGs are needed.** Every app in the suite has `minSdk 26`, and adaptive icons
arrive with API 26. Shipping five densities of PNG alongside them is weight for
nothing.

## The design rules

- One tile geometry: a rounded square, 96 units, 24 unit corner radius.
- One stroke weight: 5 units, round caps and joins, white on the tile colour.
- Eight tile colours, so the suite reads as a family without every icon looking
  the same: indigo, rust, green, teal, maroon, slate, plum, olive.
- The glyph sits inside the 72dp safe zone, so no launcher mask can clip it.
- A monochrome layer is included, so themed icons work on Android 13 and later.

## Regenerating

The sources come from the website's icon set (`nijatva/nijatva.github.io`,
`assets/icons/`). The converter lives with the site; ask there rather than
hand-editing the vectors here.

## Wording and strings

`wording.md` is the voice guide: how Nijatva writes, which word to use for what,
and the states everyone forgets. Read it before adding a string anywhere.

`strings/common-en.xml` and `strings/common-hi.xml` hold the strings every app
shares — Cancel, Delete, Settings, the theme names, the empty and error defaults.
Keys are prefixed `nj_` so they cannot clash with an app's own.

Both files carry the same keys, and Hindi is expected to be complete for every
key, not partial. To use them today, copy them into an app's `res/values/` and
`res/values-hi/`. They belong in `nijatva-core` as library resources so apps
inherit them by depending on it; until that module exists, copying is the honest
interim and the two files here stay the source of truth.

## Licence

Apache-2.0 for the code. The name "Nijatva" and these icons are not covered by
that licence — a fork must use its own name and its own icon.

## Licence

Nijatva is free software: you can redistribute it and/or modify it under the terms of the
GNU General Public License as published by the Free Software Foundation, either version 3 of
the License, or (at your option) any later version.

It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even
the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
[LICENSE](LICENSE) file for the full text.
