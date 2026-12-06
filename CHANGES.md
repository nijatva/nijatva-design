# nijatva-design 1.1.0 — layout tokens + a Java-View skeleton

6 December 2026. Do cheezein badli hain, dono ek hi jagah se aati hain (tokens.json).

## 1. Radius

| Token | Pehle | Ab |
|---|---|---|
| row | 12 | **16** |
| card | 12 | **16** |
| sheet | 16 | **20** |
| hero | 20 | **24** |
| pill | — | **999** (naya, search bar ke liye) |

Kyun: 12dp denser lagta tha, 24-28dp Pixel jaisa. 16/20/24 beech ka rasta hai — soft,
par tool jaisa saaf.

## 2. Naya `size` block (8 tokens)

```
topBar 64 · bottomBar 80 · listRow 72 · icon 24 · iconLarge 32
emptyIcon 64 · avatar 40 · searchBar 52
```

## 3. Naya output: `values/styles.xml`

Framework-only styles — **AppCompat nahi**, kyunki 6 apps Java/View hain:

| Style | Kya |
|---|---|
| `NijaTheme` | window background, accent, status/nav bar |
| `NijaTopBar` | 64dp, title left, ek hi jagah |
| `NijaCard` | rounded surface + 1dp border (shadow nahi) |
| `NijaListRow` | 72dp minimum, ripple |
| `NijaBottomBar` | 80dp, surface background |
| `NijaText` / `.Title` / `.Body` / `.Caption` / `.Empty` | type scale + muted colour |
| `drawable/nj_card_bg.xml` | card ka rounded shape |

## 4. Kaise use karein (Java app)

```xml
<LinearLayout style="@style/NijaTopBar"> … </LinearLayout>
<LinearLayout style="@style/NijaCard"> … </LinearLayout>
<LinearLayout style="@style/NijaBottomBar"> … </LinearLayout>
<TextView style="@style/NijaText.Empty" android:text="Kuch nahi" />
```

Theme: `android:theme="@style/NijaTheme"` manifest ke `<application>` pe.

## 5. Generated files (commit honge)

```
generated/values/colors.xml          (dark)
generated/values-night/colors.xml    (AMOLED)
generated/values/dimens.xml          (spacing + radius + type + size)
generated/values/styles.xml          (naya)
generated/drawable/nj_card_bg.xml    (naya)
```

`gen_tokens.py --check` paas hota hai — CI me drift nahi aayega.

## 6. Kya nahi kiya (jaan-boojh kar)

- wallpaper se colour (Material You) — brand terracotta + AMOLED rehna chahiye
- Google Sans — licence + APK size
- blur / shadows — budget phones pe frame drops
- Compose theme — wo `core:design` ka kaam hai, yahan nahi
