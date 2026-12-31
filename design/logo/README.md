# My logos

Every letter is the same rounded tile with a few cuts in it. The N is the S, mirrored over its diagonal. The W is the M, upside down.

<picture><source media="(prefers-color-scheme: dark)" srcset="out/som-nayak-on-dark.svg"><img src="out/som-nayak-on-light.svg" alt="Som Nayak logo" width="420"></picture>

## Which file do I use?

All finished files are in [`out/`](out). SVG stays sharp at any size; use PNG where SVG is not accepted.

| For | File |
|---|---|
| Black or dark background | `som-nayak-on-dark`, `walld-on-dark` |
| White or light background | `som-nayak-on-light`, `walld-on-light` |
| Moving version, plays once | the same names ending in `-animated.svg` |
| App or profile icon | `icon-s`, `icon-w` (round corners), or `-square` where the app rounds the corners itself |
| Google Workspace | `google-workspace.png`, 320 x 132. Google does not allow animation there |

## Colours

| Part | Colour |
|---|---|
| Som, Wall (on dark) | `#eef2ee` |
| Som, Wall (on light) | `#0b1211` |
| Nayak, D | `#3aaea5` |
| Background | `#000000` |

## Change something

`make.py` draws everything. Sizes, cuts and colours are at the top.

1. `pip install shapely pymupdf pillow`
2. `python design/logo/make.py` makes the files in `out/` again.
3. `python design/logo/make.py --site` also updates the website's logo and icons.

On the website the logo is `src/components/Logo.astro`, and its movement is in `src/styles/site.css`.

## Folders

- `out/`: finished files
- `ideas/`: the two rounds that led here. Download an `index.html` and open it to see one

Nothing in this folder is part of the website.
